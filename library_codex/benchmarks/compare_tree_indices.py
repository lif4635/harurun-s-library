import argparse
from array import array
import gc
from heapq import heappop, heappush
import hashlib
import json
import os
from pathlib import Path
import platform
import random
import statistics
import subprocess
import sys
import time
import types


ROOT = Path(__file__).resolve().parents[2]
BASE = "56bbcd3768ec97aeada3aa764aa94198c65bb853"
SEED = 261217
CASES = {
    "lca": (65536, 64000, ("random", "chain"), ("old", "new")),
    "subtree": (100000, 100000, ("random", "chain"), ("hld", "index")),
    "graph": (16385, 16000, ("mixed", "ranges", "full", "mixed_large", "ranges_large"), ("old", "new")),
}
MODULES = {
    "lca": ["range_query/StaticRMQ", "tree/EulerTour", "tree/LCA"],
    "hld": ["tree/HeavyLightDecomposition"],
    "index": ["tree_query/SubtreeIndex"],
    "graph": ["graph/RangeEdgeGraph"],
}


def digest(text):
    return hashlib.sha256(text.encode()).hexdigest()


def source(path, revision):
    if revision == "working":
        return (ROOT / path).read_text(encoding="utf-8")
    return subprocess.check_output(["git", "show", revision + ":" + path], cwd=ROOT, text=True, encoding="utf-8")


def hash_ints(values):
    return hashlib.sha256(array("i", values).tobytes()).hexdigest()


