import argparse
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
SOURCE = "library_codex/sequence_structure/ErasableHeap.py"
BASELINE = "beff4ddedfb87946d8335a733023e91f214f0497"
CASES = ("root", "random", "buried", "churn_min", "churn_max", "small", "push_pop", "topk")
VARIANTS = ("before", "sorted", "hashed", "sorted8")
SORTED = '''
    def _compact(self):
        pending = sorted(self.erased)
        values = sorted(self.heap)
        count = len(pending)
        i = j = 0
        for value in values:
            if i < count and value == pending[i]:
                i += 1
            else:
                values[j] = value
                j += 1
        del values[j:]
        self.heap = values
        self.erased = []
'''
HASHED = '''
    def _compact(self):
        pending = {}
        for value in self.erased:
            pending[value] = pending.get(value, 0) + 1
        values = []
        for value in self.heap:
            count = pending.get(value, 0)
            if count:
                if count == 1:
                    del pending[value]
                else:
                    pending[value] = count - 1
            else:
                values.append(value)
        heapq.heapify(values)
        self.heap = values
        self.erased = []
'''


def source_for(base, variant):
    if variant == "before":
        return base
    needle = "        self.size -= 1\n"
    assert base.count(needle) == 2
    limit = "8 * self.size" if variant == "sorted8" else "self.size"
    code = base.replace(needle, needle + "        if len(self.erased) > " + limit + " + 64:\n            self._compact()\n")
    return code + (SORTED if variant.startswith("sorted") else HASHED)


def load_source(code):
    module = types.ModuleType("heap_candidate")
    exec(compile(code, SOURCE, "exec"), module.__dict__)
    return module.ErasableHeap


def worker(args):
    import resource

    base = subprocess.check_output(["git", "show", args.baseline + ":" + SOURCE], cwd=ROOT, text=True, encoding="utf-8")
    code = source_for(base, args.variant)
    cls = load_source(code)
    n = 16 if args.case == "small" else 200000
    rng = random.Random(121511)
    order = list(range(n))
    if args.case == "random":
        rng.shuffle(order)
    input_hash = hashlib.sha256(repr((args.case, n, order, 500000, 4096)).encode()).hexdigest()
    top_code = (ROOT / "library_codex/ordered_set/TopKSum.py").read_text(encoding="utf-8")
    top_module = types.ModuleType("topk_candidate")
    top_module.ErasableHeap = cls
    exec(compile(top_code.replace("from library_codex.sequence_structure.ErasableHeap import ErasableHeap", ""), "TopKSum.py", "exec"), top_module.__dict__)
    started = time.perf_counter()
    checksum = 0
    if args.case in ("churn_min", "churn_max"):
        sign = -1 if args.case == "churn_max" else 1
        heap = cls([0], maximize=sign < 0)
        for i in range(1, 500001):
            heap.push(sign * i)
            heap.erase(sign * i)
            checksum += heap.top()
        heaps = [heap]
    elif args.case == "topk":
        solver = top_module.TopKSum(2048)
        for value in range(4096):
            solver.add(value)
        for value in range(4096, 204096):
            solver.add(value)
            solver.discard(value - 4096)
            checksum += solver.sum()
        heaps = [solver.selected, solver.rest]
    else:
        for _ in range(2000 if args.case == "small" else 1):
            heap = cls(order)
            if args.case == "buried":
                for value in range(1, n):
                    heap.erase(value)
            elif args.case == "push_pop":
                for value in range(n, 2 * n):
                    heap.push(value)
                    checksum += heap.pop()
            else:
                for value in order:
                    checksum += heap.top()
                    heap.erase(value)
        heaps = [heap]
    elapsed = time.perf_counter() - started
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    physical = [len(h.heap) + len(h.erased) for h in heaps]
    result = checksum, [(len(h), h.tolist()) for h in heaps]
    print(json.dumps({"seconds": elapsed, "peakRssKiB": rss,
                      "physicalEntries": physical, "liveEntries": [len(h) for h in heaps],
                      "sourceSha256": hashlib.sha256(code.encode()).hexdigest(),
                      "topKSourceSha256": hashlib.sha256(top_code.encode()).hexdigest(),
                      "inputSha256": input_hash, "outputSha256": hashlib.sha256(repr(result).encode()).hexdigest()}))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--baseline", default=BASELINE)
    parser.add_argument("--repeat", type=int, default=5)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--case", choices=CASES)
    parser.add_argument("--variant", choices=VARIANTS)
    parser.add_argument("--variants", choices=VARIANTS, nargs="+", default=["before", "sorted", "hashed"])
    args = parser.parse_args()
    if args.case:
        worker(args)
        return
    if args.repeat < 1:
        parser.error("repeat must be positive")
    base = subprocess.check_output(["git", "show", args.baseline + ":" + SOURCE], cwd=ROOT, text=True, encoding="utf-8")
    report = {"python": sys.version, "executable": sys.executable, "platform": platform.platform(),
              "cpu": next(line.split(":", 1)[1].strip() for line in Path("/proc/cpuinfo").read_text().splitlines() if line.startswith("model name")),
              "cpuAffinity": subprocess.check_output(["taskset", "-pc", str(os.getpid())], text=True).strip(), "baseline": args.baseline,
              "benchmarkSha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              "command": [sys.executable, *sys.argv], "sources": {v: source_for(base, v) for v in args.variants},
              "timing": "Construction and operations including JIT; excludes startup, loading, input setup, hashes and final tolist. RSS includes inputs. Physical entries measured at end, not peak.",
              "cases": {}}
    rng = random.Random(121511)
    for case in CASES:
        runs = {v: [] for v in args.variants}
        execution = []
        for _ in range(args.repeat):
            order = list(args.variants)
            rng.shuffle(order)
            for variant in order:
                row = json.loads(subprocess.check_output([sys.executable, __file__, "--baseline", args.baseline, "--case", case, "--variant", variant], cwd=ROOT, text=True, timeout=120))
                runs[variant].append(row)
                execution.append(variant)
        for key in ("inputSha256", "outputSha256"):
            assert len({row[key] for rows in runs.values() for row in rows}) == 1
        medians = {v: {k: statistics.median(row[k] for row in rows) for k in ("seconds", "peakRssKiB")} for v, rows in runs.items()}
        report["cases"][case] = {"runs": runs, "executionOrder": execution, "medians": medians}
        print(case, json.dumps(medians), flush=True)
    if args.output:
        args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
