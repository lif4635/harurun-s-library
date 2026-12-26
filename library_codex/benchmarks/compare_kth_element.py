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
MODULE = "library_codex/algorithm/Search.py"
BASE = "8225580f25b1da10eb945d69cd3d6a8a3d5510e3"
SEED = 122601
N = 200000
CASES = {
    "n2048": ("random", 15),
    "n4096": ("random", 15),
    "n8192": ("random", 15),
    "n16384": ("random", 15),
    "minimum": ("random", 0),
    "maximum": ("random", N - 1),
    "second": ("random", 1),
    "second_last": ("random", N - 2),
    "low": ("random", 15),
    "high": ("random", N - 16),
    "cutoff": ("random", 31),
    "outside": ("random", 32),
    "median": ("random", N // 2),
    "ties_low": ("ties", 15),
    "ties_median": ("ties", N // 2),
    "ascending": ("ascending", 15),
    "descending": ("descending", N - 16),
    "almost_reversed": ("almost", 15),
    "bad_sample": ("outliers", 15),
}


def data(kind, size, seed=SEED):
    rng = Random(seed)
    if kind == "ascending":
        return list(range(size))
    if kind in ("descending", "almost"):
        values = list(reversed(range(size)))
        if kind == "almost":
            values[0], values[1] = values[1], values[0]
        return values
    values = [rng.randrange(8 if kind == "ties" else 1 << 60) for _ in range(size)]
    if kind == "outliers":
        for i in range(0, size, size // 512):
            values[i] = 1 << 60
    return values


def digest(value):
    return sha256(value.encode()).hexdigest()


def parameters(case):
    if case.startswith("n"):
        return int(case[1:]), 32
    return N, 4


def worker(case):
    import resource

    module = ModuleType("search")
    exec(compile(sys.stdin.read(), MODULE, "exec"), module.__dict__)
    select = module.kth_element
    kind, index = CASES[case]
    size, calls = parameters(case)
    inputs = [data(kind, size, SEED + i) for i in range(calls if size < N else 1)]
    batch = inputs if size < N else inputs * calls
    gc.collect()
    start = time.perf_counter()
    answers = [select(a, index) for a in batch]
    elapsed = time.perf_counter() - start
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    if any(a != data(kind, size, SEED + i) for i, a in enumerate(inputs)):
        raise AssertionError("input changed")
    expected = [sorted(a)[index] for a in inputs]
    if answers != (expected if size < N else expected * calls):
        raise AssertionError((case, answers))
    print(json.dumps(dict(seconds=elapsed, peakKiB=peak, inputSha256=digest(repr(inputs)),
                          outputSha256=digest(repr(answers)))))


def sources(revision):
    def read(ref):
        if ref == "working":
            return (ROOT / MODULE).read_text(encoding="utf-8")
        return subprocess.check_output(["git", "show", ref + ":" + MODULE], cwd=ROOT,
                                       text=True, encoding="utf-8")

    before = read(BASE)
    current = read(revision)
    heap = "from heapq import nlargest, nsmallest\n" + before.replace("    left = 0", """    if index < 32:
        return nsmallest(index + 1, values)[-1]
    if index >= size - 32:
        return nlargest(size - index, values)[-1]
    left = 0""")
    ordered = "def kth_element(a, i): return sorted(a)[i]"
    early = current.replace("size >= 8192", "size >= 2048")
    start = current.index("        low = index < 32")
    end = current.index("    left = 0", start)
    unbounded = current[:start] + """        if index < 32:
            bound = sample[index]
            values = [x for x in values if x < bound]
            if len(values) <= index:
                return bound
        else:
            offset = size - index
            bound = sample[-offset]
            values = [x for x in values if bound < x]
            if len(values) < offset:
                return bound
            index = len(values) - offset
        size = len(values)
    elif borrowed:
        values = list(values)

""" + current[end:]
    return {"before": before, "heap": heap, "sorted": ordered, "early": early,
            "unbounded": unbounded, "after": current}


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
    cases = CASES
    report = {
        "baseline": BASE, "revision": args.revision, "command": [sys.executable, *sys.argv],
        "seed": SEED, "python": sys.version, "platform": platform.platform(),
        "cpu": next(line.split(":", 1)[1].strip() for line in Path("/proc/cpuinfo").read_text().splitlines()
                    if line.startswith("model name")),
        "scriptSha256": digest(Path(__file__).read_text(encoding="utf-8")),
        "sources": versions, "sha256": {k: digest(v) for k, v in versions.items()}, "cases": {},
    }
    rng = Random(SEED)
    for case in cases:
        kind, index = CASES[case]
        order = []
        size, calls = parameters(case)
        variants = ["before", "after"]
        if size < N:
            if size < 8192:
                variants.append("early")
        else:
            variants.append("sorted")
            if min(index, size - 1 - index) < 32:
                variants.extend(["heap", "unbounded"])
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
        medians = {v: [round(1000 * median(r["seconds"] for r in rows), 3),
                       median(r["peakKiB"] for r in rows)] for v, rows in runs.items()}
        report["cases"][case] = dict(kind=kind, index=index, size=size, calls=calls,
                                     order=order, runs=runs, medianMsKiB=medians)
        print(case, medians, flush=True)
    if args.output:
        args.output.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
