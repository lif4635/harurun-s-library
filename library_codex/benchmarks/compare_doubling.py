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
MODULE = "library_codex/algorithm/Doubling.py"
BASE = "4fdf6ff1e30cf2a24072f9c076289a9b01ebeaea"
SEED = 122511
N = 32768
Q = 60000
K = (1 << 60) - 1
CASES = ("build", "build_sum", "small", "sparse", "random", "dense",
         "small_sum", "sparse_sum", "random_sum", "dense_sum")


def data(case):
    rng = Random(SEED)
    successor = [rng.randrange(N) for _ in range(N)]
    values = [rng.randint(-1, 1) for _ in range(N)] if case.endswith("_sum") else None
    rng = Random(SEED + 1)
    starts = [rng.randrange(N) for _ in range(Q)]
    kind = case.split("_")[0]
    if kind == "build":
        return successor, values, []
    if kind == "small":
        steps = [rng.getrandbits(5) for _ in starts]
    elif kind == "sparse":
        steps = [1 << rng.randrange(60) for _ in starts]
    elif kind == "random":
        steps = [rng.getrandbits(60) for _ in starts]
    else:
        steps = [K ^ (1 << rng.randrange(60)) for _ in starts]
    return successor, values, list(zip(starts, steps))


def digest(value):
    return sha256(value.encode()).hexdigest()


def worker(case):
    import resource

    module = ModuleType("doubling")
    exec(compile(sys.stdin.read(), MODULE, "exec"), module.__dict__)
    successor, values, queries = data(case)
    if queries:
        moves = module.Doubling(successor, K, values)
        query = moves.jump if values is None else moves.jump_with_sum
    gc.collect()
    start = time.perf_counter()
    if queries:
        answers = [query(v, k) for v, k in queries]
    else:
        moves = module.Doubling(successor, K, values)
        answers = (moves.table, moves.sums)
    elapsed = time.perf_counter() - start
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    print(json.dumps(dict(seconds=elapsed, peakKiB=peak,
                          inputSha256=digest(repr((successor, K, values, queries))),
                          outputSha256=digest(repr(answers)))))


def sources(revision):
    def read(ref):
        if ref == "working":
            return (ROOT / MODULE).read_text(encoding="utf-8")
        return subprocess.check_output(["git", "show", ref + ":" + MODULE], cwd=ROOT,
                                       text=True, encoding="utf-8")

    before = read(BASE)
    current = read(revision)
    guarded = current.split("    def jump(")[0] + "    def jump(" + before.split("    def jump(")[1].replace(
        "        level = 0", "        self._check(vertex, steps)\n        level = 0"
    )
    absolute = current.replace("        level = -1\n", "").replace(
        "shift = (steps & -steps).bit_length()\n            level += shift",
        "level = (steps & -steps).bit_length() - 1",
    ).replace("steps >>= shift", "steps &= steps - 1")
    count = absolute.replace("(steps & -steps).bit_length() - 1", "((steps - 1) & ~steps).bit_count()")
    return {"before": before, "checked_scan": guarded, "absolute": absolute,
            "count": count, "after": current}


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
        "seed": SEED, "python": sys.version, "platform": platform.platform(),
        "cpu": next(line.split(":", 1)[1].strip() for line in Path("/proc/cpuinfo").read_text().splitlines()
                    if line.startswith("model name")),
        "scriptSha256": digest(Path(__file__).read_text(encoding="utf-8")),
        "sources": versions, "sha256": {k: digest(v) for k, v in versions.items()}, "cases": {},
    }
    rng = Random(SEED)
    for case in CASES:
        order = []
        variants = ("before", "after") if case.startswith("build") else tuple(versions)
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
        report["cases"][case] = dict(n=N, maxSteps=K, queries=0 if case.startswith("build") else Q,
                                     order=order, runs=runs, medianMsKiB=medians)
        print(case, medians, flush=True)
    if args.output:
        args.output.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
