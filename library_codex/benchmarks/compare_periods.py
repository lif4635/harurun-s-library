import argparse
import ast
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
BASE = "67797bb8640fb7d60284c7d05757bde1875f5884"
SEED = 122201
CASES = {
    "random": (500000, "periods"),
    "partial": (500001, "periods"),
    "unary": (500000, "periods"),
    "integers": (500000, "periods"),
    "exact_unary": (500000, "exact"),
    "min_random": (500000, "min_period"),
    "min_partial": (500001, "min_period"),
    "border_random": (500000, "borders"),
    "border_partial": (500001, "borders"),
}


def digest(s):
    return hashlib.sha256(s.encode()).hexdigest()


def sources(revision, module):
    path = "library_codex/string/" + module + ".py"
    code = ((ROOT / path).read_text(encoding="utf-8") if revision == "working" else
            subprocess.check_output(["git", "show", revision + ":" + path], cwd=ROOT, text=True, encoding="utf-8"))
    if module == "StringSearch":
        func = next(f for f in ast.parse(code).body if isinstance(f, ast.FunctionDef) and f.name == "prefix_function")
        code = ast.get_source_segment(code, func)
    return {module: code}


def inputs(case, n):
    rng = random.Random(SEED)
    if case.endswith("unary"):
        return b"a" * n
    if case.endswith("partial"):
        return b"ab" * (n // 2) + b"a"
    if case == "integers":
        return [rng.randrange(-8, 8) for _ in range(n)]
    return rng.randbytes(n)


def via_prefix(module, s, op):
    n = len(s)
    pi = module.prefix_function(s)
    if op == "min_period":
        return n - pi[-1] if n else 0
    out = []
    i = n
    while i:
        i = pi[i - 1]
        if op == "borders":
            if i:
                out.append(i)
        elif op != "exact" or n % (n - i) == 0:
            out.append(n - i)
    if op == "borders":
        out.reverse()
    return out


def via_z(module, s, op):
    z = module.z_algorithm(s)
    n = len(z)
    if op == "min_period":
        for p in range(1, n):
            if z[p] == n - p:
                return p
        return n
    if op == "borders":
        return [n - p for p in range(n - 1, 0, -1) if z[p] == n - p]
    out = [p for p in range(1, n) if z[p] == n - p and (op != "exact" or n % p == 0)]
    if n:
        out.append(n)
    return out


def worker(case, variant):
    import resource

    name, code = next(iter(json.load(sys.stdin).items()))
    module = types.ModuleType(name)
    exec(compile(code, name + ".py", "exec"), module.__dict__)
    n, op = CASES[case]
    s = inputs(case, n)
    gc.collect()
    start = time.perf_counter()
    if variant == "prefix":
        result = via_prefix(module, s, op)
    elif variant == "prior_z":
        result = via_z(module, s, op)
    elif op == "exact":
        result = module.periods(s, exact=True)
    else:
        result = getattr(module, op)(s)
    elapsed = time.perf_counter() - start
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    print(json.dumps(dict(seconds=elapsed, peakKiB=peak, count=1 if op == "min_period" else len(result),
                          inputSha256=digest(repr(s)), outputSha256=digest(repr(result)))))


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
    versions = {"prior_z": sources(BASE, "ZAlgorithm"), "prefix": sources(BASE, "StringSearch"),
                "candidate": sources(args.revision, "PrefixFunction")}
    report = {
        "baseline": BASE, "revision": args.revision, "command": [sys.executable, *sys.argv],
        "seed": SEED, "python": sys.version, "platform": platform.platform(),
        "cpu": next(x.split(":", 1)[1].strip() for x in Path("/proc/cpuinfo").read_text().splitlines() if x.startswith("model name")),
        "scriptSha256": digest(Path(__file__).read_text(encoding="utf-8")),
        "sources": versions,
        "sha256": {k: {name: digest(src) for name, src in v.items()} for k, v in versions.items()},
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
                source = versions[v]
                data = subprocess.check_output([sys.executable, __file__, "--worker", case, v],
                                               cwd=ROOT, text=True, input=json.dumps(source), timeout=90)
                runs[v].append(json.loads(data))
                order.append(v)
        for key in ("inputSha256", "outputSha256", "count"):
            assert len({row[key] for rows in runs.values() for row in rows}) == 1
        medians = {v: [round(statistics.median(r["seconds"] for r in rows)*1000, 3),
                       statistics.median(r["peakKiB"] for r in rows)] for v, rows in runs.items()}
        report["cases"][case] = dict(n=CASES[case][0], op=CASES[case][1], order=order, runs=runs, medianMsKiB=medians)
        print(case, medians, flush=True)
    if args.output:
        args.output.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
