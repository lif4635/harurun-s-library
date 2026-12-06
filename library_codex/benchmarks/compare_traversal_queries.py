import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import platform
import random
import statistics
import subprocess
import sys
import tempfile
from time import perf_counter


ROOT = Path(__file__).resolve().parents[2]
SOURCE = "library_codex/segment_tree/SegTreeTraversal.py"
CASES = ("random", "aligned", "singleton", "whole", "empty")


def fixture(n, q, case):
    rng = random.Random(434)
    values = [rng.randrange(-1000, 1001) for _ in range(n)]
    ranges = []
    for _ in range(q):
        if case == "random":
            left = rng.randrange(n + 1)
            right = rng.randrange(left, n + 1)
        elif case == "aligned":
            width = 1 << rng.randrange(n.bit_length())
            left = rng.randrange(n // width) * width
            right = left + width
        elif case == "whole":
            left, right = 0, n
        else:
            left = rng.randrange(n)
            right = left + (case == "singleton")
        ranges.append((left, right))
    return values, ranges


def worker(args):
    import resource

    spec = importlib.util.spec_from_file_location("measured_traversal", args.source)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    values, ranges = fixture(args.n, args.q, args.case)
    input_hash = hashlib.sha256(repr((values, ranges)).encode()).hexdigest()
    prefix = [0]
    for value in values:
        prefix.append(prefix[-1] + value)
    expected = [prefix[right] - prefix[left] for left, right in ranges]
    started = perf_counter()
    tree = module.SegTreeTraversal(lambda data, node, right: data[node] + right, 0, values)
    built = perf_counter()
    answers = [tree.prod(left, right) for left, right in ranges]
    ended = perf_counter()
    if answers != expected:
        raise ValueError("query differs from prefix sum oracle")
    print(json.dumps({
        "inputSha256": input_hash,
        "outputSha256": hashlib.sha256(repr(answers).encode()).hexdigest(),
        "buildSeconds": built - started,
        "querySeconds": ended - built,
        "totalSeconds": ended - started,
        "peakRssKiB": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
    }))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--base")
    parser.add_argument("--n", type=int, default=262144)
    parser.add_argument("--q", type=int, default=200000)
    parser.add_argument("--repeat", type=int, default=5)
    parser.add_argument("--cases", nargs="+", choices=CASES, default=list(CASES))
    parser.add_argument("--output", type=Path)
    parser.add_argument("--source", type=Path)
    parser.add_argument("--case", choices=CASES)
    args = parser.parse_args()
    if args.n < 1 or args.q < 0 or args.repeat < 1:
        parser.error("expected positive n and repeat, and nonnegative q")
    if args.source:
        if not args.case:
            parser.error("worker requires case")
        worker(args)
        return
    if not args.base or not args.output:
        parser.error("comparison requires base and output")
    revision = subprocess.check_output(
        ["git", "rev-parse", "--verify", "--end-of-options", args.base + "^{commit}"], cwd=ROOT, text=True).strip()
    previous = subprocess.check_output(["git", "show", revision + ":" + SOURCE], cwd=ROOT)
    current = (ROOT / SOURCE).read_bytes()
    records = []
    with tempfile.TemporaryDirectory(prefix="harurun-traversal-") as directory:
        programs = []
        for variant, source in (("baseline", previous), ("current", current)):
            path = Path(directory) / (variant + ".py")
            path.write_bytes(source)
            programs.append((variant, path))
        for case in args.cases:
            pair = None
            for repeat in range(args.repeat):
                for variant, path in (programs if repeat % 2 == 0 else programs[::-1]):
                    run = subprocess.run([
                        sys.executable, "-I", str(Path(__file__).resolve()), "--source", str(path),
                        "--case", case, "--n", str(args.n), "--q", str(args.q),
                    ], check=True, capture_output=True, text=True, timeout=120)
                    record = json.loads(run.stdout)
                    actual = record["inputSha256"], record["outputSha256"]
                    if pair is not None and actual != pair:
                        raise ValueError("comparison input or output differs")
                    pair = actual
                    record.update(case=case, variant=variant, repeat=repeat)
                    records.append(record)
                    print(json.dumps(record), flush=True)
    report = {
        "n": args.n, "q": args.q,
        "python": sys.version, "platform": platform.platform(),
        "cpuInfo": Path("/proc/cpuinfo").read_text().split("model name", 1)[-1].splitlines()[0].strip(),
        "affinity": sorted(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
        "baselineRevision": revision,
        "sourceRevision": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip(),
        "sourceHashes": {"baseline": hashlib.sha256(previous).hexdigest(), "current": hashlib.sha256(current).hexdigest(),
                         "runner": hashlib.sha256(Path(__file__).read_bytes()).hexdigest()},
        "timing": "fresh isolated process; no warmup or CPU pinning; build and queries include JIT, exclude startup, source loading, fixture generation, oracle and validation; peak RSS includes those excluded tasks",
        "validation": "every query compared with independent prefix sum oracle; same fixture hashes and complete output hashes across variants; no official cases or online AC",
        "records": records,
        "medians": [{"case": case, "variant": variant, **{
            key: statistics.median(row[key] for row in records if row["case"] == case and row["variant"] == variant)
            for key in ("buildSeconds", "querySeconds", "totalSeconds", "peakRssKiB")
        }} for case in args.cases for variant in ("baseline", "current")],
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
