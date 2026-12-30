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
BASE = "b9aa0dba35fe46cdd0a5bc563791ed2bd5cdb785"
SOURCE = "library_codex/combinatorics/BinomialQueries.py"
SEED = 123012
MOD = 998244353
CASES = {
    "tiny": (16, 8),
    "few": (200000, 64),
    "random": (200000, 20000),
    "edges": (200000, 2000),
    "center": (200000, 2000),
    "one_row": (200000, 20000),
    "clustered": (200000, 20000),
    "auto_extend": (15000, 1),
    "short_moves": (200000, 20000),
    "narrow_ranges": (200000, 2000),
}


def data(case):
    rng = Random(SEED)
    limit, count = CASES[case]
    if case == "auto_extend":
        return [(limit, 5000)]
    if case == "clustered":
        pool = [(limit - rng.randrange(64), limit // 3 + rng.randrange(64)) for _ in range(32)]
        return rng.choices(pool, k=count)
    if case == "short_moves":
        n = m = 0
        queries = []
        for _ in range(count):
            n = max(0, n + rng.randint(-2, 3))
            m = min(n, max(0, m + rng.randint(-2, 3)))
            queries.append((n, m))
        return queries
    if case == "one_row":
        return [(limit, rng.randint(0, limit)) for _ in range(count)]
    rows = [rng.randint(0, limit) for _ in range(count)]
    if case == "edges":
        return [(n, d if i % 2 == 0 else n - d)
                for i, n in enumerate(rows) for d in [rng.randint(0, min(n, 5))]]
    if case == "center":
        return [(n, min(n, max(0, n // 2 + rng.randint(-5, 5)))) for n in rows]
    if case == "narrow_ranges":
        return [(n, l, min(n + 1, l + rng.randint(1, 8)))
                for n in rows for l in [rng.randint(0, n)]]
    return [(n, rng.randint(0, n)) for n in rows]


def ranges_via_prefix(prefix, queries):
    pairs = [(n, r - 1) for n, l, r in queries]
    pairs.extend((n, l - 1) for n, l, r in queries if l)
    values = prefix(pairs)
    i = len(queries)
    result = values[:i]
    for j, (_, l, _) in enumerate(queries):
        if l:
            result[j] = (result[j] - values[i]) % MOD
            i += 1
    return result


def digest(values):
    return sha256(repr(values).encode()).hexdigest()


def worker(case):
    import resource

    sys.path.insert(0, str(ROOT))
    from library_codex.combinatorics.Combination import Comb

    module = ModuleType("BinomialQueries")
    exec(compile(sys.stdin.buffer.read(), SOURCE, "exec"), module.__dict__)
    queries = data(case)
    input_hash = digest(queries)
    solve = module.comb_prefix_sums
    if case in ("short_moves", "auto_extend"):
        cursor = module.BinomialPrefix(Comb(CASES[case][0] if case == "short_moves" else 0))
        solve = lambda qs: [cursor.move(n, m) for n, m in qs]
    elif case == "narrow_ranges":
        solve = getattr(module, "comb_range_sums", lambda qs: ranges_via_prefix(module.comb_prefix_sums, qs))
    gc.collect()
    start = perf_counter()
    values = solve(queries)
    elapsed = perf_counter() - start
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    if digest(queries) != input_hash:
        raise AssertionError((case, "input modified"))
    if len(values) != len(queries) or not all(0 <= v < MOD for v in values):
        raise AssertionError((case, "invalid answers"))
    print(json.dumps(dict(ms=elapsed * 1000, peakKiB=peak, inputSha256=input_hash,
                          outputSha256=digest(values))))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--repeat", type=int, default=5)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--cases", nargs="+", choices=CASES, default=list(CASES))
    parser.add_argument("--worker", choices=CASES)
    args = parser.parse_args()
    if args.worker:
        return worker(args.worker)
    if args.repeat < 1:
        parser.error("--repeat must be positive")
    sources = {"before": subprocess.check_output(["git", "show", f"{BASE}:{SOURCE}"], cwd=ROOT),
               "after": (ROOT / SOURCE).read_bytes()}
    cpu = next((line.split(":", 1)[1].strip() for line in Path("/proc/cpuinfo").read_text().splitlines()
                if line.startswith("model name")), platform.machine())
    report = dict(measuredAt=datetime.now(timezone.utc).isoformat(), runtime=sys.version,
                  platform=platform.platform(), cpu=cpu, seed=SEED, mod=MOD, repeat=args.repeat,
                  command=[sys.executable, *sys.argv], baseline=BASE, source=SOURCE,
                  sourceSha256={k: sha256(v).hexdigest() for k, v in sources.items()},
                  combinationSha256=sha256((ROOT / SOURCE).with_name("Combination.py").read_bytes()).hexdigest(),
                  scriptSha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                  timing="Serial fresh processes; solve includes JIT and batch preparation, excludes imports, input generation, cursor construction and validation. Peak RSS includes interpreter and input.",
                  cases={})
    rng = Random(SEED)
    for case in args.cases:
        limit, count = CASES[case]
        runs = {v: [] for v in sources}
        order = []
        for _ in range(args.repeat):
            for variant in rng.sample(list(sources), len(sources)):
                cmd = [sys.executable, __file__, "--worker", case]
                run = json.loads(subprocess.check_output(cmd, input=sources[variant], timeout=60))
                runs[variant].append(run)
                order.append(variant)
        for field in ("inputSha256", "outputSha256"):
            if len({r[field] for rows in runs.values() for r in rows}) != 1:
                raise AssertionError((case, field))
        summary = {v: dict(medianMs=round(median(r["ms"] for r in rows), 4),
                           maxKiB=max(r["peakKiB"] for r in rows)) for v, rows in runs.items()}
        report["cases"][case] = dict(nLimit=limit, queries=count, order=order, runs=runs, summary=summary)
        print(case, summary, flush=True)
    if args.output:
        args.output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
