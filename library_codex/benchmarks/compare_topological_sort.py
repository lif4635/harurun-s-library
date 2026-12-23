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
BASE = "ffb5534e3432480c5c7420969ba575df634cc869"
SEED = 122302
CASES = {
    "chain": (200000, False, False),
    "shuffled": (120000, False, False),
    "cycle": (120000, False, False),
    "lex_empty": (200000, True, False),
    "lex_shuffled": (120000, True, False),
    "lex_reverse": (200000, True, False),
    "lex_star": (120000, True, False),
    "csr_chain": (200000, False, True),
    "csr_shuffled": (120000, False, True),
    "csr_lex_shuffled": (120000, True, True),
    "tiny": (10, False, False),
}


def digest(s):
    return hashlib.sha256(s.encode()).hexdigest()


def source(revision, name):
    path = "library_codex/graph/" + name + ".py"
    if revision == "working":
        return (ROOT / path).read_text(encoding="utf-8")
    return subprocess.check_output(["git", "show", revision + ":" + path], cwd=ROOT, text=True, encoding="utf-8")


def sources(revision, csr):
    code = source(revision, "CSRGraph" if csr else "TopologicalSort")
    statement = "from library_codex.graph._TopologicalOrder import _lex_order"
    if statement in code:
        code = code.replace(statement, source(revision, "_TopologicalOrder"))
    return code


def inputs(case, n):
    rng = random.Random(SEED)
    if case.endswith("empty"):
        return [[] for _ in range(n)]
    if case.endswith("reverse"):
        return [[]] + [[v - 1] for v in range(1, n)]
    if case.endswith("star"):
        return [[] for _ in range(n - 1)] + [list(range(n - 1))]
    if case.endswith("chain") or case == "cycle":
        return [[v + 1] for v in range(n - 1)] + ([[n // 2]] if case == "cycle" else [[]])
    vertices = list(range(n))
    rng.shuffle(vertices)
    graph = [[] for _ in range(n)]
    for i, u in enumerate(vertices[:-1]):
        graph[u] = [vertices[rng.randrange(i + 1, n)] for _ in range(3)]
    return graph


def worker(case, variant):
    import resource

    module = types.ModuleType(variant)
    exec(compile(json.load(sys.stdin), variant + ".py", "exec"), module.__dict__)
    n, lex, csr = CASES[case]
    rows = inputs(case, n)
    degrees = [0] * n
    stamp = hashlib.sha256()
    for row in rows:
        stamp.update(repr(row).encode())
        for v in row:
            degrees[v] += 1
    graph = module.CSRGraph.from_adjacency(rows) if csr else rows
    sort = module.topological_sort_csr if csr else module.topological_sort
    del rows
    gc.collect()
    start = time.perf_counter()
    if variant == "supplied":
        result = sort(graph, lex, check_unique=True, in_deg=degrees)
    elif variant == "checked":
        result = sort(graph, lex, check_unique=True)
    else:
        result = sort(graph, lex)
    elapsed = time.perf_counter() - start
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    order = result if variant in ("before", "after") else result[0]
    unique = order is not None and all(
        (order[i+1] in graph.to[graph.start[u]:graph.start[u+1]] if csr else order[i+1] in graph[u])
        for i, u in enumerate(order[:-1]))
    if variant in ("checked", "supplied"):
        assert result[1] == unique
    print(json.dumps(dict(seconds=elapsed, peakKiB=peak, inputSha256=stamp.hexdigest(),
                          outputSha256=digest(repr((order, unique))))))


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
    versions = {key + suffix: sources(revision, csr)
                for key, revision in (("before", BASE), ("after", args.revision))
                for suffix, csr in (("", False), ("_csr", True))}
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
        n, lex, csr = CASES[case]
        variants = ["before", "after", "checked", "supplied"]
        runs = {v: [] for v in variants}
        order = []
        for _ in range(args.repeat):
            rng.shuffle(variants)
            for v in variants:
                key = ("before" if v == "before" else "after") + ("_csr" if csr else "")
                data = subprocess.check_output([sys.executable, __file__, "--worker", case, v],
                                               cwd=ROOT, text=True, input=json.dumps(versions[key]), timeout=90)
                runs[v].append(json.loads(data))
                order.append(v)
        for key in ("inputSha256", "outputSha256"):
            assert len({row[key] for rows in runs.values() for row in rows}) == 1
        medians = {v: [round(statistics.median(r["seconds"] for r in rows)*1000, 3),
                       statistics.median(r["peakKiB"] for r in rows)] for v, rows in runs.items()}
        report["cases"][case] = dict(n=n, lex=lex, csr=csr, order=order, runs=runs, medianMsKiB=medians)
        print(case, medians, flush=True)
    if args.output:
        args.output.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
