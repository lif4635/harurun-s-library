import argparse
import hashlib
import json
import platform
import resource
import statistics
import subprocess
import sys
import time
import types
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
MODULES = {
    "bit": "fenwick_tree/BIT.py",
    "comb": "combinatorics/Combination.py",
    "lca": "tree/LCA.py",
    "segtree": "segment_tree/SegTree.py",
}


def source(case, revision):
    path = "library_codex/" + MODULES[case]
    if revision == "working":
        return (ROOT / path).read_text(encoding="utf-8")
    return subprocess.check_output(["git", "show", revision + ":" + path], cwd=ROOT, text=True)


def measure(case, revision, n, q):
    code = source(case, revision)
    module = types.ModuleType("measured")
    exec(compile(code, "measured.py", "exec"), module.__dict__)
    started = time.perf_counter()
    checksum = 0
    if case == "bit":
        tree = module.BIT([1] * n)
        add, query = tree.add, tree.sum
        if revision == "working":
            search = tree.bisect_left
            offset = 0
        else:
            search = tree.lower_bound
            offset = 1
        for i in range(q):
            p = i * 10007 % n
            add(p, 1)
            checksum += query(p // 2, p + 1)
            checksum += search(i % n + 1) + offset
    elif case == "comb":
        c = module.Comb(n)
        choose = c.C
        for i in range(q):
            a = i * 10007 % n
            checksum += choose(a, a // 3)
    elif case == "lca":
        graph = [[] for _ in range(n)]
        for v in range(1, n):
            p = (v - 1) // 2
            graph[p].append(v)
            graph[v].append(p)
        tree = module.LCA(graph)
        distance = tree.dis if revision == "working" else tree.dist
        for i in range(q):
            u, v = i * 10007 % n, i * 9973 % n
            checksum += tree(u, v) + distance(u, v)
    else:
        tree = module.SegTree(lambda a, b: a + b, 0, [1] * n)
        add, prod, search, reverse_search = tree.add, tree.prod, tree.max_right, tree.min_left
        for i in range(q):
            p = i * 10007 % n
            add(p, 1)
            checksum += prod(p // 2, p + 1)
            limit = i % n + 1
            checksum += search(0, lambda value: value <= limit)
            checksum += reverse_search(n, lambda value: value <= limit)
    return {
        "seconds": time.perf_counter() - started,
        "rssKiB": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
        "checksum": checksum,
        "sourceSha256": hashlib.sha256(code.encode()).hexdigest(),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--baseline", default="994cb743df3ba72b06d77956ceaa5b4cebf9f74a")
    parser.add_argument("--size", type=int, default=65536)
    parser.add_argument("--queries", type=int, default=200000)
    parser.add_argument("--repeat", type=int, default=3)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--case", choices=MODULES)
    parser.add_argument("--cases", nargs="+", choices=MODULES)
    parser.add_argument("--revision")
    args = parser.parse_args()
    if args.case:
        print(json.dumps(measure(args.case, args.revision, args.size, args.queries)))
        return
    report = {
        "python": sys.version,
        "platform": platform.platform(),
        "baseline": args.baseline,
        "size": args.size,
        "queries": args.queries,
        "cases": {},
    }
    for case in args.cases or MODULES:
        runs = {"before": [], "after": []}
        for iteration in range(args.repeat):
            order = [("before", args.baseline), ("after", "working")]
            if iteration % 2:
                order.reverse()
            for label, revision in order:
                command = [sys.executable, __file__, "--case", case, "--revision", revision,
                           "--size", str(args.size), "--queries", str(args.queries)]
                runs[label].append(json.loads(subprocess.check_output(command, text=True)))
        assert len({run["checksum"] for values in runs.values() for run in values}) == 1
        medians = {label: statistics.median(run["seconds"] for run in values)
                   for label, values in runs.items()}
        report["cases"][case] = {"runs": runs, "medianSeconds": medians}
        print(case, medians, flush=True)
    if args.output:
        args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
