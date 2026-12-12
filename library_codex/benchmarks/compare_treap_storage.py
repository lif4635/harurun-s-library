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
CASES = ("empty_churn", "window", "insert_only", "delete_only", "mixed_sparse", "range_repeat", "range_split", "interval_map", "delete_random", "delete_min", "delete_max", "delete_root")


def read_source(path, revision):
    if revision == "working":
        return (ROOT / path).read_text(encoding="utf-8")
    return subprocess.check_output(["git", "show", revision + ":" + path], cwd=ROOT, text=True, encoding="utf-8")


def worker(args):
    sources = {}
    for name in ("TreapSet", "RangeSet", "IntervalMap"):
        path = "library_codex/ordered_set/" + name + ".py"
        code = read_source(path, args.revision)
        sources[path] = hashlib.sha256(code.encode()).hexdigest()
        module = types.ModuleType("library_codex.ordered_set." + name)
        sys.modules[module.__name__] = module
        exec(compile(code, path, "exec"), module.__dict__)
    cls = sys.modules["library_codex.ordered_set.TreapSet"].TreapSet
    rng = random.Random(120911)
    n = 200000
    keys = list(range(n)) if args.case in ("empty_churn", "insert_only") or args.case.startswith("delete_") else []
    rng.shuffle(keys)
    operations = [(rng.randrange(4), rng.randrange(8192) * 1000000007 - 10**13) for _ in range(n)] if args.case == "mixed_sparse" else []
    digest = hashlib.sha256(repr((args.case, n)).encode())
    for value in keys:
        digest.update(str(value).encode() + b"\n")
    for value in operations:
        digest.update(repr(value).encode() + b"\n")
    started = time.perf_counter()
    checksum = 0
    tree = cls()
    if args.case == "empty_churn":
        for key in keys:
            checksum += tree.add(key)
            checksum += tree.discard(key)
    elif args.case == "window":
        tree = cls(range(4096))
        for key in range(4096, n):
            checksum += tree.discard(key - 4096)
            checksum += tree.add(key)
            checksum += tree.kth(2048)
    elif args.case == "insert_only":
        for key in keys:
            checksum += tree.add(key)
    elif args.case == "delete_only":
        tree = cls(keys)
        for key in keys:
            checksum += tree.discard(key)
    elif args.case in ("delete_random", "delete_min", "delete_max", "delete_root"):
        tree = cls(keys)
        deletion = sorted(keys, reverse=args.case == "delete_max") if args.case in ("delete_min", "delete_max") else keys
        started = time.perf_counter()
        if args.case == "delete_root":
            for _ in deletion:
                checksum += tree.discard(tree.key[tree.root])
        else:
            for key in deletion:
                checksum += tree.discard(key)
    elif args.case == "mixed_sparse":
        for kind, key in operations:
            if kind == 0:
                checksum += tree.add(key)
            elif kind == 1:
                checksum += tree.discard(key)
            elif kind == 2:
                checksum += tree.bisect_left(key)
            else:
                checksum += tree.ge(key, 0)
    elif args.case in ("range_repeat", "range_split"):
        ranges = sys.modules["library_codex.ordered_set.RangeSet"].RangeSet()
        for _ in range(n):
            checksum += ranges.add(-1000000, 1000000)
            if args.case == "range_split":
                checksum += ranges.discard(-1, 1)
        tree = ranges.starts
        checksum += ranges.covered_length
        checksum += ranges.mex(0)
    else:
        ranges = sys.modules["library_codex.ordered_set.IntervalMap"].IntervalMap()
        for i in range(n):
            ranges.assign(0, 1, i)
        tree = ranges._starts
        checksum += ranges.get(0)
    seconds = time.perf_counter() - started
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    result = (checksum, list(tree), tree.state if args.case != "interval_map" else None)
    print(json.dumps({"seconds": seconds, "peakRssKiB": peak, "allocatedNodes": len(tree.key),
                      "liveNodes": len(tree), "inputSha256": digest.hexdigest(),
                      "outputSha256": hashlib.sha256(repr(result).encode()).hexdigest(),
                      "sources": sources, "n": n}))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--baseline", default="7fbf447ae4ac49a712e411206045dd886de2fe9a")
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
        "cpu": next(line.split(":", 1)[1].strip() for line in Path("/proc/cpuinfo").read_text().splitlines() if line.startswith("model name")),
        "cpuAffinity": subprocess.check_output(["taskset", "-pc", str(os.getpid())], text=True).strip(),
        "baseline": args.baseline,
        "workingBase": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip(),
        "command": [sys.executable, *sys.argv],
        "benchmarkSha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "timing": "Construction and operations, including JIT; excludes startup, source loading, pre-generated inputs and hashes. delete_random/min/max/root time only deletion after construction in the same process; their RSS still includes construction. RSS includes inputs and is sampled before output hashing.",
        "cases": {},
    }
    rng = random.Random(71209)
    for case in args.cases:
        runs = {"before": [], "after": []}
        execution_order = []
        for _ in range(args.repeat):
            order = [("before", args.baseline), ("after", "working")]
            rng.shuffle(order)
            for label, revision in order:
                command = [sys.executable, __file__, "--case", case, "--revision", revision]
                start = time.perf_counter()
                result = json.loads(subprocess.check_output(command, cwd=ROOT, text=True, timeout=120))
                result["wallSeconds"] = time.perf_counter() - start
                runs[label].append(result)
                execution_order.append(label)
        assert len({r["inputSha256"] for rows in runs.values() for r in rows}) == 1
        assert len({r["outputSha256"] for rows in runs.values() for r in rows}) == 1
        medians = {label: {key: statistics.median(r[key] for r in rows) for key in ("seconds", "wallSeconds", "peakRssKiB", "allocatedNodes", "liveNodes")} for label, rows in runs.items()}
        report["cases"][case] = {"runs": runs, "executionOrder": execution_order, "medians": medians}
        print(case, json.dumps(medians), flush=True)
    if args.output:
        args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