def tree_run(cls, kind, family, variant, n, q):
    rng = random.Random(SEED)
    parents = [-1] + [rng.randrange(i) if family == "random" else i - 1 for i in range(1, n)]
    u, v, w, z = [[rng.randrange(n) for _ in range(q)] for _ in range(4)]
    inputs = digest("".join(map(hash_ints, (parents, u, v, w, z))))
    if kind == "lca":
        graph = [[] for _ in parents]
        for i in range(1, n):
            graph[parents[i]].append(i)
            graph[i].append(parents[i])
    gc.collect()
    start = time.perf_counter()
    if kind == "lca":
        tree = cls(graph)
    elif variant == "hld":
        graph = [[] for _ in parents]
        for i in range(1, n):
            graph[parents[i]].append(i)
        tree = cls(graph)
    else:
        tree = cls(parents)
    built = time.perf_counter()
    if kind == "lca":
        out = [tree(u[i], v[i]) for i in range(q)]
        out.extend([tree.dis(u[i], v[i]) for i in range(q)])
        common = time.perf_counter()
        if variant == "old":
            out.extend([int(tree(u[i], v[i]) == u[i]) for i in range(q)])
        else:
            out.extend([int(tree.is_ancestor(u[i], v[i])) for i in range(q)])
        ancestors = time.perf_counter()
        out.extend([int(tree.on_path(u[i], v[i], w[i])) for i in range(q)])
        paths = time.perf_counter()
        for i in range(q // 4):
            pair = tree.path_intersection(u[i], v[i], w[i], z[i])
            a, b = pair if pair else (-1, -1)
            out.append(min(a, b))
            out.append(max(a, b))
        end = time.perf_counter()
        times = {"lcaAndDistance": common - built, "ancestor": ancestors - common,
                 "onPath": paths - ancestors, "intersection": end - paths}
    else:
        out = []
        for i in range(q):
            l, r = tree.subtree(u[i], bool(i & 1))
            out.append(r - l)
            if variant == "hld":
                out.append(int(tree.tin[u[i]] <= tree.tin[v[i]] < tree.tout[u[i]]))
            else:
                out.append(int(tree.is_ancestor(u[i], v[i])))
        end = time.perf_counter()
        times = {"queries": end - built}
    return {"build": built - start, **times, "seconds": end - start}, inputs, out


def dijkstra(graph):
    dist = [10**9] * len(graph)
    dist[0] = 0
    heap = [(0, 0)]
    while heap:
        d, u = heappop(heap)
        if d != dist[u]:
            continue
        for v, w in graph[u]:
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                heappush(heap, (nd, v))
    return dist


def graph_run(cls, family, n, q):
    rng = random.Random(SEED)
    ops = []
    for i in range(q):
        a = rng.randrange(n)
        b = rng.randrange(a + 1, n + 1)
        c = rng.randrange(n)
        d = rng.randrange(c + 1, n + 1)
        if family == "full":
            if i & 1:
                a, b = 0, n
            else:
                c, d = 0, n
        ops.append((a, b, c, d, rng.randrange(1, 500)))
    inputs = hash_ints(x for op in ops for x in op)
    gc.collect()
    start = time.perf_counter()
    g = cls(n)
    g.add_point_to_range(0, 0, n, 1000)
    g.add_point_to_point(0, n // 2, 1)
    for i, (a, b, c, d, cost) in enumerate(ops):
        if family != "mixed" or i % 3 == 0:
            g.add_range_to_range(a, b, c, d, cost)
        elif i % 3 == 1:
            g.add_point_to_range(a, c, d, cost)
        else:
            g.add_range_to_point(a, b, c, cost)
    built = time.perf_counter()
    distances = dijkstra(g.graph)[:n]
    end = time.perf_counter()
    return {"build": built - start, "dijkstra": end - built, "seconds": end - start,
            "vertices": len(g.graph), "edges": sum(map(len, g.graph))}, inputs, distances


def dimensions(kind, family):
    if family.endswith("_large"):
        return 65536, 80000
    return CASES[kind][:2]


def worker(kind, family, variant):
    import resource

    for name, code in json.load(sys.stdin).items():
        module = types.ModuleType(name)
        sys.modules[name] = module
        exec(compile(code, name + ".py", "exec"), module.__dict__)
    cls = getattr(module, name.rsplit(".", 1)[1])
    n, q = dimensions(kind, family)
    if kind == "graph":
        times, inputs, out = graph_run(cls, family.removesuffix("_large"), n, q)
    else:
        times, inputs, out = tree_run(cls, kind, family, variant, n, q)
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    print(json.dumps({**times, "peakKiB": peak, "inputSha256": inputs, "outputSha256": hash_ints(out)}))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--revision", default="working")
    parser.add_argument("--repeat", type=int, default=5)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--worker", nargs=3)
    args = parser.parse_args()
    if args.worker:
        worker(*args.worker)
        return
    if args.repeat < 1:
        parser.error("repeat must be positive")
    sources = {}
    for kind, (_, _, _, variants) in CASES.items():
        for variant in variants:
            rev = BASE if variant in ("old", "hld") else args.revision
            for path in MODULES[variant if kind == "subtree" else kind]:
                sources[variant + ":" + path] = source("library_codex/" + path + ".py", rev)
    report = {
        "baseline": BASE, "revision": args.revision, "command": [sys.executable, *sys.argv],
        "python": sys.version, "platform": platform.platform(), "seed": SEED,
        "affinity": subprocess.check_output(["taskset", "-pc", str(os.getpid())], text=True).strip(),
        "cpu": next(x.split(":", 1)[1].strip() for x in Path("/proc/cpuinfo").read_text().splitlines() if x.startswith("model name")),
        "scriptSha256": digest(Path(__file__).read_text(encoding="utf-8")), "sources": sources,
        "sha256": {name: digest(src) for name, src in sources.items()},
        "timing": "Fresh processes, serial. Peak RSS includes inputs, outputs and JIT.",
        "cases": {},
    }
    rng = random.Random(SEED)
    for kind, (_, _, families, variants) in CASES.items():
        for family in families:
            n, q = dimensions(kind, family)
            case = kind + "_" + family
            runs = {v: [] for v in variants}
            order = []
            for _ in range(args.repeat):
                for v in rng.sample(variants, len(variants)):
                    modules = MODULES[v if kind == "subtree" else kind]
                    code = {"library_codex." + path.replace("/", "."): sources[v + ":" + path] for path in modules}
                    data = subprocess.check_output([sys.executable, __file__, "--worker", kind, family, v],
                                                   cwd=ROOT, text=True, input=json.dumps(code), timeout=90)
                    runs[v].append(json.loads(data))
                    order.append(v)
            for key in ("inputSha256", "outputSha256"):
                if len({row[key] for rows in runs.values() for row in rows}) != 1:
                    raise ValueError(case + ": " + key + " mismatch")
            medians = {v: {key: statistics.median(r[key] for r in rows)
                           for key in rows[0] if not key.endswith("Sha256")} for v, rows in runs.items()}
            report["cases"][case] = {"n": n, "q": q, "order": order, "runs": runs, "medians": medians}
            print(case, medians, flush=True)
    if args.output:
        args.output.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
