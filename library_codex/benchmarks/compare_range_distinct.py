import argparse
import gc
from hashlib import sha256
import json
from pathlib import Path
import platform
from random import Random
from statistics import median
import subprocess
import sys
import time
from types import ModuleType


ROOT = Path(__file__).resolve().parents[2]
BASE = "d01e2ef2da68e004be9c1f5eda8a19b3e8f5326b"
ONLINE = "library_codex/range_query/StaticRangeDistinct.py"
BATCH = "library_codex/range_query/OfflineRangeDistinct.py"
SEED = 122818
N = 100000
CASES = ("random", "binary", "unique", "prefix", "few_left", "short", "sparse", "tiny")


def digest(text):
    return sha256(text.encode()).hexdigest()


def data(case):
    rng = Random(SEED)
    n = 2 if case == "tiny" else N
    values = [rng.randrange(2 if case == "binary" else n) for _ in range(n)]
    if case == "unique":
        values = list(range(n))
        rng.shuffle(values)
    if case == "prefix":
        return values, [(0, r) for r in range(n, 0, -1)]
    if case == "few_left":
        return values, [(rng.randrange(8), rng.randrange(8, n + 1)) for _ in range(N)]
    if case in ("short", "sparse"):
        width, q = (8, N) if case == "short" else (32, 64)
        return values, [(l, l + width) for l in (rng.randrange(n - width + 1) for _ in range(q))]
    queries = []
    for _ in range(N):
        a, b = rng.randrange(n + 1), rng.randrange(n + 1)
        queries.append((min(a, b), max(a, b)))
    return values, queries


def worker(case):
    import resource

    module = ModuleType("distinct_bench")
    exec(compile(sys.stdin.read(), "distinct_bench", "exec"), module.__dict__)
    values, queries = data(case)
    gc.collect()
    cpu = time.process_time()
    start = time.perf_counter()
    if hasattr(module, "StaticRangeDistinct"):
        table = module.StaticRangeDistinct(values)
        split = time.perf_counter()
        answers = [table.count(l, r) for l, r in queries]
    else:
        split = None
        answers = module.range_distinct(values, queries)
    stop = time.perf_counter()
    cpu = time.process_time() - cpu
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    assert len(answers) == len(queries)
    for i in range(0, len(queries), max(1, len(queries) // 16)):
        l, r = queries[i]
        assert answers[i] == len(set(values[l:r]))
    print(json.dumps(dict(seconds=stop-start, cpu=cpu, peakKiB=peak, n=len(values), q=len(queries),
                          build=None if split is None else split-start,
                          inputSha256=digest(repr((values, queries))), outputSha256=digest(repr(answers)))))


def sources(revision):
    def read(ref, path):
        if ref == "working":
            return (ROOT / path).read_text(encoding="utf-8")
        return subprocess.check_output(["git", "show", ref + ":" + path], cwd=ROOT, text=True, encoding="utf-8")

    current = read(revision, BATCH)
    plain = current[:current.index("    if total <=")] + current[current.index("    head ="):]
    plain = plain.replace("    rank = [0] * span\n", "").replace("            rank[lefts[i] - start] = 1\n", "")
    plain = plain.replace("sum(rank)", "span").replace("        group += rank[pos]\n        rank[pos] = group", "        group = pos + 1")
    plain = plain.replace("k = rank[left]", "k = left + 1")
    return {"online": read(BASE, ONLINE), "plain": plain, "batch": current}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--worker", choices=CASES)
    parser.add_argument("--case", choices=CASES, action="append")
    parser.add_argument("--repeat", type=int, default=5)
    parser.add_argument("--revision", default="working")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if args.worker:
        return worker(args.worker)
    if args.repeat < 1:
        parser.error("--repeat must be positive")
    versions = sources(args.revision)
    report = {
        "baseline": BASE, "revision": args.revision, "command": [sys.executable, *sys.argv],
        "seed": SEED, "python": sys.version, "platform": platform.platform(),
        "cpu": next(line.split(":", 1)[1].strip() for line in Path("/proc/cpuinfo").read_text().splitlines()
                    if line.startswith("model name")),
        "scriptSha256": digest(Path(__file__).read_text(encoding="utf-8")),
        "sources": versions, "sha256": {k: digest(v) for k, v in versions.items()}, "cases": {},
    }
    rng = Random(SEED)
    for case in args.case or CASES:
        order = []
        variants = list(versions)
        runs = {v: [] for v in variants}
        for _ in range(args.repeat):
            for variant in rng.sample(variants, len(variants)):
                raw = subprocess.check_output([sys.executable, __file__, "--worker", case],
                                              cwd=ROOT, text=True, input=versions[variant], timeout=90)
                runs[variant].append(json.loads(raw))
                order.append(variant)
        for field in ("inputSha256", "outputSha256"):
            if len({r[field] for rows in runs.values() for r in rows}) != 1:
                raise AssertionError((case, field))
        medians = {v: [round(1000 * median(r["seconds"] for r in rows), 3),
                       median(r["peakKiB"] for r in rows)] for v, rows in runs.items()}
        report["cases"][case] = dict(order=order, runs=runs, medianMsKiB=medians)
        print(case, medians, flush=True)
    if args.output:
        args.output.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
