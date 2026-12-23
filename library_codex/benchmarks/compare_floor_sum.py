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
BASE = "5c825376f113574a870f9e2415bb5a7ca1cc5212"
SEED = 122303
CASES = {
    "floor": 60000, "floor_signed": 60000, "prefix": 60000, "signed": 60000,
    "short": 60000, "constant": 60000, "endpoints": 60000, "periodic": 60000,
    "small_mod": 60000, "short_period": 60000, "large": 8000,
}


def inputs(case):
    rand = random.Random(SEED).randrange
    for i in range(CASES[case]):
        m = rand(2, 10**9 + 1)
        n = rand(1, 10**9 + 1)
        a, b = rand(m), rand(m)
        if case in ("floor_signed", "signed", "short", "large"):
            a, b = rand(-2*m, 2*m), rand(-2*m, 2*m)
        if case == "large":
            n += 10**40
        if case == "periodic":
            m = 120
            a = 12 * rand(1, 10)
        if case == "small_mod":
            m = rand(2, 257)
            a = rand(m)
        if case == "short_period":
            factor = rand(1000, 1000000)
            m = 10 * factor
            a = factor * rand(1, 10)
        if case == "constant":
            a = 0
        if case == "short":
            n = rand(1, 9)
        if case.startswith("floor"):
            yield n, m, a, b
        elif case in ("prefix", "constant", "endpoints"):
            yield a, b, m, n, rand(m+1) if case != "endpoints" else (i % 2) * m
        else:
            x = rand(-n, n)
            y = rand(m)
            yield a, b, m, x+n, rand(y+1, m+1), x, y


def evaluate(module, case, variant, data):
    floor = module.floor_sum
    if case.startswith("floor"):
        return [floor(n, m, a, b) for n, m, a, b in data]
    count = module.mod_affine_range_count
    if case in ("prefix", "constant", "endpoints"):
        return [count(a, b, m, n, w) for a, b, m, n, w in data]
    if variant == "before":
        return [count(a, a*x+b-y, m, r-x, h-y) for a, b, m, r, h, x, y in data]
    return [count(a, b, m, r, h, x_start=x, y_start=y) for a, b, m, r, h, x, y in data]


def digest(s):
    return hashlib.sha256(s.encode()).hexdigest()


def sources(revision):
    path = "library_codex/number_theory/FloorSum.py"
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
    data = list(inputs(case))
    stamp = digest(repr(data))
    gc.collect()
    start_time = time.perf_counter()
    result = evaluate(modules[variant], case, variant, data)
    elapsed = time.perf_counter() - start_time
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    print(json.dumps(dict(seconds=elapsed, peakKiB=peak, inputSha256=stamp, outputSha256=digest(repr(result)))))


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
        report["cases"][case] = dict(queries=CASES[case], order=order, runs=runs, medianMsKiB=medians)
        print(case, medians, flush=True)
    if args.output:
        args.output.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
