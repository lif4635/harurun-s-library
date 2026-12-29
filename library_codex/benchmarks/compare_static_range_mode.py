import argparse
from bisect import bisect_left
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
from types import ModuleType


ROOT = Path(__file__).resolve().parents[2]
BASE = "b0dd9daee81b55f3db8c747b7b29e3c5a3c23d9a"
SOURCE = "library_codex/range_query/StaticRangeMode.py"
SEED = 122919
N = Q = 20000
CASES = {"binary": 2, "distinct": N, "few": 13, "many": N // 10, "short": N // 10}
VARIANTS = ("before_mode", "after_mode", "before_index", "after_index")


def data(case):
    rng = Random(SEED)
    if case == "distinct":
        values = list(range(N))
        rng.shuffle(values)
    else:
        values = [rng.randrange(CASES[case]) for _ in range(N)]
    rng = Random(SEED + 1)
    queries = []
    for _ in range(Q):
        left = rng.randrange(N)
        if case == "short":
            right = min(N, left + rng.randint(1, 8))
        else:
            other = rng.randrange(N)
            left, right = min(left, other), max(left, other) + 1
        queries.append((left, right))
    return values, queries


def worker(case, variant):
    import resource

    module = ModuleType("StaticRangeMode")
    exec(compile(sys.stdin.buffer.read(), SOURCE, "exec"), module.__dict__)
    values, queries = data(case)
    gc.collect()
    start = perf_counter()
    table = module.StaticRangeMode(values)
    built = perf_counter()
    if variant == "before_index":
        mode = table.mode
        positions = table.positions
        answers = []
        for left, right in queries:
            value, count = mode(left, right)
            row = positions[value]
            answers.append((row[bisect_left(row, left)], count))
    else:
        query = table.mode_index if variant == "after_index" else table.mode
        answers = [query(left, right) for left, right in queries]
    end = perf_counter()
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    print(json.dumps(dict(buildMs=(built - start) * 1000, queryMs=(end - built) * 1000,
                          totalMs=(end - start) * 1000, peakKiB=peak,
                          inputSha256=sha256(repr((values, queries)).encode()).hexdigest(),
                          outputSha256=sha256(repr(answers).encode()).hexdigest())))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--repeat", type=int, default=5)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--worker", choices=CASES)
    parser.add_argument("--variant", choices=VARIANTS)
    args = parser.parse_args()
    if args.worker:
        return worker(args.worker, args.variant)
    if args.repeat < 1:
        parser.error("--repeat must be positive")
    sources = {"before": subprocess.check_output(["git", "show", f"{BASE}:{SOURCE}"], cwd=ROOT),
               "after": (ROOT / SOURCE).read_bytes()}
    cpu = next((line.split(":", 1)[1].strip() for line in Path("/proc/cpuinfo").read_text().splitlines()
                if line.startswith("model name")), platform.machine())
    report = dict(runtime=sys.version, platform=platform.platform(), cpu=cpu, seed=SEED,
                  n=N, q=Q, repeat=args.repeat, command=[sys.executable, *sys.argv],
                  baseline=BASE, source=SOURCE,
                  sourceSha256={k: sha256(v).hexdigest() for k, v in sources.items()},
                  scriptSha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                  timing="Serial fresh processes; includes JIT and answer storage, excludes source loading, input generation and checksums. RSS includes inputs and answers.",
                  cases={})
    rng = Random(SEED)
    for case, alphabet in CASES.items():
        runs = {v: [] for v in VARIANTS}
        order = []
        for _ in range(args.repeat):
            for variant in rng.sample(VARIANTS, len(VARIANTS)):
                cmd = [sys.executable, __file__, "--worker", case, "--variant", variant]
                source = sources[variant.split("_")[0]]
                run = json.loads(subprocess.check_output(cmd, input=source, timeout=60))
                runs[variant].append(run)
                order.append(variant)
        if len({r["inputSha256"] for rows in runs.values() for r in rows}) != 1:
            raise AssertionError((case, "input"))
        for kind in ("mode", "index"):
            if len({r["outputSha256"] for v in VARIANTS if v.endswith(kind) for r in runs[v]}) != 1:
                raise AssertionError((case, kind))
        summary = {}
        for v, rows in runs.items():
            stats = {k: round(median(r[k] for r in rows), 4) for k in ("buildMs", "queryMs", "totalMs")}
            stats["maxKiB"] = max(r["peakKiB"] for r in rows)
            summary[v] = stats
        report["cases"][case] = dict(alphabet=alphabet, order=order, runs=runs, summary=summary)
        print(case, summary, flush=True)
    if args.output:
        args.output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
