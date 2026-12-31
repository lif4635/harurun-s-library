import argparse
from datetime import datetime, timezone
import gc
from hashlib import sha256
import json
from pathlib import Path
import platform
from random import Random
from statistics import median
from struct import Struct
import subprocess
import sys
from time import perf_counter
from types import ModuleType


ROOT = Path(__file__).resolve().parents[2]
BASE = "a895355d79394a780128c631374b96c0d2379d09"
SOURCE = "library_codex/spatial_structure/UnionRectangle.py"
N = 100000
SEED = 1231
CASES = {
    "sparse": 3 * N,
    "dense": N * N + (N - 1) * (2 * N - 1),
    "same_x": N * (2 * N - 1),
    "few_coordinates": 63 * 31,
    "random": None,
}
PERIMETERS = {
    "same_x": 2 * (3 * N - 1),
    "strips": 2 * N * (N + 1),
    "touching": 4 * N,
}


def rectangles(case):
    rng = Random(SEED)
    if case == "sparse":
        ys = list(range(N))
        rng.shuffle(ys)
        data = [(4 * i, 4 * i + 3, 2 * y, 2 * y + 1) for i, y in enumerate(ys)]
    elif case == "dense":
        data = [(i, i + N, i, i + N) for i in range(N)]
    elif case == "same_x":
        data = [(0, N, i, i + N) for i in range(N)]
    elif case == "strips":
        data = [(0, N, 2 * i, 2 * i + 1) for i in range(N)]
    elif case == "touching":
        data = [(i, i + 1, 0, N) for i in range(N)]
    elif case == "few_coordinates":
        data = [(i % 32, i % 32 + 32, i // 32 % 16, i // 32 % 16 + 16) for i in range(N)]
    else:
        data = []
        while len(data) < N:
            left, right = sorted((rng.randrange(-10**9, 10**9), rng.randrange(-10**9, 10**9)))
            bottom, top = sorted((rng.randrange(-10**9, 10**9), rng.randrange(-10**9, 10**9)))
            if left < right and bottom < top:
                data.append((left, right, bottom, top))
        return data
    rng.shuffle(data)
    return data


def digest(data):
    pack = Struct("<4q").pack
    h = sha256()
    for row in data:
        h.update(pack(*row))
    return h.hexdigest()


def worker(case, perimeter):
    import resource

    module = ModuleType("UnionRectangle")
    exec(compile(sys.stdin.buffer.read(), SOURCE, "exec"), module.__dict__)
    data = rectangles(case)
    input_hash = digest(data)
    measure = module.union_rectangle_perimeter if perimeter else module.union_rectangle_area
    gc.collect()
    start = perf_counter()
    value = measure(data)
    elapsed = perf_counter() - start
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    if digest(data) != input_hash:
        raise AssertionError((case, "input modified"))
    expected = (PERIMETERS if perimeter else CASES)[case]
    if type(value) is not int or (expected is not None and value != expected):
        raise AssertionError((case, value, expected))
    print(json.dumps(dict(ms=elapsed * 1000, peakKiB=peak, value=str(value), inputSha256=input_hash)))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--repeat", type=int, default=5)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--perimeter", action="store_true")
    parser.add_argument("--worker", choices=CASES.keys() | PERIMETERS.keys())
    args = parser.parse_args()
    if args.worker:
        return worker(args.worker, args.perimeter)
    if args.repeat < 1 or sys.implementation.name != "pypy" or sys.platform != "linux":
        parser.error("use Linux pypy3 and a positive repeat count")
    after = (ROOT / SOURCE).read_bytes()
    if args.perimeter:
        guard = b"if len(xs) == 2 or len(ys) == 2:"
        if after.count(guard) != 1:
            raise ValueError("common span branch changed")
        before = after.replace(guard, b"if False:")
        baseline = "two sweeps, common span optimization disabled"
    else:
        before = subprocess.check_output(["git", "show", f"{BASE}:{SOURCE}"], cwd=ROOT)
        baseline = BASE
    sources = {"before": before, "after": after}
    cpu = next((line.split(":", 1)[1].strip() for line in Path("/proc/cpuinfo").read_text().splitlines()
                if line.startswith("model name")), platform.machine())
    report = dict(measuredAt=datetime.now(timezone.utc).isoformat(), runtime=sys.version,
                  platform=platform.platform(), cpu=cpu, repeat=args.repeat, seed=SEED,
                  command=[sys.executable, *sys.argv], baseline=baseline, source=SOURCE,
                  operation="perimeter" if args.perimeter else "area",
                  sourceSha256={k: sha256(v).hexdigest() for k, v in sources.items()},
                  scriptSha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                  timing="Serial fresh processes; one call including JIT, excluding setup and validation. Peak RSS includes setup.",
                  cases={})
    cases = PERIMETERS if args.perimeter else CASES
    for index, (case, expected) in enumerate(cases.items()):
        runs = {key: [] for key in sources}
        order = []
        for trial in range(args.repeat):
            for key in reversed(sources) if (index + trial) % 2 else sources:
                cmd = [sys.executable, __file__, "--worker", case]
                if args.perimeter:
                    cmd.append("--perimeter")
                run = json.loads(subprocess.check_output(cmd, input=sources[key], timeout=60))
                runs[key].append(run)
                order.append(key)
        for field in ("inputSha256", "value"):
            if len({r[field] for rows in runs.values() for r in rows}) != 1:
                raise AssertionError((case, field, "mismatch", runs))
        summary = {k: dict(medianMs=round(median(r["ms"] for r in rows), 4),
                           maxKiB=max(r["peakKiB"] for r in rows)) for k, rows in runs.items()}
        report["cases"][case] = dict(n=N, expected=expected, order=order, runs=runs, summary=summary)
        print(case, summary, flush=True)
    if args.output:
        args.output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
