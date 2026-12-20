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
BASE = "9bbc78ee1b12c49a0d0d262fca90ae5408919211"
SEED = 20261220
CASES = {
    "vertex_once": (16384, 1),
    "edge_once": (16384, 1),
    "vertex_bfs": (4096, 2048),
    "edge_bfs": (4096, 2048),
    "vertex_path": (65536, 131072),
    "vertex_star": (65536, 131072),
    "vertex_cycles": (65536, 131072),
    "edge_path": (65536, 131072),
    "edge_cycles": (65536, 131072),
}


def digest(s):
    return hashlib.sha256(s.encode()).hexdigest()


def sources(revision):
    names = ["graph_connectivity/LowLink"]
    if revision == BASE:
        names += ["graph_connectivity/TwoEdgeConnectedComponents", "graph_connectivity/BridgeForest",
                  "graph_connectivity/BiconnectedComponents", "range_query/StaticRMQ", "tree/EulerTour", "tree/LCA"]
    else:
        names.append("graph_connectivity/CutConnectivity")
    result = {}
    for name in names:
        path = "library_codex/" + name + ".py"
        result[name] = ((ROOT / path).read_text(encoding="utf-8") if revision == "working" else
                        subprocess.check_output(["git", "show", revision + ":" + path], cwd=ROOT, text=True, encoding="utf-8"))
    return result


def inputs(case, n, q):
    rng = random.Random(SEED)
    edges = [(i - 1, i) for i in range(1, n)]
    if case.endswith("star"):
        edges = [(0, i) for i in range(1, n)]
    elif not case.endswith("path"):
        edges += [(i, i + 2) for i in range(0, n - 2, 3)]
    limit = n if case.startswith("vertex") else len(edges)
    if q == 1:
        return edges, [(0, n - 1, n // 2)]
    queries = [(rng.randrange(n), rng.randrange(n), 0 if case.endswith("star") else rng.randrange(limit))
               for _ in range(q)]
    return edges, queries


def bfs_query(n, edges, vertex):
    adj = [[] for _ in range(n)]
    for i, (u, v) in enumerate(edges):
        adj[u].append((v, i))
        adj[v].append((u, i))

    def query(u, v, x):
        if vertex and (x == u or x == v):
            return False
        seen = bytearray(n)
        seen[u] = 1
        queue = [u]
        for a in queue:
            if a == v:
                return True
            for b, edge in adj[a]:
                if not seen[b] and (b if vertex else edge) != x:
                    seen[b] = 1
                    queue.append(b)
        return False

    return query


def prepare(modules, variant, n, edges, vertex):
    if variant == "bfs":
        return bfs_query(n, edges, vertex)
    if variant == "block":
        tree = modules["BiconnectedComponents"].BlockCutTree(n, edges)
        lca = modules["LCA"].LCA(tree.tree)
        ids = tree.vertex_id
        cut = tree.articulation_id
        return lambda u, v, x: u != x and v != x and (cut[x] < 0 or not lca.on_path(cut[x], ids[u], ids[v]))
    if variant == "bridge":
        forest = modules["BridgeForest"].BridgeForest(n, edges)
        return lambda u, v, i: not forest.is_bridge_separator(i, u, v)
    cut = modules["CutConnectivity"].CutConnectivity(n, edges)
    return cut.without_vertex if vertex else cut.without_edge


def worker(case, variant):
    import resource

    modules = {}
    for name, code in json.load(sys.stdin).items():
        module = types.ModuleType("library_codex." + name.replace("/", "."))
        sys.modules[module.__name__] = module
        exec(compile(code, name + ".py", "exec"), module.__dict__)
        modules[name.split("/")[-1]] = module
    n, q = CASES[case]
    edges, queries = inputs(case, n, q)
    stamp = digest(repr((edges, queries)))
    gc.collect()
    start = time.perf_counter()
    query = prepare(modules, variant, n, edges, case.startswith("vertex"))
    built = time.perf_counter()
    answers = [query(u, v, x) for u, v, x in queries]
    elapsed = time.perf_counter() - start
    print(json.dumps(dict(seconds=elapsed, buildSeconds=built-start,
                          peakKiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
                          inputSha256=stamp, outputSha256=digest(repr(answers)))))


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
        baseline = "bfs" if case.endswith(("once", "bfs")) else "block" if case.startswith("vertex") else "bridge"
        variants = [baseline, "cut"]
        runs = {v: [] for v in variants}
        order = []
        for _ in range(args.repeat):
            rng.shuffle(variants)
            for v in variants:
                source = versions["after" if v == "cut" else "before"]
                data = subprocess.check_output([sys.executable, __file__, "--worker", case, v],
                                               cwd=ROOT, text=True, input=json.dumps(source), timeout=90)
                runs[v].append(json.loads(data))
                order.append(v)
        for key in ("inputSha256", "outputSha256"):
            assert len({row[key] for rows in runs.values() for row in rows}) == 1
        medians = {v: [round(statistics.median(r["seconds"] for r in rows)*1000, 3),
                       statistics.median(r["peakKiB"] for r in rows)] for v, rows in runs.items()}
        build = {v: round(statistics.median(r["buildSeconds"] for r in rows)*1000, 3) for v, rows in runs.items()}
        report["cases"][case] = dict(n=n, q=q, order=order, runs=runs, medianMsKiB=medians, buildMs=build)
        print(case, medians, build, flush=True)
    if args.output:
        args.output.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
