import argparse
import gc
from hashlib import sha256
import json
from pathlib import Path
import platform
from random import Random
from statistics import median
import subprocess
import sys
import time
from types import ModuleType


ROOT = Path(__file__).resolve().parents[2]
BASE = "8d72a29979f91b05128e524ca0217f94f5322b3d"
SEED = 122603
N = 8192
CASES = {"fixed": 40000, "near": 40000, "random": 320, "toggle": 160,
         "lower": 320, "duplicates": 320, "updates": 40000}
PHASES = ("build", "operations")


def data(case):
    rng = Random(SEED)
    q = CASES[case]
    bound = 8 if case == "duplicates" else 10**9
    values = [rng.randint(-bound, bound) for _ in range(N + q)]
    if case == "near":
        ks = [N // 2 + (i & 1) for i in range(q)]
    elif case == "toggle":
        ks = [0 if i % 2 == 0 else N for i in range(q)]
    elif case in ("fixed", "updates"):
        ks = [N // 2] * q
    else:
        ks = [rng.randrange(N + 1) for _ in range(q)]
    return values, ks


def digest(value):
    return sha256(value.encode()).hexdigest()


def worker(case):
    import resource

    module = ModuleType("topk")
    exec(compile(sys.stdin.read(), "<topk>", "exec"), module.__dict__)
    heap = hasattr(module, "TopKSum")
    values, ks = data(case)
    lower = case == "lower"
    fixed = case in ("fixed", "updates")
    gc.collect()
    start = time.perf_counter()
    tree = module.TopKSum(N // 2, largest=not lower) if heap else module.SumMultiset()
    for i in range(N):
        tree.add(values[i])
    build = time.perf_counter() - start
    build_peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    if not heap:
        query = tree.sum_k_smallest if lower else tree.sum_k_largest
    answers = []
    start = time.perf_counter()
    for i, k in enumerate(ks):
        tree.discard(values[i])
        tree.add(values[i + N])
        if case == "updates" and i + 1 != len(ks):
            continue
        if heap:
            if not fixed:
                tree.set_k(k)
            answers.append(tree.sum())
        else:
            answers.append(query(k))
    elapsed = time.perf_counter() - start
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    samples = [len(ks) - 1] if case == "updates" else range(0, len(ks), max(1, len(ks) // 16))
    for i in samples:
        want = sum(sorted(values[i+1:i+N+1], reverse=not lower)[:ks[i]])
        if answers[i if case != "updates" else -1] != want:
            raise AssertionError((case, i))
    print(json.dumps(dict(seconds=[build, elapsed], buildPeakKiB=build_peak, peakKiB=peak,
                          inputSha256=digest(repr((values, ks))), outputSha256=digest(repr(answers)))))


def sources(revision):
    def read(ref, path):
        if ref == "working":
            return (ROOT / path).read_text(encoding="utf-8")
        return subprocess.check_output(["git", "show", ref + ":" + path], cwd=ROOT,
                                       text=True, encoding="utf-8")

    heap = read(BASE, "library_codex/sequence_structure/ErasableHeap.py")
    topk = read(BASE, "library_codex/ordered_set/TopKSum.py").replace(
        "from library_codex.sequence_structure.ErasableHeap import ErasableHeap", heap
    )
    return {"heap": topk, "tree": read(revision, "library_codex/ordered_set/SumMultiset.py")}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--worker", choices=CASES)
    parser.add_argument("--repeat", type=int, default=5)
    parser.add_argument("--revision", default="working")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if args.worker:
        return worker(args.worker)
    if args.repeat < 1:
        parser.error("--repeat must be positive")
    versions = sources(args.revision)
    report = {
        "baseline": BASE, "revision": args.revision, "command": [sys.executable, *sys.argv],
        "phases": PHASES, "seed": SEED, "python": sys.version, "platform": platform.platform(),
        "cpu": next(line.split(":", 1)[1].strip() for line in Path("/proc/cpuinfo").read_text().splitlines()
                    if line.startswith("model name")),
        "scriptSha256": digest(Path(__file__).read_text(encoding="utf-8")),
        "sources": versions, "sha256": {k: digest(v) for k, v in versions.items()}, "cases": {},
    }
    rng = Random(SEED)
    for case in CASES:
        order = []
        variants = tuple(versions)
        runs = {v: [] for v in variants}
        for _ in range(args.repeat):
            for variant in rng.sample(variants, len(variants)):
                raw = subprocess.check_output([sys.executable, __file__, "--worker", case],
                                              cwd=ROOT, text=True, input=versions[variant], timeout=90)
                runs[variant].append(json.loads(raw))
                order.append(variant)
        for field in ("inputSha256", "outputSha256"):
            if len({r[field] for rows in runs.values() for r in rows}) != 1:
                raise AssertionError((case, field))
        medians = {}
        for variant, rows in runs.items():
            ms = [round(1000 * median(r["seconds"][i] for r in rows), 3) for i in range(len(PHASES))]
            medians[variant] = ms + [median(r[k] for r in rows) for k in ("buildPeakKiB", "peakKiB")]
        report["cases"][case] = dict(n=N, updates=CASES[case], order=order, runs=runs, medianMsKiB=medians)
        print(case, medians, flush=True)
    if args.output:
        args.output.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
