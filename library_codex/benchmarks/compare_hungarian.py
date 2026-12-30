import argparse
from datetime import datetime, timezone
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
BASE = "c35ac00d3f59ad6979b7756d2e2e6534cf9852d5"
SOURCE = "library_codex/graph_matching/Hungarian.py"
SEED = 123011
CASES = {
    "small": (8, 8, "hungarian"),
    "random": (500, 500, "hungarian"),
    "wide": (160, 800, "hungarian"),
    "wide_max": (200, 1400, "hungarian_max"),
    "ties": (240, 240, "hungarian"),
    "monge": (240, 240, "hungarian"),
    "permuted_monge": (240, 240, "hungarian"),
    "diagonal": (500, 500, "hungarian"),
    "contended": (240, 240, "hungarian"),
}


def data(case):
    rng = Random(SEED)
    n, m, _ = CASES[case]
    if case in ("monge", "permuted_monge"):
        rows, cols = list(range(n)), list(range(m))
        if case == "permuted_monge":
            rng.shuffle(rows)
            rng.shuffle(cols)
        return [[(i // 2 - j) ** 2 for j in cols] for i in rows]
    if case == "diagonal":
        return [[0 if i == j else rng.randint(1, 10**6) for j in range(m)] for i in range(n)]
    if case == "contended":
        return [[1024 * j + rng.randrange(32) for j in range(m)] for _ in range(n)]
    if case == "ties":
        return [[rng.randrange(4) for _ in range(m)] for _ in range(n)]
    low = 0 if case == "random" else -10**6
    return [[rng.randint(low, 10**6) for _ in range(m)] for _ in range(n)]


def digest(matrix):
    h = sha256()
    for row in matrix:
        h.update(repr(row).encode())
    return h.hexdigest()


def worker(case, skip_transfer):
    import resource

    module = ModuleType("Hungarian")
    exec(compile(sys.stdin.buffer.read(), SOURCE, "exec"), module.__dict__)
    if skip_transfer:
        module._transfer = lambda *args: None
    n, m, name = CASES[case]
    solve = getattr(module, name)
    cost = data(case)
    input_hash = digest(cost)
    gc.collect()
    start = perf_counter()
    value, assignment = solve(cost)
    elapsed = perf_counter() - start
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    if input_hash != digest(cost):
        raise AssertionError((case, "input modified"))
    if len(assignment) != n or len(set(assignment)) != n or any(not 0 <= j < m for j in assignment):
        raise AssertionError((case, "invalid assignment"))
    if value != sum(cost[i][j] for i, j in enumerate(assignment)):
        raise AssertionError((case, "incorrect sum"))
    if case in ("monge", "permuted_monge") and value != sum((i // 2 - i) ** 2 for i in range(n)):
        raise AssertionError((case, "incorrect Monge optimum"))
    if case == "diagonal" and value != 0:
        raise AssertionError((case, "incorrect diagonal optimum"))
    print(json.dumps(dict(ms=elapsed * 1000, peakKiB=peak, value=value, inputSha256=input_hash,
                          outputSha256=sha256(repr((value, assignment)).encode()).hexdigest())))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--repeat", type=int, default=5)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--worker", choices=CASES)
    parser.add_argument("--skip-transfer", action="store_true")
    args = parser.parse_args()
    if args.worker:
        return worker(args.worker, args.skip_transfer)
    if args.repeat < 1:
        parser.error("--repeat must be positive")
    sources = {"before": subprocess.check_output(["git", "show", f"{BASE}:{SOURCE}"], cwd=ROOT),
               "after": (ROOT / SOURCE).read_bytes()}
    cpu = next((line.split(":", 1)[1].strip() for line in Path("/proc/cpuinfo").read_text().splitlines()
                if line.startswith("model name")), platform.machine())
    report = dict(measuredAt=datetime.now(timezone.utc).isoformat(), runtime=sys.version,
                  platform=platform.platform(), cpu=cpu, seed=SEED, repeat=args.repeat,
                  command=[sys.executable, *sys.argv], baseline=BASE, source=SOURCE,
                  sourceSha256={k: sha256(v).hexdigest() for k, v in sources.items()},
                  scriptSha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                  timing="Serial fresh processes; timed solve includes JIT, excludes loading, input generation and validation. RSS includes interpreter and input.",
                  cases={})
    rng = Random(SEED)
    for case, (n, m, name) in CASES.items():
        variants = ["before", "after"]
        if n == m:
            variants.append("no_transfer")
        runs = {v: [] for v in variants}
        order = []
        for _ in range(args.repeat):
            for variant in rng.sample(variants, len(variants)):
                cmd = [sys.executable, __file__, "--worker", case]
                if variant == "no_transfer":
                    cmd.append("--skip-transfer")
                source = sources["before" if variant == "before" else "after"]
                run = json.loads(subprocess.check_output(cmd, input=source, timeout=60))
                runs[variant].append(run)
                order.append(variant)
        for field in ("inputSha256", "value"):
            if len({r[field] for rows in runs.values() for r in rows}) != 1:
                raise AssertionError((case, field))
        summary = {v: dict(medianMs=round(median(r["ms"] for r in rows), 4),
                           maxKiB=max(r["peakKiB"] for r in rows)) for v, rows in runs.items()}
        report["cases"][case] = dict(rows=n, columns=m, function=name, order=order,
                                     runs=runs, summary=summary)
        print(case, summary, flush=True)
    if args.output:
        args.output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
