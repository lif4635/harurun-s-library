import argparse
from datetime import datetime, timezone
import gc
from hashlib import sha256
import json
import math
from pathlib import Path
import platform
from statistics import median
import subprocess
import sys
from time import perf_counter
from types import ModuleType


ROOT = Path(__file__).resolve().parents[2]
BASE = "f5d697185510449a7f41ffe597dcd49845099ea8"
SOURCE = "library_codex/algorithm/PermutationGroup.py"
CASES = {
    "small": (3, 500, 6),
    "cyclic50": (50, 1, 50),
    "symmetric50": (50, 1, math.factorial(50)),
    "alternating40": (40, 1, math.factorial(40) // 2),
    "diagonal50": (50, 1, math.factorial(25)),
    "disjoint50": (50, 1, 1 << 25),
    "repeated_sparse50": (50, 1, 1 << 5),
}


def generators(case, n):
    identity = list(range(n))
    if case == "cyclic50":
        return [identity[1:] + [0]]
    if case in ("small", "symmetric50"):
        return [identity[1:] + [0], [1, 0] + identity[2:]]
    if case == "alternating40":
        return [[1, 2, 0] + identity[3:], [0] + identity[2:] + [1]]
    if case == "diagonal50":
        half = n // 2
        cycle = list(range(1, half)) + [0]
        swap = [1, 0] + list(range(2, half))
        return [p + [x + half for x in p] for p in (cycle, swap)]
    perms = []
    for i in range(n // 2 if case == "disjoint50" else 100):
        j = 2 * (i if case == "disjoint50" else i % 5)
        p = identity[:]
        p[j], p[j + 1] = p[j + 1], p[j]
        perms.append(p)
    return perms


def digest(perms):
    return sha256(json.dumps(perms, separators=(",", ":")).encode()).hexdigest()


def worker(case, variant):
    import resource

    module = ModuleType("PermutationGroup")
    exec(compile(sys.stdin.buffer.read(), SOURCE, "exec"), module.__dict__)
    if variant == "before":
        simplify = module.simplify_permutation_subgroup

        def order(n, perms):
            return math.prod(len(row) for row in simplify(n, perms, False)[1:])
    else:
        order = module.permutation_group_order
    n, calls, expected = CASES[case]
    perms = generators(case, n)
    input_hash = digest(perms)
    gc.collect()
    start = perf_counter()
    results = [order(n, perms) for _ in range(calls)]
    elapsed = perf_counter() - start
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    if digest(perms) != input_hash:
        raise AssertionError("input modified")
    for result in results:
        if type(result) is not int or result != expected:
            raise AssertionError((case, variant, result, expected))
    print(json.dumps(dict(ms=elapsed * 1000, peakKiB=peak, groupOrder=str(results[0]), inputSha256=input_hash)))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--repeat", type=int, default=5)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--worker", choices=CASES)
    parser.add_argument("--variant", choices=("before", "after"))
    args = parser.parse_args()
    if args.worker and args.variant:
        return worker(args.worker, args.variant)
    if args.worker or args.variant:
        parser.error("--worker and --variant must be used together")
    if args.repeat < 1 or sys.implementation.name != "pypy":
        parser.error("use pypy3 and a positive repeat count")
    sources = {"before": subprocess.check_output(["git", "show", f"{BASE}:{SOURCE}"], cwd=ROOT),
               "after": (ROOT / SOURCE).read_bytes()}
    cpu = next((line.split(":", 1)[1].strip() for line in Path("/proc/cpuinfo").read_text().splitlines()
                if line.startswith("model name")), platform.machine())
    report = dict(measuredAt=datetime.now(timezone.utc).isoformat(), runtime=sys.version,
                  platform=platform.platform(), cpu=cpu, repeat=args.repeat,
                  command=[sys.executable, *sys.argv], baseline=BASE, source=SOURCE,
                  sourceSha256={k: sha256(v).hexdigest() for k, v in sources.items()},
                  scriptSha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                  before="math.prod(len(row) for row in simplify_permutation_subgroup(n, perms, False)[1:])",
                  after="permutation_group_order(n, perms)",
                  timing="Serial fresh processes; total for all calls including JIT, excluding setup and validation. Peak RSS includes setup.",
                  cases={})
    for index, (case, (n, calls, expected)) in enumerate(CASES.items()):
        runs = {key: [] for key in sources}
        order = []
        for trial in range(args.repeat):
            for key in reversed(sources) if (index + trial) % 2 else sources:
                cmd = [sys.executable, __file__, "--worker", case, "--variant", key]
                run = json.loads(subprocess.check_output(cmd, input=sources[key], timeout=60))
                runs[key].append(run)
                order.append(key)
        if len({r["inputSha256"] for rows in runs.values() for r in rows}) != 1:
            raise AssertionError((case, "input mismatch"))
        summary = {k: dict(medianMs=round(median(r["ms"] for r in rows), 4),
                           maxKiB=max(r["peakKiB"] for r in rows)) for k, rows in runs.items()}
        report["cases"][case] = dict(n=n, generators=len(generators(case, n)), calls=calls,
                                     expectedOrder=str(expected), order=order, runs=runs, summary=summary)
        print(case, summary, flush=True)
    if args.output:
        args.output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
