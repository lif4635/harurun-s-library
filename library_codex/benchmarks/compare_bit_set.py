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
BASE = "b785ccd5af44c6dc67d0f4106a3924db4ef1f4ec"
SEED = 122103
CASES = {
    "small": (64, 100000),
    "few": (262144, 8),
    "short": (262144, 10000),
    "prefix": (262144, 10000),
    "wide": (262144, 10000),
    "mixed": (32768, 20000),
    "full": (65536, 10000),
    "updates": (8192, 2000),
}


def digest(s):
    return hashlib.sha256(s.encode()).hexdigest()


def sources(revision):
    path = "library_codex/ordered_set/BitSet.py"
    code = ((ROOT / path).read_text(encoding="utf-8") if revision == "working" else
            subprocess.check_output(["git", "show", revision + ":" + path], cwd=ROOT, text=True, encoding="utf-8"))
    return {"BitSet": code}


def inputs(case):
    n, q = CASES[case]
    rng = random.Random(SEED)
    bits = rng.getrandbits(n)
    queries = []
    for _ in range(q):
        l, r = sorted((rng.randrange(n + 1), rng.randrange(n + 1)))
        if case == "short":
            l = rng.randrange(n - 15)
            r = l + 16
        elif case == "prefix":
            l = 0
        elif case == "updates":
            l = rng.randrange(n - 255)
            r = l + 256
        elif case == "full":
            l, r = 0, n
        queries.append((l, r))
    return n, bits, queries


def run(s, case, variant, queries):
    if variant == "rank":
        s.build_rank()
    if case == "full":
        return [s.count() for _ in queries]
    out = []
    if case == "updates":
        for i, (l, r) in enumerate(queries):
            if variant == "point":
                for j in range(l, r):
                    if i % 3 == 0:
                        s.flip(j)
                    else:
                        s.set(j, i % 3 == 1)
            elif variant == "mask":
                mask = ((1 << (r - l)) - 1) << l
                if i % 3 == 0:
                    s.bits ^= mask
                elif i % 3 == 1:
                    s.bits |= mask
                else:
                    s.bits &= ~mask
            elif i % 3 == 0:
                s.flip_range(l, r)
            else:
                s.set_range(l, r, i % 3 == 1)
            out.append(s.count())
    elif variant == "mask":
        for l, r in queries:
            if case == "mixed":
                s.flip(l % len(s))
            out.append(((s.bits >> l) & ((1 << (r - l)) - 1)).bit_count())
    else:
        for l, r in queries:
            if case == "mixed":
                s.flip(l % len(s))
            out.append(s.count(l, r))
    return out


def worker(case, variant):
    import resource

    module = types.ModuleType("BitSet")
    code = json.load(sys.stdin)["BitSet"]
    exec(compile(code, "BitSet.py", "exec"), module.__dict__)
    n, bits, queries = inputs(case)
    s = module.BitSet(n, bits)
    gc.collect()
    start = time.perf_counter()
    result = run(s, case, variant, queries)
    elapsed = time.perf_counter() - start
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    print(json.dumps(dict(seconds=elapsed, peakKiB=peak, count=len(result),
                          inputSha256=digest(repr((n, hex(bits), queries))),
                          outputSha256=digest(repr((hex(int(s)), result))))))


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
        "sha256": {k: {name: digest(src) for name, src in v.items()} for k, v in versions.items()},
        "cases": {},
    }
    rng = random.Random(SEED)
    for case in args.cases:
        variants = ["mask", "direct", "rank"]
        if case == "updates":
            variants = ["point", "mask", "direct"]
        elif case in ("mixed", "full"):
            variants = ["mask" if case == "mixed" else "before", "direct"]
        runs = {v: [] for v in variants}
        order = []
        for _ in range(args.repeat):
            rng.shuffle(variants)
            for v in variants:
                source = versions["after" if v in ("direct", "rank") else "before"]
                data = subprocess.check_output([sys.executable, __file__, "--worker", case, v],
                                               cwd=ROOT, text=True, input=json.dumps(source), timeout=90)
                runs[v].append(json.loads(data))
                order.append(v)
        for key in ("inputSha256", "outputSha256", "count"):
            assert len({row[key] for rows in runs.values() for row in rows}) == 1
        medians = {v: [round(statistics.median(r["seconds"] for r in rows)*1000, 3),
                       statistics.median(r["peakKiB"] for r in rows)] for v, rows in runs.items()}
        report["cases"][case] = dict(n=CASES[case][0], q=CASES[case][1], order=order, runs=runs, medianMsKiB=medians)
        print(case, medians, flush=True)
    if args.output:
        args.output.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
