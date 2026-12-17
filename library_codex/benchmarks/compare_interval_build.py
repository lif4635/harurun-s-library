import argparse
import gc
import json
import platform
import random
import statistics
import subprocess
import sys
import time
import types
from pathlib import Path

from compare_range_set import ROOT, digest, sources


BASE = "a409033b0b69078f33b9916be4e12ac2c28302ab"
SEED = 121719
CASES = {
    "tree_sorted": 120000, "tree_reverse": 120000, "tree_random": 45000,
    "tree_duplicates": 120000, "tree_break": 80000,
    "sorted": 60000, "shuffled": 50000, "touching": 100000, "nested": 100000,
    "mixed": 20000, "tiny": 8,
}


def sort_only(cls, intervals):
    result = cls()
    pairs = [(l, r) for l, r in intervals if l < r]
    if not pairs:
        result.starts = type(result.starts)()
        return result
    pairs.sort(key=lambda p: p[0])
    left, right = pairs[0]
    total = 0
    for l, r in pairs:
        if l > right:
            result.ends[left] = right
            total += right - left
            left, right = l, r
        elif r > right:
            right = r
    result.ends[left] = right
    result.covered_length = total + right - left
    result.starts = type(result.starts)(result.ends)
    return result


def make_input(case, n):
    rng = random.Random(SEED)
    if case.startswith("tree_"):
        values = list(range(n))
        if case == "tree_reverse":
            values.reverse()
        elif case == "tree_random":
            rng.shuffle(values)
        elif case == "tree_duplicates":
            values = [i // 12 for i in values]
        elif case == "tree_break":
            values.append(-1)
        return values, []
    if case == "touching":
        return [(i, i + 1) for i in range(n)], []
    if case == "nested":
        return [(-i, i + 1) for i in (rng.randrange(n) for _ in range(n))], []
    pairs = [(3 * i, 3 * i + 2) for i in range(n)]
    if case != "sorted":
        rng.shuffle(pairs)
    if case == "mixed":
        return pairs, [rng.randrange(3 * n) for _ in range(n)]
    return pairs, []


def worker(case, variant):
    import resource

    code = json.load(sys.stdin)
    for name in ("TreapSet", "RangeSet"):
        module = types.ModuleType("library_codex.ordered_set." + name)
        sys.modules[module.__name__] = module
        exec(compile(code[name], name + ".py", "exec"), module.__dict__)
    data, queries = make_input(case, CASES[case])
    fingerprint = digest(repr((data, queries)))
    tree = case.startswith("tree_")
    loops = 5000 if case == "tiny" else 1
    gc.collect()
    start = time.perf_counter()
    for _ in range(loops):
        if tree:
            result = module.TreapSet(iter(data))
        elif variant == "before":
            result = module.RangeSet()
            for left, right in data:
                result.add(left, right)
        elif variant == "sort":
            result = sort_only(module.RangeSet, data)
        else:
            result = module.RangeSet(data)
    answers = []
    for x in queries:
        answers.append((result.discard(x, x + 1), result.add(x + 2, x + 3), result.mex(x), result.prev(x)))
    seconds = time.perf_counter() - start
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    if tree:
        output = result.tolist()
        assert output == sorted(set(data))
    else:
        items = result.intervals()
        assert all(l < r for l, r in items)
        assert all(a[1] < b[0] for a, b in zip(items, items[1:]))
        assert sum(r - l for l, r in items) == result.covered_length
        output = (items, result.covered_length, answers)
    print(json.dumps({"seconds": seconds, "peakKiB": peak, "inputSha256": fingerprint,
                      "outputSha256": digest(repr(output)), "loops": loops}))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--revision", default="working")
    parser.add_argument("--repeat", type=int, default=5)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--worker", nargs=2)
    args = parser.parse_args()
    if args.worker:
        worker(*args.worker)
        return
    if args.repeat < 1 or not __debug__:
        parser.error("positive repeat count and enabled assertions required")
    versions = {"before": sources(BASE), "after": sources(args.revision)}
    report = {
        "baseline": BASE, "revision": args.revision, "command": [sys.executable, *sys.argv],
        "python": sys.version, "platform": platform.platform(), "seed": SEED,
        "cpu": next(x.split(":", 1)[1].strip() for x in Path("/proc/cpuinfo").read_text().splitlines() if x.startswith("model name")),
        "scriptSha256": digest(Path(__file__).read_text(encoding="utf-8")), "sources": versions,
        "sha256": {k: {name: digest(src) for name, src in v.items()} for k, v in versions.items()},
        "cases": {},
    }
    rng = random.Random(SEED)
    for case, n in CASES.items():
        variants = ["before", "after"] if case.startswith("tree_") else ["before", "sort", "after"]
        runs = {v: [] for v in variants}
        order = []
        for _ in range(args.repeat):
            rng.shuffle(variants)
            for v in variants:
                source = versions["after" if v == "sort" else v]
                data = subprocess.check_output([sys.executable, __file__, "--worker", case, v],
                                               cwd=ROOT, text=True, input=json.dumps(source), timeout=90)
                runs[v].append(json.loads(data))
                order.append(v)
        for key in ("inputSha256", "outputSha256"):
            assert len({row[key] for rows in runs.values() for row in rows}) == 1
        medians = {v: {key: statistics.median(r[key] for r in rows)
                       for key in ("seconds", "peakKiB")} for v, rows in runs.items()}
        report["cases"][case] = {"n": n, "order": order, "runs": runs, "medians": medians}
        print(case, medians, flush=True)
    if args.output:
        args.output.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
