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
BASE = "4198dd3420d660bb6d29a26159f1e498b542f4c1"
SEED = 122419
N = 1 << 18
QUERIES = 2 * N
CASES = ("merge", "mixed", "same", "flat", "roots", "balanced", "groups", "isolated")


def inputs(case, cls):
    tree = cls(N)
    rng = random.Random(SEED)
    if case in ("same", "balanced", "groups"):
        tree.parent = [-N if i == 0 else i & (i - 1) for i in range(N)]
        tree.component_count = 1
    elif case == "flat":
        tree.parent = [-64 if i % 64 == 0 else i - i % 64 for i in range(N)]
        tree.component_count = N // 64
    if case in ("groups", "isolated"):
        return tree, [], []
    first = [rng.getrandbits(N.bit_length() - 1) for _ in range(QUERIES)]
    second = [] if case in ("balanced", "roots") else [rng.getrandbits(N.bit_length() - 1) for _ in range(QUERIES)]
    return tree, first, second


def evaluate(tree, case, first, second):
    if case == "merge":
        return [tree.merge(a, b) for a, b in zip(first, second)]
    if case == "mixed":
        return [tree.merge(a, b) if i % 2 == 0 else tree.same(a, b)
                for i, (a, b) in enumerate(zip(first, second))]
    if case in ("same", "flat"):
        return [tree.same(a, b) for a, b in zip(first, second)]
    if case in ("roots", "balanced"):
        return [tree.find(a) for a in first]
    return tree.groups()


def digest(s):
    return hashlib.sha256(s.encode()).hexdigest()


def sources(revision):
    path = "library_codex/union_find/UnionFind.py"
    if revision == "working":
        return (ROOT / path).read_text(encoding="utf-8")
    return subprocess.check_output(["git", "show", revision + ":" + path], cwd=ROOT, text=True, encoding="utf-8")


def worker(case):
    import resource

    module = types.ModuleType("bench_union_find")
    exec(compile(sys.stdin.read(), "UnionFind.py", "exec"), module.__dict__)
    tree, first, second = inputs(case, module.UnionFind)
    stamp = digest(repr((tree.parent, first, second)))
    gc.collect()
    started = time.perf_counter()
    result = evaluate(tree, case, first, second)
    elapsed = time.perf_counter() - started
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    output = digest(repr((result, tree.component_count, tree.groups())))
    print(json.dumps(dict(seconds=elapsed, peakKiB=peak, inputSha256=stamp, outputSha256=output)))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--worker", choices=CASES)
    parser.add_argument("--repeat", type=int, default=5)
    parser.add_argument("--revision", default="working")
    parser.add_argument("--output", type=Path)
    parser.add_argument("--cases", nargs="+", choices=CASES, default=list(CASES))
    args = parser.parse_args()
    if args.worker:
        return worker(args.worker)
    if args.repeat < 1:
        parser.error("repeat must be positive")
    versions = {"before": sources(BASE), "after": sources(args.revision)}
    base = versions["before"]
    start = base.index("        parent = self.parent")
    end = base.index("\n\n    leader = find")
    halving = """        if not 0 <= node < self.n:
            raise IndexError("UnionFind index out of range")
        parent = self.parent
        while True:
            p = parent[node]
            if p < 0:
                return node
            grand = parent[p]
            if grand < 0:
                return p
            parent[node] = grand
            node = grand"""
    versions["halving"] = base[:start] + halving + base[end:]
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
                data = subprocess.check_output([sys.executable, __file__, "--worker", case],
                                               cwd=ROOT, text=True, input=versions[v], timeout=90)
                runs[v].append(json.loads(data))
                order.append(v)
        for key in ("inputSha256", "outputSha256"):
            assert len({row[key] for rows in runs.values() for row in rows}) == 1
        medians = {v: [round(statistics.median(r["seconds"] for r in rows)*1000, 3),
                       statistics.median(r["peakKiB"] for r in rows)] for v, rows in runs.items()}
        report["cases"][case] = dict(n=N, queries=1 if case in ("groups", "isolated") else QUERIES, order=order, runs=runs, medianMsKiB=medians)
        print(case, medians, flush=True)
    if args.output:
        args.output.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
