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
SOURCE = "library_codex/sequence_structure/ErasableHeap.py"
CASES = ("root_min", "root_max", "duplicates", "buried", "mixed", "peek", "push_pop", "small")


def worker(args):
    code = (ROOT / SOURCE).read_text(encoding="utf-8") if args.revision == "working" else subprocess.check_output(
        ["git", "show", args.revision + ":" + SOURCE], cwd=ROOT, text=True, encoding="utf-8")
    module = types.ModuleType("heap_comparison")
    exec(compile(code, SOURCE, "exec"), module.__dict__)
    rng = random.Random(121411)
    n = 16 if args.case == "small" else 200000
    values = [7] * n if args.case == "duplicates" else list(range(n))
    order = values[:] if args.case != "root_max" else values[::-1]
    if args.case == "mixed":
        rng.shuffle(order)
    input_hash = hashlib.sha256(repr((args.case, values, order)).encode()).hexdigest()
    started = time.perf_counter()
    checksum = 0
    for _ in range(2000 if args.case == "small" else 1):
        heap = module.ErasableHeap(values, maximize=args.case == "root_max")
        if args.case == "buried":
            for value in range(1, n):
                heap.erase(value)
                checksum += heap.top()
        elif args.case == "peek":
            for _ in range(2000000):
                checksum += heap.top()
        elif args.case == "push_pop":
            for value in range(n, n * 2):
                heap.push(value)
                checksum += heap.pop()
        else:
            for value in order:
                checksum += heap.top()
                heap.erase(value)
    elapsed = time.perf_counter() - started
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    result = checksum, len(heap), heap.tolist()
    print(json.dumps({"seconds": elapsed, "peakRssKiB": rss, "n": n,
                      "sourceSha256": hashlib.sha256(code.encode()).hexdigest(),
                      "inputSha256": input_hash, "outputSha256": hashlib.sha256(repr(result).encode()).hexdigest()}))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--baseline", default="a7eda033254510fcc27e28c45abf858b73964204")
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
              "timing": "Construction and operations including JIT; excludes startup, source loading, input generation and hashes. RSS includes inputs, sampled before tolist and hashing.", "cases": {}}
    rng = random.Random(121411)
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
        for key in ("inputSha256", "outputSha256"):
            assert len({row[key] for rows in runs.values() for row in rows}) == 1
        medians = {label: {key: statistics.median(row[key] for row in rows) for key in ("seconds", "peakRssKiB")} for label, rows in runs.items()}
        report["cases"][case] = {"runs": runs, "executionOrder": order_log, "medians": medians}
        print(case, json.dumps(medians), flush=True)
    if args.output:
        args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
