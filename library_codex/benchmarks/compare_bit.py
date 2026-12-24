import argparse
import gc
import hashlib
import json
from pathlib import Path
import platform
import random
import statistics
import subprocess
import sys
import time
import types


ROOT = Path(__file__).resolve().parents[2]
BASE = "418f398f1da2776d715e8a13c4e3939a475470b8"
SEED = 122402
N = 1 << 18
QUERIES = 250000
CASES = ("get", "last", "set", "add", "sum0", "sum", "short", "one", "empty", "mixed")


def inputs(case):
    rng = random.Random(SEED)
    values = [rng.randrange(-1000, 1001) for _ in range(N)]
    positions = [rng.randrange(N) for _ in range(QUERIES)]
    if case == "last":
        positions = [N - 1] * QUERIES
    if case in ("sum", "mixed"):
        other = [rng.randrange(N + 1) for _ in positions]
        return values, [min(i, j) for i, j in zip(positions, other)], [max(i, j) for i, j in zip(positions, other)]
    if case == "short":
        return values, positions, [min(N, i + rng.randrange(1, 17)) for i in positions]
    if case in ("one", "empty"):
        return values, positions, [i + (case == "one") for i in positions]
    if case in ("set", "add"):
        return values, positions, [rng.randrange(-1000, 1001) for _ in positions]
    return values, positions, []


def evaluate(bit, case, positions, other):
    if case == "add":
        for p, v in zip(positions, other):
            bit.add(p, v)
    elif case == "set":
        for p, v in zip(positions, other):
            bit.set(p, v)
    elif case in ("get", "last"):
        return [bit.get(p) for p in positions]
    elif case == "sum0":
        return [bit.sum0(r) for r in positions]
    elif case == "mixed":
        out = []
        for i, (l, r) in enumerate(zip(positions, other)):
            if i & 1:
                bit.add(l, i)
            else:
                out.append(bit.sum(l, r))
        return out
    else:
        return [bit.sum(l, r) for l, r in zip(positions, other)]


def digest(s):
    return hashlib.sha256(s.encode()).hexdigest()


def sources(revision):
    path = "library_codex/fenwick_tree/BIT.py"
    if revision == "working":
        return (ROOT / path).read_text(encoding="utf-8")
    return subprocess.check_output(["git", "show", revision + ":" + path], cwd=ROOT, text=True, encoding="utf-8")


def worker(case, variant):
    import resource

    modules = {}
    for key, code in json.load(sys.stdin).items():
        module = types.ModuleType(key)
        exec(compile(code, key + ".py", "exec"), module.__dict__)
        modules[key] = module
    values, positions, other = inputs(case)
    bit = modules[variant].BIT(values)
    gc.collect()
    start_time = time.perf_counter()
    result = evaluate(bit, case, positions, other)
    elapsed = time.perf_counter() - start_time
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    stamp = digest(repr((values, positions, other)))
    output = digest(repr((result, bit.data)))
    print(json.dumps(dict(seconds=elapsed, peakKiB=peak, inputSha256=stamp, outputSha256=output)))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--worker", nargs=2)
    parser.add_argument("--repeat", type=int, default=5)
    parser.add_argument("--revision", default="working")
    parser.add_argument("--output", type=Path)
    parser.add_argument("--cases", nargs="+", choices=CASES, default=list(CASES))
    args = parser.parse_args()
    if args.worker:
        return worker(*args.worker)
    if args.repeat < 1:
        parser.error("repeat must be positive")
    versions = {"before": sources(BASE), "after": sources(args.revision)}
    report = {
        "baseline": BASE, "revision": args.revision, "command": [sys.executable, *sys.argv],
        "seed": SEED, "python": sys.version, "platform": platform.platform(),
        "cpu": next(x.split(":", 1)[1].strip() for x in Path("/proc/cpuinfo").read_text().splitlines() if x.startswith("model name")),
        "scriptSha256": digest(Path(__file__).read_text(encoding="utf-8")),
        "sources": versions,
        "sha256": {k: digest(src) for k, src in versions.items()},
        "cases": {},
    }
    rng = random.Random(SEED)
    for case in args.cases:
        variants = list(versions)
        runs = {v: [] for v in variants}
        order = []
        for _ in range(args.repeat):
            rng.shuffle(variants)
            for v in variants:
                data = subprocess.check_output([sys.executable, __file__, "--worker", case, v],
                                               cwd=ROOT, text=True, input=json.dumps(versions), timeout=90)
                runs[v].append(json.loads(data))
                order.append(v)
        for key in ("inputSha256", "outputSha256"):
            assert len({row[key] for rows in runs.values() for row in rows}) == 1
        medians = {v: [round(statistics.median(r["seconds"] for r in rows)*1000, 3),
                       statistics.median(r["peakKiB"] for r in rows)] for v, rows in runs.items()}
        report["cases"][case] = dict(n=N, queries=QUERIES, order=order, runs=runs, medianMsKiB=medians)
        print(case, medians, flush=True)
    if args.output:
        args.output.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
