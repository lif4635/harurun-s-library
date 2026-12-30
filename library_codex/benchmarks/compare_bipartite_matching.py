import argparse
from array import array
from datetime import datetime, timezone
import gc
from hashlib import sha256
from itertools import chain
import json
from pathlib import Path
import platform
from random import Random
from statistics import median
import subprocess
import sys
from time import perf_counter
from types import ModuleType


ROOT = Path(__file__).resolve().parents[2]
BASE = "8da73f739ec10ebaa1d4aac50873e0c573040540"
SOURCE = "library_codex/graph_matching/BipartiteMatching.py"
SEED = 123101
N = 100_000
CASES = ("random", "cycle", "star", "solved_random")


def build(cls, case):
    rng = Random(SEED)
    bm = cls(N, N)
    if case == "cycle":
        left, right = list(range(N)), list(range(N))
        rng.shuffle(left)
        rng.shuffle(right)
        for i, u in enumerate(left):
            bm.add_edge(u, right[i])
            bm.add_edge(u, right[i - 1])
    elif case == "star":
        for u in range(N):
            bm.add_edge(u, 0)
    else:
        for _ in range(2 * N):
            bm.add_edge(rng.randrange(N), rng.randrange(N))
    return bm


def digest(graph):
    h = sha256(array("I", map(len, graph)))
    h.update(array("I", chain.from_iterable(graph)))
    return h.hexdigest()


def mask(vertices):
    selected = bytearray(N)
    for v in vertices:
        if not 0 <= v < N or selected[v]:
            raise AssertionError(("invalid vertex", v))
        selected[v] = 1
    return selected


def check(bm, independent, cover):
    left, right = map(mask, independent)
    if cover is not None:
        cover_left, cover_right = map(mask, cover)
        for selected, covered in ((left, cover_left), (right, cover_right)):
            if any(a == b for a, b in zip(selected, covered)):
                raise AssertionError("cover is not the complement")
    size = 0
    for u, edges in enumerate(bm.graph):
        if left[u] and any(right[v] for v in edges):
            raise AssertionError(("uncovered edge", u))
        v = bm.match_left[u]
        if v != -1:
            if v not in edges or bm.match_right[v] != u:
                raise AssertionError(("invalid matching", u, v))
            size += 1
    cover_size = 2 * N - sum(left) - sum(right)
    if not size == N - bm.match_right.count(-1) == bm.matching_size == cover_size:
        raise AssertionError("matching and cover sizes differ")
    return size


def worker(case):
    import resource

    module = ModuleType("BipartiteMatching")
    exec(compile(sys.stdin.buffer.read(), SOURCE, "exec"), module.__dict__)
    bm = build(module.BipartiteMatching, case)
    input_hash = digest(bm.graph)
    solved = case == "solved_random"
    if solved:
        bm.solve()
    gc.collect()
    start = perf_counter()
    independent = bm.maximum_independent_set()
    cover = bm.minimum_vertex_cover() if solved else None
    elapsed = perf_counter() - start
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    if solved and cover is None:
        raise AssertionError("missing cover")
    if digest(bm.graph) != input_hash:
        raise AssertionError("input modified")
    size = check(bm, independent, cover)
    print(json.dumps(dict(ms=elapsed * 1000, peakKiB=peak, matchingSize=size, inputSha256=input_hash)))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--repeat", type=int, default=5)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--worker", choices=CASES)
    args = parser.parse_args()
    if args.worker:
        return worker(args.worker)
    if args.repeat < 1 or sys.implementation.name != "pypy":
        parser.error("use pypy3 and a positive repeat count")
    sources = {"before": subprocess.check_output(["git", "show", f"{BASE}:{SOURCE}"], cwd=ROOT),
               "after": (ROOT / SOURCE).read_bytes()}
    cpu = next((line.split(":", 1)[1].strip() for line in Path("/proc/cpuinfo").read_text().splitlines()
                if line.startswith("model name")), platform.machine())
    report = dict(measuredAt=datetime.now(timezone.utc).isoformat(), runtime=sys.version,
                  platform=platform.platform(), cpu=cpu, seed=SEED, repeat=args.repeat,
                  command=[sys.executable, *sys.argv], baseline=BASE, source=SOURCE,
                  sourceSha256={k: sha256(v).hexdigest() for k, v in sources.items()},
                  scriptSha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                  timing="Serial fresh processes; excludes construction, prior solve and validation. Peak RSS includes setup.",
                  cases={})
    rng = Random(SEED)
    for case in CASES:
        runs = {key: [] for key in sources}
        order = []
        for _ in range(args.repeat):
            for key in rng.sample(list(sources), 2):
                cmd = [sys.executable, __file__, "--worker", case]
                run = json.loads(subprocess.check_output(cmd, input=sources[key], timeout=60))
                runs[key].append(run)
                order.append(key)
        for field in ("inputSha256", "matchingSize"):
            if len({r[field] for rows in runs.values() for r in rows}) != 1:
                raise AssertionError((case, field))
        summary = {k: dict(medianMs=round(median(r["ms"] for r in rows), 4),
                           maxKiB=max(r["peakKiB"] for r in rows)) for k, rows in runs.items()}
        name = "maximum_independent_set"
        if case == "solved_random":
            name += " + minimum_vertex_cover"
        report["cases"][case] = dict(left=N, right=N, edges=N if case == "star" else 2 * N,
                                     function=name, order=order, runs=runs, summary=summary)
        print(case, summary, flush=True)
    if args.output:
        args.output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
