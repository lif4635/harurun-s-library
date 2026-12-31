import argparse
import hashlib
import json
import math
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
SOURCE = "library_codex/algorithm/PermutationGroup.py"
CASES = {
    "small": (3, 2, 500),
    "symmetric": (36, 2, 1),
    "many_identity": (32, 100000, 1),
    "repeated_cycle": (32, 30000, 1),
    "symmetric64": (64, 2, 1),
    "symmetric96": (96, 2, 1),
    "disjoint64": (64, 32, 1),
    "cyclic128": (128, 1, 1),
    "prefix32_fixed128": (128, 2, 1),
}


def inputs(case):
    n, count, _ = CASES[case]
    identity = list(range(n))
    if case in ("small", "symmetric", "symmetric64", "symmetric96"):
        yield identity[1:] + [0]
        yield [1, 0] + identity[2:]
    elif case == "prefix32_fixed128":
        yield identity[1:32] + [0] + identity[32:]
        yield [1, 0] + identity[2:]
    elif case == "disjoint64":
        for i in range(0, n, 2):
            p = identity[:]
            p[i], p[i + 1] = p[i + 1], p[i]
            yield p
    elif case == "cyclic128":
        yield identity[1:] + [0]
    elif case == "many_identity":
        for _ in range(count):
            yield identity[:]
    else:
        for i in range(count):
            shift = i % n
            yield identity[shift:] + identity[:shift]


def source(revision):
    if revision == "working":
        return (ROOT / SOURCE).read_text(encoding="utf-8")
    return subprocess.check_output(["git", "show", revision + ":" + SOURCE], cwd=ROOT, text=True)


def check_levels(case, result, n):
    identity = list(range(n))
    assert len(result) == n and result[0] == []
    images = []
    for i in range(1, n):
        row = result[i]
        for p in row:
            assert sorted(p) == identity and p[i + 1:] == identity[i + 1:]
            if case == "prefix32_fixed128":
                assert p[32:] == identity[32:]
            elif case == "disjoint64":
                assert all(u // 2 == v // 2 for u, v in enumerate(p))
            elif case in ("cyclic128", "repeated_cycle"):
                assert all(v == (u + p[0]) % n for u, v in enumerate(p))
            elif case == "many_identity":
                assert p == identity
        targets = sorted(p[i] for p in row)
        assert targets and len(set(targets)) == len(row)
        images.append(targets)
    return hashlib.sha256(repr(images).encode()).hexdigest()


def worker(args):
    code = source(args.revision)
    if args.experiment:
        marker = "        next_permutation = permutation[:]"
        assert code.count(marker) == 1
        if args.experiment == "lazy_scratch":
            code = code.replace(marker, "        next_permutation = None")
            marker = "            for index in range(size):\n                next_permutation[target[index]] = index"
            assert code.count(marker) == 1
            code = code.replace(marker, "            if next_permutation is None:\n                next_permutation = [0] * size\n" + marker)
        else:
            code = code.replace(marker + "\n", "")
            code = code.replace("    def insert(", "    next_permutation = [0] * n\n\n    def insert(", 1)
    module = types.ModuleType("measured")
    exec(compile(code, "measured.py", "exec"), module.__dict__)
    n, count, calls = CASES[args.case]
    started = time.perf_counter()
    for _ in range(calls):
        generators = inputs(args.case)
        if args.mode == "list" or args.revision != "working":
            generators = list(generators)
        result = module.simplify_permutation_subgroup(n, generators)
    seconds = time.perf_counter() - started
    peak_rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    expected_order = math.factorial(32) if args.case == "prefix32_fixed128" else math.factorial(n) if args.case.startswith("symmetric") or args.case == "small" else 1 if args.case == "many_identity" else 1 << (n // 2) if args.case == "disjoint64" else n
    assert math.prod(len(level) or 1 for level in result) == expected_order
    digest = hashlib.sha256()
    for p in inputs(args.case):
        digest.update(bytes(p))
    print(json.dumps({
        "seconds": seconds,
        "peakRssKiB": peak_rss,
        "inputSha256": digest.hexdigest(),
        "outputSha256": hashlib.sha256(repr(result).encode()).hexdigest(),
        "imagesSha256": check_levels(args.case, result, n),
        "sourceSha256": hashlib.sha256(code.encode()).hexdigest(),
        "order": expected_order,
        "n": n, "generators": count, "calls": calls,
    }))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--baseline", default="e0c572870a5d83cb62fcd8135d6626d6873b23a2")
    parser.add_argument("--repeat", type=int, default=5)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--cases", nargs="+", choices=CASES, default=["small", "symmetric", "many_identity", "repeated_cycle"])
    parser.add_argument("--modes", nargs="+", choices=("list", "stream"), default=["list", "stream"])
    parser.add_argument("--experiments", nargs="*", choices=("lazy_scratch", "shared_scratch"), default=[])
    parser.add_argument("--experiment", choices=("lazy_scratch", "shared_scratch"))
    parser.add_argument("--case", choices=CASES)
    parser.add_argument("--revision")
    parser.add_argument("--mode", choices=("list", "stream"))
    args = parser.parse_args()
    if args.case:
        worker(args)
        return
    if args.repeat < 1:
        parser.error("repeat must be positive")
    cpu = next(line.split(":", 1)[1].strip() for line in Path("/proc/cpuinfo").read_text().splitlines() if line.startswith("model name"))
    report = {
        "python": sys.version, "executable": sys.executable,
        "platform": platform.platform(), "cpu": cpu,
        "cpuAffinity": subprocess.check_output(["taskset", "-pc", str(os.getpid())], text=True).strip(),
        "baseline": args.baseline,
        "workingBase": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip(),
        "command": [sys.executable, *sys.argv],
        "benchmarkSha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "timing": "Input generation, optional materialization and library calls; excludes interpreter startup, source loading and hashes; JIT included. RSS is the whole worker peak before hashing.",
        "cases": {},
    }
    variants = []
    for mode in args.modes:
        label = "before_list" if mode == "list" else "before_stream_materialized"
        variants.extend([(label, args.baseline, mode, None), ("after_" + mode, "working", mode, None)])
        variants.extend((experiment + "_" + mode, args.baseline, mode, experiment) for experiment in args.experiments)
    rng = random.Random(71207)
    for case in args.cases:
        runs = {label: [] for label, _, _, _ in variants}
        execution_order = []
        for _ in range(args.repeat):
            order = variants[:]
            rng.shuffle(order)
            for label, revision, mode, experiment in order:
                command = [sys.executable, __file__, "--case", case, "--revision", revision, "--mode", mode]
                if experiment:
                    command.extend(["--experiment", experiment])
                result = json.loads(subprocess.check_output(command, cwd=ROOT, text=True, timeout=120))
                runs[label].append(result)
                execution_order.append(label)
        assert len({r["inputSha256"] for rows in runs.values() for r in rows}) == 1
        assert len({r["imagesSha256"] for rows in runs.values() for r in rows}) == 1
        outputs = {}
        for rows in runs.values():
            for run in rows:
                previous = outputs.setdefault(run["sourceSha256"], run["outputSha256"])
                assert previous == run["outputSha256"]
        summary = {label: {"seconds": statistics.median(r["seconds"] for r in rows),
                           "peakRssKiB": statistics.median(r["peakRssKiB"] for r in rows)}
                   for label, rows in runs.items()}
        report["cases"][case] = {"runs": runs, "executionOrder": execution_order, "medians": summary}
        print(case, json.dumps(summary), flush=True)
    if args.output:
        args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
