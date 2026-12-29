import argparse
from array import array
import gc
from hashlib import sha256
import json
from pathlib import Path
import platform
from random import Random
from statistics import median
import subprocess
import sys
from time import perf_counter

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from library_codex.combinatorics import PermutationConstruction as implementation


SEED = 261229
N = 300000
CASES = {
    "pairs": (N, N // 2, 2),
    "medium": (N, 501, 600),
    "long": (N, 2, N - 1),
    "short_tail": (N, N - 1, 2),
    "one_inversion": (N, 1),
    "interior": (N, N * (N - 1) // 6),
    "near_max": (N, N * (N - 1) // 2 - 1),
}


def left_blocks(n, a, b):
    if n == a == b == 0:
        return []
    if min(a, b) <= 0 or not a + b - 1 <= n <= a * b:
        return None
    p = []
    start = 0
    for left in range(a - 1, -1, -1):
        end = max(start + 1, n - left * b)
        p.extend(range(end - 1, start - 1, -1))
        start = end
    return p


def left_inversions(n, k):
    if n < 0 or not 0 <= k <= n * (n - 1) // 2:
        return None
    if k == 0:
        return list(range(n))
    p = []
    for i in range(n):
        remaining = n - i - 1
        rank = k - remaining * (remaining - 1) // 2
        if rank > 0:
            pivot = i + rank
            p.append(pivot)
            p.extend(range(n - 1, pivot, -1))
            p.extend(range(pivot - 1, i - 1, -1))
            break
        p.append(i)
    return p


def worker(case, variant):
    import resource

    params = CASES[case]
    if len(params) == 3:
        solve = left_blocks if variant == "scan" else implementation.lis_lds_permutation
    else:
        solve = left_inversions if variant == "scan" else implementation.inversion_permutation
    gc.collect()
    start = perf_counter()
    p = solve(*params)
    elapsed = perf_counter() - start
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    assert len(p) == params[0]
    digest = sha256(array("i", p)).hexdigest()
    print(json.dumps(dict(ms=elapsed * 1000, peakKiB=peak, outputSha256=digest)))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--repeat", type=int, default=5)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--worker", choices=CASES)
    parser.add_argument("--variant", choices=["scan", "library"])
    args = parser.parse_args()
    if args.worker:
        return worker(args.worker, args.variant)
    if args.repeat < 1:
        parser.error("--repeat must be positive")
    cpu = next(line.split(":", 1)[1].strip() for line in Path("/proc/cpuinfo").read_text().splitlines()
               if line.startswith("model name"))
    sources = [Path(__file__).resolve(), Path(implementation.__file__).resolve()]
    report = dict(runtime=sys.version, cpu=cpu, platform=platform.platform(), seed=SEED,
                  sourceSha256={path.relative_to(ROOT).as_posix(): sha256(path.read_bytes()).hexdigest()
                                for path in sources}, repeat=args.repeat,
                  timing="Serial fresh processes. Construction includes JIT, excludes imports and digest.",
                  cases={})
    rng = Random(SEED)
    for case, params in CASES.items():
        runs = {"scan": [], "library": []}
        order = []
        for _ in range(args.repeat):
            for variant in rng.sample(list(runs), len(runs)):
                cmd = [sys.executable, __file__, "--worker", case, "--variant", variant]
                runs[variant].append(json.loads(subprocess.check_output(cmd, timeout=30)))
                order.append(variant)
        if len({run["outputSha256"] for rows in runs.values() for run in rows}) != 1:
            raise AssertionError(case)
        summary = {key: dict(medianMs=round(median(row["ms"] for row in rows), 4),
                             maxKiB=max(row["peakKiB"] for row in rows))
                   for key, rows in runs.items()}
        report["cases"][case] = dict(params=params, order=order, runs=runs, summary=summary)
        print(case, summary, flush=True)
    if args.output:
        args.output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
