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
MODULE = "library_codex/range_query/RangeMex.py"
BASE = "0349d25f9d41584dcab27639ab2c8dfa98480bfd"
SEED = 122710
N = 200000
CASES = ("empty", "sparse", "cluster", "full", "overlap", "mixed", "early", "short",
         "random", "prefix", "window", "outside", "shuffled", "alphabet")


def digest(text):
    return sha256(text.encode()).hexdigest()


def data(case):
    rng = Random(SEED)
    if case == "prefix":
        return list(range(N)), [(0, i) for i in range(1, N + 1)]
    if case == "window":
        return [i % 1024 for i in range(N)], [(i, i + 1024) for i in range(N - 1023)]
    values = [rng.randrange(N) for _ in range(N)]
    if case == "empty":
        return values, []
    if case == "sparse":
        return values, [(i, i + 32) for i in (rng.randrange(N - 31) for _ in range(64))]
    if case == "cluster":
        return values, [(3000 + rng.randrange(500), 3500 + rng.randrange(501)) for _ in range(N)]
    if case in ("full", "overlap", "mixed", "early", "shuffled"):
        values = list(range(N))
        rng.shuffle(values)
        if case == "full":
            return values, [(0, N)] * 4
        if case != "shuffled":
            queries = [(i, N - i) for i in range(5 if case == "mixed" else 13)]
            if case in ("mixed", "early"):
                queries.append((0, 1))
            return values, queries
    if case == "short":
        return values, [(i, i + 8) for i in (rng.randrange(N - 7) for _ in range(N))]
    if case == "outside":
        values = [N + 1 if i % 2 else -1 for i in range(N)]
    if case == "alphabet":
        values = [rng.randrange(1024) for _ in range(N)]
    queries = []
    for _ in range(N):
        a, b = rng.randrange(N + 1), rng.randrange(N + 1)
        queries.append((min(a, b), max(a, b)))
    return values, queries


def worker(case):
    import resource

    module = ModuleType("mex_bench")
    exec(compile(sys.stdin.read(), MODULE, "exec"), module.__dict__)
    values, queries = data(case)
    gc.collect()
    start = time.perf_counter()
    answers = module.range_mex(values, queries)
    elapsed = time.perf_counter() - start
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    assert len(answers) == len(queries)
    if case == "prefix":
        assert answers == list(range(1, N + 1))
    elif case == "window":
        assert answers == [1024] * len(queries)
    elif case == "outside":
        assert not any(answers)
    else:
        for i in range(0, len(queries), max(1, len(queries) // 16)):
            left, right = queries[i]
            present = set(values[left:right])
            x = 0
            while x in present:
                x += 1
            assert x == answers[i]
    print(json.dumps(dict(seconds=elapsed, peakKiB=peak, queries=len(queries),
                          zero=answers.count(0), maximum=max(answers, default=None),
                          inputSha256=digest(repr((values, queries))), outputSha256=digest(repr(answers)))))


def sources(revision):
    def read(ref):
        if ref == "working":
            return (ROOT / MODULE).read_text(encoding="utf-8")
        return subprocess.check_output(["git", "show", ref + ":" + MODULE], cwd=ROOT,
                                       text=True, encoding="utf-8")

    current = read(revision)
    batch = current.replace("else budget // q", "else 0")
    single = batch[:batch.index("    if (first - start)")] + batch[batch.index("    for pos in range(sweep, end):"):]
    return {"before": read(BASE), "single": single, "batch": batch, "adaptive": current}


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
        report["cases"][case] = dict(size=N,
                                     order=order, runs=runs, medianMsKiB=medians)
        print(case, medians, flush=True)
    if args.output:
        args.output.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
