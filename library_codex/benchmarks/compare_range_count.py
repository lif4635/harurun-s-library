import argparse
from bisect import bisect_left
import gc
import json
from pathlib import Path
import platform
import random
import statistics
import subprocess
import sys
import time
import types

from compare_range_set import ROOT, digest, sources


BASE = "7e07b3181e2bde26d9562c8c85b9f29c25703fba"
SEED = 121927
CASES = {
    "build": (131072, 0),
    "mixed": (32768, 16384),
    "indexed": (32768, 16384),
    "split": (1, 65536),
    "merge": (65536, 1),
    "narrow": (32768, 32768),
    "single": (32768, 1),
    "wide": (16384, 1024),
    "kth": (16384, 1024),
    "live": (8192, 2048),
}


def scan_count(ranges, left, right):
    t = ranges.starts
    stack = []
    node = t.root
    total = 0
    while node >= 0 or stack:
        while node >= 0:
            if ranges.ends[t.key[node]] <= left:
                node = t.right[node]
            else:
                stack.append(node)
                node = t.left[node]
        if not stack:
            break
        node = stack.pop()
        start = t.key[node]
        if start >= right:
            break
        total += min(right, ranges.ends[start]) - max(left, start)
        node = t.right[node]
    return total


def scan_kth(ranges, index):
    for start in ranges.starts:
        length = ranges.ends[start] - start
        if index < length:
            return start + index
        index -= length
    raise IndexError


def worker(case, variant):
    import resource

    for name, source in json.load(sys.stdin).items():
        mod = types.ModuleType("library_codex.ordered_set." + name)
        sys.modules[mod.__name__] = mod
        exec(compile(source, name + ".py", "exec"), mod.__dict__)
    n, q = CASES[case]
    rng = random.Random(SEED)
    spans = [(5*i, 5*i + i%3 + 1) for i in range(n)]
    if case == "split":
        spans = [(0, 2*q)]
    limit = 2*q if case == "split" else 5*n
    queries = [rng.randrange(1, limit-1) for _ in range(q)]
    if case in ("wide", "live"):
        queries = [tuple(sorted((x, rng.randrange(5*n)))) for x in queries]
    elif case in ("narrow", "single"):
        queries = [(x, x+5) for x in queries]
    elif case == "kth":
        total = sum(r-l for l, r in spans)
        queries = [rng.randrange(total) for _ in range(q)]
    data_hash = digest(repr((spans, queries)))
    ranges = None if case == "build" else mod.RangeSet(spans)
    if case == "indexed" and variant == "after":
        assert ranges.count(0, 5*n) == ranges.covered_length
    answers = []
    gc.collect()
    begin = time.perf_counter()
    if case == "build":
        ranges = mod.RangeSet(spans)
    elif case == "merge":
        answers.append(ranges.add(0, 5*n))
    elif case in ("mixed", "indexed", "split"):
        for x in queries:
            answers.append(ranges.discard(x, x+1))
            answers.append(ranges.add(x, x+1) if case == "split" else ranges.add(x-1, x))
    elif variant == "static":
        starts, ends, prefix = [], [], [0]
        for left, right in ranges.intervals():
            starts.append(left)
            ends.append(right)
            prefix.append(prefix[-1] + right - left)

        def rank(x):
            i = bisect_left(starts, x)
            return prefix[i] - (max(0, ends[i-1]-x) if i else 0)

        if case == "kth":
            for k in queries:
                i = bisect_left(prefix, k+1)-1
                answers.append(starts[i] + k - prefix[i])
        else:
            for l, r in queries:
                answers.append(rank(r) - rank(l))
    elif case == "kth":
        select = scan_kth if variant == "scan" else mod.RangeSet.kth
        for k in queries:
            answers.append(select(ranges, k))
    else:
        count = scan_count if variant == "scan" else mod.RangeSet.count
        for l, r in queries:
            if case == "live":
                ranges.add(l-1, l+1)
                ranges.discard(r-1, r+1)
            answers.append(count(ranges, l, r))
    seconds = time.perf_counter() - begin
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    intervals = ranges.intervals()
    result = (answers, intervals, ranges.covered_length)
    if case == "indexed" and variant == "after":
        assert ranges.count(0, 5*n) == sum(r-l for l, r in intervals)
    print(json.dumps(dict(seconds=seconds, peakKiB=peak, inputSha256=data_hash, outputSha256=digest(repr(result)))))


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
        n, q = CASES[case]
        variants = ["before", "after"]
        if case in ("wide", "narrow", "single", "kth", "live"):
            variants = ["scan", "after"] if case == "live" else ["scan", "static", "after"]
        runs = {v: [] for v in variants}
        order = []
        for _ in range(args.repeat):
            rng.shuffle(variants)
            for v in variants:
                source = versions["after" if v == "after" else "before"]
                data = subprocess.check_output([sys.executable, __file__, "--worker", case, v],
                                               cwd=ROOT, text=True, input=json.dumps(source), timeout=90)
                runs[v].append(json.loads(data))
                order.append(v)
        for key in ("inputSha256", "outputSha256"):
            assert len({row[key] for rows in runs.values() for row in rows}) == 1
        medians = {v: [round(statistics.median(r["seconds"] for r in rows)*1000, 3),
                       statistics.median(r["peakKiB"] for r in rows)] for v, rows in runs.items()}
        report["cases"][case] = dict(n=n, q=q, order=order, runs=runs, medianMsKiB=medians)
        print(case, medians, flush=True)
    if args.output:
        args.output.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
