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
SOURCE = "library_codex/fenwick_tree/RangeAddRangeSum.py"
DEPENDENCY = "library_codex/fenwick_tree/BIT.py"
CASES = ("empty", "small", "zeros", "random", "alternating", "generator", "mixed")
sys.path.insert(0, str(ROOT))


def worker(args):
    code = (ROOT / SOURCE).read_text(encoding="utf-8") if args.revision == "working" else subprocess.check_output(
        ["git", "show", args.revision + ":" + SOURCE], cwd=ROOT, text=True, encoding="utf-8")
    module = types.ModuleType("range_add_comparison")
    exec(compile(code, SOURCE, "exec"), module.__dict__)
    n = 0 if args.case == "empty" else 16 if args.case == "small" else 65536 if args.case == "mixed" else 1048576
    builds = 2000 if args.case in ("empty", "small") else 1
    rng = random.Random(121319)
    values = [(-1 if i & 1 else 1) * 1000000 for i in range(n)] if args.case == "alternating" else [rng.randrange(-1000000, 1000001) for _ in range(n)]
    operations = [(*sorted((rng.randrange(n + 1), rng.randrange(n + 1))), rng.randrange(-100, 101)) for _ in range(100000)] if args.case == "mixed" else []
    input_hash = hashlib.sha256(repr((args.case, n, builds, values if args.case != "zeros" else None, operations)).encode()).hexdigest()
    checksum = 0
    started = time.perf_counter()
    for _ in range(builds):
        tree = module.RangeAddRangeSum(n if args.case == "zeros" else iter(values) if args.case == "generator" else values)
        checksum += tree.prefix_sum(n)
    for left, right, delta in operations:
        tree.add(left, right, delta)
        checksum += tree.sum(left, right)
    seconds = time.perf_counter() - started
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    result = checksum, tree.n, tree.first.data, tree.second.data
    print(json.dumps({"seconds": seconds, "peakRssKiB": rss, "n": n, "builds": builds, "updates": len(operations),
                      "sourceSha256": hashlib.sha256(code.encode()).hexdigest(),
                      "dependencySha256": hashlib.sha256((ROOT / DEPENDENCY).read_bytes()).hexdigest(),
                      "inputSha256": input_hash, "outputSha256": hashlib.sha256(repr(result).encode()).hexdigest()}))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--baseline", default="7b448227a92deb87fefa4b7ed95ac945feb1330f")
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
              "cpuAffinity": subprocess.check_output(["taskset", "-pc", str(os.getpid())], text=True).strip(),
              "baseline": args.baseline, "workingBase": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip(),
              "benchmarkSha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(), "command": [sys.executable, *sys.argv],
              "timing": "Construction, one prefix query per build and optional mixed updates/queries, including JIT. Excludes startup, source loading, input generation and hashing. RSS includes inputs and is sampled before final output hashing.", "cases": {}}
    rng = random.Random(121319)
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
