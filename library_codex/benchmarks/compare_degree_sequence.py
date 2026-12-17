import argparse
import gc
import hashlib
import heapq
import json
import platform
import random
import statistics
import subprocess
import sys
import time
import types
from array import array
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
BASE = "85e93581c04eccef98982b0d371e86ae46377605"
PATH = "library_codex/graph/DegreeSequence.py"
SEED = 261217
CASES = {
    "check": (300000, 0, 4),
    "sparse": (80000, 0, 4),
    "star": (100000, 0, 0),
    "dense": (1000, 0, 800),
    "impossible": (80000, 0, 0),
    "small": (16, 0, 4),
    "rectangular": (60000, 120000, 4),
    "square": (800, 800, 600),
    "zero": (30000, 500000, 0),
    "infeasible": (50000, 30000, 0),
}


def digest(data):
    return hashlib.sha256(data.encode()).hexdigest()


def inputs(case):
    n, m, d = CASES[case]
    if case == "star":
        return [n - 1] + [1] * (n - 1), []
    if case == "impossible":
        return [n - 1] * (n // 2) + [1] * (n // 2), []
    if case == "infeasible":
        return [m] * (n // 2) + [0] * (n // 2), [n] * (m // 2) + [0] * (m // 2)
    rng = random.Random(SEED)
    left = [d] * n
    if m:
        right = [n * d // m] * m
    else:
        right = []
    if case in ("sparse", "check", "rectangular"):
        for _ in range(n // 3):
            left[rng.randrange(n)] += 1
            (right if m else left)[rng.randrange(m or n)] += 1
    return left, right


def heap_bipartite(left, right):
    if sum(left) != sum(right):
        return None
    heap = [(-d, j) for j, d in enumerate(right) if d]
    heapq.heapify(heap)
    edges = []
    for i, need in enumerate(left):
        if need > len(heap):
            return None
        pending = []
        for _ in range(need):
            d, j = heapq.heappop(heap)
            edges.append((i, j))
            if d < -1:
                pending.append((d + 1, j))
        for entry in pending:
            heapq.heappush(heap, entry)
    return edges


def verify(case, left, right, out):
    if case == "check":
        assert out is True
        return
    if case in ("impossible", "infeasible"):
        assert out is None
        return
    assert len(out) == sum(left) // (1 if right else 2)
    seen = set()
    a, b = left.copy(), right.copy()
    if not right:
        b = a
    for i, j in out:
        assert 0 <= i < len(a) and 0 <= j < len(b)
        assert right or i != j
        a[i] -= 1
        b[j] -= 1
        seen.add((i, j) if right or i < j else (j, i))
    assert len(seen) == len(out) and not any(a) and not any(b)


def worker(case, variant):
    import resource

    module = types.ModuleType("degree")
    exec(compile(sys.stdin.read(), PATH, "exec"), module.__dict__)
    left, right = inputs(case)
    if case == "check":
        solve = module.is_graphical
    elif right:
        solve = heap_bipartite if variant == "heap" else module.realize_bipartite
    else:
        solve = module.realize
    args = (left, right) if right else (left,)
    before = left.copy(), right.copy()
    fingerprint = hashlib.sha256(array("i", left).tobytes() + array("i", right).tobytes()).hexdigest()
    loops = 10000 if case == "small" else 1
    gc.collect()
    start = time.perf_counter()
    for _ in range(loops):
        out = solve(*args)
    elapsed = time.perf_counter() - start
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    assert before == (left, right)
    verify(case, left, right, out)
    print(json.dumps({"seconds": elapsed, "peakKiB": peak, "inputSha256": fingerprint,
                      "outputSha256": digest(repr(out)), "loops": loops, "verified": True}))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--worker", nargs=2)
    parser.add_argument("--repeat", type=int, default=5)
    parser.add_argument("--case", choices=CASES)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if args.worker:
        worker(*args.worker)
        return
    if args.repeat < 1 or not __debug__:
        parser.error("require a positive repeat count and enabled assertions")
    sources = {
        "old": subprocess.check_output(["git", "show", BASE + ":" + PATH], cwd=ROOT, text=True, encoding="utf-8"),
        "new": (ROOT / PATH).read_text(encoding="utf-8"),
    }
    report = {
        "baseline": BASE, "command": [sys.executable, *sys.argv], "seed": SEED,
        "platform": platform.platform(), "python": sys.version,
        "cpu": next(line.split(":", 1)[1].strip() for line in Path("/proc/cpuinfo").read_text().splitlines()
                    if line.startswith("model name")),
        "scriptSha256": digest(Path(__file__).read_text(encoding="utf-8")),
        "sources": sources, "sha256": {k: digest(v) for k, v in sources.items()},
        "cases": {},
    }
    rng = random.Random(SEED)
    for case, (n, m, d) in CASES.items():
        if args.case and case != args.case:
            continue
        runs = {"heap" if m else "old": [], "new": []}
        order = []
        for _ in range(args.repeat):
            for variant in rng.sample(list(runs), 2):
                order.append(variant)
                data = subprocess.check_output(
                    [sys.executable, __file__, "--worker", case, variant],
                    input=sources.get(variant, ""), text=True, timeout=90, cwd=ROOT,
                )
                runs[variant].append(json.loads(data))
        assert len({r["inputSha256"] for rows in runs.values() for r in rows}) == 1
        for rows in runs.values():
            assert len({r["outputSha256"] for r in rows}) == 1
        medians = {v: {k: statistics.median(r[k] for r in rows) for k in ("seconds", "peakKiB")}
                   for v, rows in runs.items()}
        report["cases"][case] = {"n": n, "m": m, "degree": d, "order": order, "runs": runs, "medians": medians}
        print(case, medians, flush=True)
    if args.output:
        args.output.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
