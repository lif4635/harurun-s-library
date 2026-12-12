import argparse
import hashlib
import json
import os
from pathlib import Path
import platform
import random
import resource
import statistics
import subprocess
import sys
import time
import types


ROOT = Path(__file__).resolve().parents[2]
SOURCE = "library_codex/ordered_set/OrderedMap.py"
DEPENDENCY = "library_codex/ordered_set/TreapSet.py"
CASES = ("hits", "missing", "mixed")
sys.path.insert(0, str(ROOT))


def worker(args):
    code = (ROOT / SOURCE).read_text(encoding="utf-8") if args.revision == "working" else subprocess.check_output(
        ["git", "show", args.revision + ":" + SOURCE], cwd=ROOT, text=True, encoding="utf-8")
    module = types.ModuleType("ordered_map_comparison")
    exec(compile(code, SOURCE, "exec"), module.__dict__)
    n = 32768
    q = 50000 if args.case == "missing" else 200000
    rng = random.Random(121211)
    keys = list(range(q)) if args.case == "missing" else [rng.randrange(n) for _ in range(q)]
    rng.shuffle(keys)
    initial = [(i, i) for i in range(n)] if args.case == "hits" else []
    tree = module.OrderedMap(initial, default_factory=int)
    input_hash = hashlib.sha256(repr((initial, keys)).encode()).hexdigest()
    total = 0
    started = time.perf_counter()
    for key in keys:
        value = tree[key]
        total += value
        if args.case == "mixed":
            tree[key] = value + 1
    seconds = time.perf_counter() - started
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    result = (total, list(tree.items()), tree.keys.state)
    print(json.dumps({"seconds": seconds, "peakRssKiB": rss, "queries": q, "initialSize": len(initial),
                      "sourceSha256": hashlib.sha256(code.encode()).hexdigest(),
                      "dependencySha256": hashlib.sha256((ROOT / DEPENDENCY).read_bytes()).hexdigest(),
                      "inputSha256": input_hash, "outputSha256": hashlib.sha256(repr(result).encode()).hexdigest()}))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--baseline", default="42e2883d5395cc94840fd6129ccf63dd5b29161e")
    parser.add_argument("--repeat", type=int, default=5)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--case", choices=CASES)
    parser.add_argument("--revision")
    args = parser.parse_args()
    if args.case:
        worker(args)
        return
    if args.repeat < 1:
        parser.error("repeat must be positive")
    report = {"python": sys.version, "executable": sys.executable, "platform": platform.platform(),
              "cpu": next(line.split(":", 1)[1].strip() for line in Path("/proc/cpuinfo").read_text().splitlines() if line.startswith("model name")),
              "cpuAffinity": subprocess.check_output(["taskset", "-pc", str(os.getpid())], text=True).strip(), "baseline": args.baseline,
              "workingBase": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip(),
              "benchmarkSha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              "command": [sys.executable, *sys.argv], "cases": {},
              "timing": "Queries, optional assignments, checksum accumulation and JIT; excludes construction, input generation, source loading and output hashing. RSS includes process and input, sampled before final items list."}
    rng = random.Random(121211)
    for case in CASES:
        runs = {"before": [], "after": []}
        order_log = []
        for _ in range(args.repeat):
            order = [("before", args.baseline), ("after", "working")]
            rng.shuffle(order)
            for label, revision in order:
                row = json.loads(subprocess.check_output([sys.executable, __file__, "--case", case, "--revision", revision], cwd=ROOT, text=True, timeout=120))
                runs[label].append(row)
                order_log.append(label)
        for key in ("inputSha256", "outputSha256", "dependencySha256"):
            assert len({row[key] for rows in runs.values() for row in rows}) == 1
        medians = {label: {key: statistics.median(row[key] for row in rows) for key in ("seconds", "peakRssKiB")} for label, rows in runs.items()}
        report["cases"][case] = {"runs": runs, "executionOrder": order_log, "medians": medians}
        print(case, json.dumps(medians), flush=True)
    if args.output:
        args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
