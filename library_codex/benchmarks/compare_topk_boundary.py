import argparse
import gc
import hashlib
import json
import os
from pathlib import Path
import platform
import random
import statistics
import subprocess
import sys
import time
from compare_topk_compaction import HEAP, ROOT, SOURCE, load_source


BASELINE = "808d0ca9358944cd39aa43a9572b94fb55d6712a"
CASES = ("shrink", "drain", "refill", "window_up", "window_down", "window_random", "lower", "duplicates", "small", "zero")
VARIANTS = ("before", "boundary")


def read_revision(path):
    return subprocess.check_output(["git", "show", BASELINE + ":" + path], cwd=ROOT, text=True, encoding="utf-8")


def worker(args):
    import resource

    source, heap = json.load(sys.stdin)
    cls = load_source(source, heap)
    rng = random.Random(121603)
    n = 200000
    width = 16 if args.case == "small" else 4096
    count = 20000 if args.case == "small" else 200000
    values = list(range(count + width)) if args.case not in ("shrink", "drain", "refill") else list(range(n))
    if args.case == "window_down":
        values.reverse()
    elif args.case in ("window_random", "lower", "zero"):
        values = [rng.randrange(1000000) for _ in values]
    elif args.case == "duplicates":
        values = [value % 32 for value in values]
    input_hash = hashlib.sha256(repr((args.case, values, n, width, count)).encode()).hexdigest()
    started = time.perf_counter()
    checksum = 0
    if args.case in ("shrink", "drain", "refill"):
        solver = cls(n)
        for _ in range(3 if args.case == "refill" else 1):
            for value in values:
                solver.add(value)
            for value in (values[1:] if args.case == "shrink" else values):
                solver.discard(value)
                checksum += solver.sum()
    else:
        solver = cls(0 if args.case == "zero" else width // 2, largest=args.case != "lower")
        for i, value in enumerate(values):
            solver.add(value)
            if i >= width:
                solver.discard(values[i - width])
            checksum += solver.sum()
    elapsed = time.perf_counter() - started
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    gc.collect()
    rss = int(next(line.split()[1] for line in Path("/proc/self/status").read_text().splitlines() if line.startswith("VmRSS:")))
    state = solver.sum(), solver.selected.tolist(), solver.rest.tolist()
    print(json.dumps({"seconds": elapsed, "peakRssKiB": peak, "retainedRssKiB": rss,
                      "inputSha256": input_hash, "outputSha256": hashlib.sha256(repr((checksum, state)).encode()).hexdigest(),
                      "physicalHeapEntries": sum(len(h.heap) + len(h.erased) for h in (solver.selected, solver.rest)),
                      "sourceSha256": hashlib.sha256(source.encode()).hexdigest()}))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--case", choices=CASES)
    parser.add_argument("--repeat", type=int, default=5)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if args.case:
        worker(args)
        return
    base = read_revision(SOURCE)
    heap = read_revision(HEAP)
    if heap != (ROOT / HEAP).read_text(encoding="utf-8"):
        raise ValueError("ErasableHeap differs from the fixed baseline")
    sources = {"before": base, "boundary": (ROOT / SOURCE).read_text(encoding="utf-8")}
    report = {"baseline": BASELINE, "python": sys.version, "platform": platform.platform(),
              "cpu": next(line.split(":", 1)[1].strip() for line in Path("/proc/cpuinfo").read_text().splitlines() if line.startswith("model name")),
              "affinity": subprocess.check_output(["taskset", "-pc", str(os.getpid())], text=True).strip(),
              "command": [sys.executable, *sys.argv], "benchmarkSha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              "sources": sources, "heapSource": heap,
              "timing": "Construction and updates with JIT; excludes startup, source loading, input preparation, final forced GC and output checks. Peak RSS includes input and runtime. Retained RSS after gc.collect with input and solver still alive.", "cases": {}}
    rng = random.Random(121603)
    for case in CASES:
        runs = {v: [] for v in VARIANTS}
        order = []
        for _ in range(args.repeat):
            variants = list(VARIANTS)
            rng.shuffle(variants)
            for variant in variants:
                row = json.loads(subprocess.check_output([sys.executable, __file__, "--case", case],
                                                        input=json.dumps([sources[variant], heap]), cwd=ROOT, text=True, timeout=120))
                runs[variant].append(row)
                order.append(variant)
        for key in ("inputSha256", "outputSha256"):
            assert len({row[key] for rows in runs.values() for row in rows}) == 1
        medians = {v: {key: statistics.median(row[key] for row in rows) for key in ("seconds", "peakRssKiB", "retainedRssKiB")} for v, rows in runs.items()}
        report["cases"][case] = {"runs": runs, "order": order, "medians": medians}
        print(case, json.dumps(medians), flush=True)
    if args.output:
        args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
