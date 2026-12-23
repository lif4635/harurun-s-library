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
BASE = "2f2758b236c24d6fc9f42277ff681712f9bc2585"
SEED = 122401
CASES = {
    "random": (500000, None),
    "wide": (500000, None),
    "periodic": (500000, None),
    "unary": (500000, None),
    "integers": (500000, None),
    "text_random": (4096, 1000000),
    "text_periodic": (4096, 1000000),
    "text_unary": (4096, 1000000),
    "text_near": (4096, 1000000),
    "short_text": (500000, 16),
}


def inputs(case):
    n, m = CASES[case]
    rng = random.Random(SEED)
    if case == "integers":
        return [rng.randrange(-8, 8) for _ in range(n)], None
    if case == "wide":
        return rng.randbytes(n), None
    if case.endswith("unary"):
        return b"a" * n, None if m is None else b"a" * m
    if case.endswith("periodic"):
        return b"ab" * (n // 2), None if m is None else b"ab" * (m // 2)
    if case == "text_near":
        return b"a" * (n - 1) + b"b", b"a" * m
    alphabet = bytes(i % 4 for i in range(256))
    s = rng.randbytes(n).translate(alphabet)
    return s, None if m is None else rng.randbytes(m).translate(alphabet)


def via_prefix(module, s, text):
    n = len(s)
    pi = module.prefix_function(s if text is None else s + b"\xff" + text)
    counts = [0] * (n + 1)
    if text is None:
        for length in pi:
            counts[length] += 1
    else:
        for i in range(n + 1, len(pi)):
            counts[pi[i]] += 1
    for k in range(n, 0, -1):
        counts[pi[k - 1]] += counts[k]
    if text is None:
        for k in range(n + 1):
            counts[k] += 1
    else:
        counts[0] += 1
    return counts


def via_z(module, s, text):
    n = len(s)
    counts = [0] * (n + 1)
    z = module.z_algorithm(s if text is None else s + b"\xff" + text)
    for i in range(0 if text is None else n + 1, len(z)):
        counts[z[i]] += 1
    for k in range(n, 0, -1):
        counts[k - 1] += counts[k]
    counts[0] += 1
    return counts


def digest(s):
    return hashlib.sha256(s.encode()).hexdigest()


def sources(revision, module):
    path = "library_codex/string/" + module + ".py"
    code = ((ROOT / path).read_text(encoding="utf-8") if revision == "working" else
            subprocess.check_output(["git", "show", revision + ":" + path], cwd=ROOT, text=True, encoding="utf-8"))
    return {module: code}


def worker(case, variant):
    import resource

    name, code = next(iter(json.load(sys.stdin).items()))
    module = types.ModuleType(name)
    exec(compile(code, name + ".py", "exec"), module.__dict__)
    s, text = inputs(case)
    gc.collect()
    start = time.perf_counter()
    if variant == "prefix":
        result = via_prefix(module, s, text)
    elif variant == "z":
        result = via_z(module, s, text)
    else:
        result = module.prefix_counts(s, text)
    elapsed = time.perf_counter() - start
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    print(json.dumps(dict(seconds=elapsed, peakKiB=peak, count=len(result),
                          inputSha256=digest(repr((s, text))), outputSha256=digest(repr(result)))))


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
    versions = {"z": sources(BASE, "ZAlgorithm"), "prefix": sources(BASE, "PrefixFunction"),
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
        report["cases"][case] = dict(n=CASES[case][0], textLength=CASES[case][1], order=order, runs=runs, medianMsKiB=medians)
        print(case, medians, flush=True)
    if args.output:
        args.output.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
