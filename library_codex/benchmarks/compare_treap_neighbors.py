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
SOURCE = "library_codex/ordered_set/TreapSet.py"
CASES = ("empty", "small", "hits", "gaps", "sorted", "outside", "mixed")


def worker(args):
    if args.revision == "working":
        code = (ROOT / SOURCE).read_text(encoding="utf-8")
    else:
        code = subprocess.check_output(["git", "show", args.revision + ":" + SOURCE], cwd=ROOT, text=True, encoding="utf-8")
    module = types.ModuleType("treap_comparison")
    exec(compile(code, SOURCE, "exec"), module.__dict__)
    rng = random.Random(121119)
    n = 0 if args.case == "empty" else 16 if args.case == "small" else 65536
    keys = list(range(0, 2 * n, 2))
    rng.shuffle(keys)
    q = 200000
    if args.case == "sorted":
        queries = [2 * (i % n) + 1 for i in range(q)]
    elif args.case == "outside":
        queries = [-1 if i & 1 else 2 * n for i in range(q)]
    else:
        queries = [2 * rng.randrange(max(n, 1)) + (args.case != "hits") for _ in range(q)]
    tree = module.TreapSet(keys)
    input_hash = hashlib.sha256(repr((keys, queries)).encode()).hexdigest()
    output = []
    start = time.perf_counter()
    for i, key in enumerate(queries):
        if args.case == "mixed":
            output.append(tree.add(key) if i & 1 else tree.discard(key))
        output.append(tree.ge(key, -1))
        output.append(tree.gt(key, -1))
        output.append(tree.le(key, -1))
        output.append(tree.lt(key, -1))
    seconds = time.perf_counter() - start
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    result = (output, list(tree), tree.state)
    print(json.dumps({"seconds": seconds, "peakRssKiB": rss, "n": n, "q": q,
                      "sourceSha256": hashlib.sha256(code.encode()).hexdigest(),
                      "inputSha256": input_hash, "outputSha256": hashlib.sha256(repr(result).encode()).hexdigest()}))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--baseline", default="0ec83d1330b9942a96c9190f4611a41f25559ca1")
    parser.add_argument("--repeat", type=int, default=5)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--cases", nargs="+", choices=CASES, default=CASES)
    parser.add_argument("--case", choices=CASES)
    parser.add_argument("--revision")
    args = parser.parse_args()
    if args.case:
        worker(args)
        return
    if args.repeat < 1:
        parser.error("repeat must be positive")
    report = {
        "python": sys.version, "executable": sys.executable, "platform": platform.platform(),
        "cpu": next(line.split(":", 1)[1].strip() for line in Path("/proc/cpuinfo").read_text(encoding="utf-8").splitlines() if line.startswith("model name")),
        "cpuAffinity": subprocess.check_output(["taskset", "-pc", str(os.getpid())], text=True).strip(),
        "baseline": args.baseline,
        "workingBase": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip(),
        "command": [sys.executable, *sys.argv],
        "benchmarkSha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "timing": "Queries, optional updates, output list appends and JIT; excludes construction, input generation, source loading, startup and hashes. RSS includes inputs and outputs, sampled before output hashing.",
        "cases": {},
    }
    rng = random.Random(121119)
    for case in args.cases:
        runs = {"before": [], "after": []}
        order_log = []
        for _ in range(args.repeat):
            order = [("before", args.baseline), ("after", "working")]
            rng.shuffle(order)
            for label, revision in order:
                command = [sys.executable, __file__, "--case", case, "--revision", revision]
                start = time.perf_counter()
                row = json.loads(subprocess.check_output(command, cwd=ROOT, text=True, timeout=120))
                row["wallSeconds"] = time.perf_counter() - start
                runs[label].append(row)
                order_log.append(label)
        assert len({row["inputSha256"] for rows in runs.values() for row in rows}) == 1
        assert len({row["outputSha256"] for rows in runs.values() for row in rows}) == 1
        medians = {label: {key: statistics.median(row[key] for row in rows) for key in ("seconds", "wallSeconds", "peakRssKiB")} for label, rows in runs.items()}
        report["cases"][case] = {"runs": runs, "executionOrder": order_log, "medians": medians}
        print(case, json.dumps(medians), flush=True)
    if args.output:
        args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
