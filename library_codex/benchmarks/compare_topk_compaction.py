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
import types


ROOT = Path(__file__).resolve().parents[2]
BASELINE = "14e506a724e5c40d6c770e31fa9327bb45229c85"
SOURCE = "library_codex/ordered_set/TopKSum.py"
HEAP = "library_codex/sequence_structure/ErasableHeap.py"
CASES = ("shrink", "drain", "refill", "window_up", "window_random", "duplicates", "small")
VARIANTS = ("before", "clear", "compact")


def source_for(base, variant):
    if variant == "before":
        return base
    if variant == "compact":
        base = base.replace('"selected_count", "total")', '"selected_count", "total", "_deleted")')
        base = base.replace("        self.total = 0\n", "        self.total = 0\n        self._deleted = 0\n")
    lines = []
    for line in base.splitlines():
        lines.append(line)
        if line.strip() == "del self.selected_count[value]":
            indent = line[:len(line) - len(line.lstrip())]
            if variant == "clear":
                addition = ["if not self.selected_count:", "    self.selected_count.clear()"]
            else:
                addition = ["self._deleted += 1", "if self._deleted > len(self.selected_count) + 64:",
                            "    self.selected_count = {key: count for key, count in self.selected_count.items()}", "    self._deleted = 0"]
            lines.extend(indent + item for item in addition)
    return "\n".join(lines) + "\n"


def load_source(source, heap):
    namespace = types.ModuleType("topk_candidate")
    exec(compile(heap, HEAP, "exec"), namespace.__dict__)
    source = source.replace("from library_codex.sequence_structure.ErasableHeap import ErasableHeap", "")
    exec(compile(source, SOURCE, "exec"), namespace.__dict__)
    return namespace.TopKSum


def read_revision(path):
    return subprocess.check_output(["git", "show", BASELINE + ":" + path], cwd=ROOT, text=True, encoding="utf-8")


def worker(args):
    import resource

    source = source_for(read_revision(SOURCE), args.variant)
    heap = read_revision(HEAP)
    cls = load_source(source, heap)
    rng = random.Random(121603)
    n = 200000
    width = 16 if args.case == "small" else 4096
    count = 20000 if args.case == "small" else 200000
    values = list(range(count + width)) if args.case.startswith("window") or args.case in ("duplicates", "small") else list(range(n))
    if args.case == "window_random":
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
        solver = cls(width // 2)
        for i, value in enumerate(values):
            solver.add(value)
            if i >= width:
                solver.discard(values[i - width])
            checksum += solver.sum()
    elapsed = time.perf_counter() - started
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    gc.collect()
    rss = int(next(line.split()[1] for line in Path("/proc/self/status").read_text().splitlines() if line.startswith("VmRSS:")))
    state = solver.sum(), sorted(solver.selected_count.items()), solver.selected.tolist(), solver.rest.tolist()
    print(json.dumps({"seconds": elapsed, "peakRssKiB": peak, "retainedRssKiB": rss,
                      "inputSha256": input_hash, "outputSha256": hashlib.sha256(repr((checksum, state)).encode()).hexdigest(),
                      "liveKeys": len(solver.selected_count), "physicalHeapEntries": sum(len(h.heap) + len(h.erased) for h in (solver.selected, solver.rest)),
                      "sourceSha256": hashlib.sha256(source.encode()).hexdigest()}))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--case", choices=CASES)
    parser.add_argument("--variant", choices=VARIANTS)
    parser.add_argument("--repeat", type=int, default=5)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if args.case:
        worker(args)
        return
    base = read_revision(SOURCE)
    heap = read_revision(HEAP)
    report = {"baseline": BASELINE, "python": sys.version, "platform": platform.platform(),
              "cpu": next(line.split(":", 1)[1].strip() for line in Path("/proc/cpuinfo").read_text().splitlines() if line.startswith("model name")),
              "affinity": subprocess.check_output(["taskset", "-pc", str(os.getpid())], text=True).strip(),
              "command": [sys.executable, *sys.argv], "benchmarkSha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              "sources": {v: source_for(base, v) for v in VARIANTS}, "heapSource": heap,
              "timing": "Construction and updates with JIT; excludes startup, source loading, input preparation, GC and output checks. Peak RSS includes input and runtime. Retained RSS after gc.collect with input and solver still alive.", "cases": {}}
    rng = random.Random(121603)
    for case in CASES:
        runs = {v: [] for v in VARIANTS}
        order = []
        for _ in range(args.repeat):
            variants = list(VARIANTS)
            rng.shuffle(variants)
            for variant in variants:
                row = json.loads(subprocess.check_output([sys.executable, __file__, "--case", case, "--variant", variant], cwd=ROOT, text=True, timeout=120))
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
