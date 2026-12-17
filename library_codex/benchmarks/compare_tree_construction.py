import argparse
import gc
import hashlib
import json
import platform
import random
import statistics
import subprocess
import sys
import time
from array import array
from pathlib import Path

from compare_degree_sequence import ROOT, digest


BASE = "3cfcfcc74e8a7f4c01ec0dbb3248c69e36e1eddc"
PRUFER = "library_codex/tree/PruferCode.py"
DEGREES = "library_codex/graph/DegreeSequence.py"
SEED = 261218
CASES = {
    "tree_path": 200000, "tree_star": 200000, "tree_random": 200000, "tree_small": 16,
    "edges_random": 200000, "edges_star": 200000, "edges_path": 200000,
    "adj_random": 200000, "adj_star": 200000, "adj_path": 200000, "adj_small": 16,
}


def inputs(case, n):
    rng = random.Random(SEED)
    if case.startswith("tree_"):
        if case.endswith("path"):
            return [1] + [2] * (n - 2) + [1]
        if case.endswith("star"):
            return [1] * (n - 1) + [n - 1]
        degrees = [1] * n
        for _ in range(n - 2):
            degrees[rng.randrange(n)] += 1
        return degrees
    if case.endswith("path"):
        return list(range(1, n - 1))
    if case.endswith("star"):
        return [n - 1] * (n - 2)
    return [rng.randrange(n) for _ in range(n - 2)]


def via_code(degrees, decode):
    n = len(degrees)
    if n == 1:
        return [] if degrees[0] == 0 else None
    if not n or sum(degrees) != 2 * n - 2 or min(degrees) < 1:
        return None
    code = [v for v, d in enumerate(degrees) for _ in range(d - 1)]
    return decode(code, n)


def check_tree(degrees, edges):
    n = len(degrees)
    assert len(edges) == n - 1
    actual = [0] * n
    parent = list(range(n))
    for u, v in edges:
        assert 0 <= u < n and 0 <= v < n
        actual[u] += 1
        actual[v] += 1
        while u != parent[u]:
            parent[u] = parent[parent[u]]
            u = parent[u]
        while v != parent[v]:
            parent[v] = parent[parent[v]]
            v = parent[v]
        assert u != v
        parent[u] = v
    assert degrees == actual


def worker(case, variant):
    import resource

    api = {}
    exec(compile(sys.stdin.read(), variant, "exec"), api)
    if variant == "direct":
        solve = api["realize_tree"]
    elif case.startswith("tree_"):
        solve = lambda data: via_code(data, api["prufer_decode_edges"])
    elif case.startswith("edges_"):
        solve = api["prufer_decode_edges"]
    else:
        solve = api["prufer_decode"]
    data = inputs(case, CASES[case])
    saved = data.copy()
    fingerprint = hashlib.sha256(array("i", data).tobytes()).hexdigest()
    loops = 10000 if case.endswith("small") else 1
    gc.collect()
    start = time.perf_counter()
    for _ in range(loops):
        out = solve(data)
    seconds = time.perf_counter() - start
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    assert saved == data
    if case.startswith("tree_"):
        check_tree(data, out)
    elif case.startswith("adj_"):
        assert api["prufer_encode"](out) == data
    else:
        degrees = [1] * CASES[case]
        for v in data:
            degrees[v] += 1
        check_tree(degrees, out)
    print(json.dumps(dict(seconds=seconds, peakKiB=peak, inputSha256=fingerprint,
                          outputSha256=digest(repr(out)), loops=loops, verified=True)))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--worker", nargs=2)
    parser.add_argument("--repeat", type=int, default=5)
    parser.add_argument("--case", choices=CASES)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if args.worker:
        worker(*args.worker)
        return
    if args.repeat < 1 or not __debug__:
        parser.error("require a positive repeat count and enabled assertions")
    sources = {
        "old": subprocess.check_output(["git", "show", BASE + ":" + PRUFER], cwd=ROOT, text=True, encoding="utf-8"),
        "new": (ROOT / PRUFER).read_text(encoding="utf-8"),
        "direct": (ROOT / DEGREES).read_text(encoding="utf-8"),
    }
    report = {
        "baseline": BASE, "command": [sys.executable, *sys.argv], "seed": SEED,
        "platform": platform.platform(), "python": sys.version,
        "cpu": next(line.split(":", 1)[1].strip() for line in Path("/proc/cpuinfo").read_text().splitlines()
                    if line.startswith("model name")),
        "scriptSha256": digest(Path(__file__).read_text(encoding="utf-8")),
        "sources": sources, "sha256": {k: digest(v) for k, v in sources.items()},
        "cases": {},
    }
    rng = random.Random(SEED)
    for case, n in CASES.items():
        if args.case and case != args.case:
            continue
        runs = {"old": [], "new": []}
        if case.startswith("tree_"):
            runs["direct"] = []
        order = []
        for _ in range(args.repeat):
            for variant in rng.sample(list(runs), len(runs)):
                order.append(variant)
                data = subprocess.check_output(
                    [sys.executable, __file__, "--worker", case, variant],
                    input=sources[variant], text=True, timeout=90, cwd=ROOT,
                )
                runs[variant].append(json.loads(data))
        assert len({r["inputSha256"] for rows in runs.values() for r in rows}) == 1
        for rows in runs.values():
            assert len({r["outputSha256"] for r in rows}) == 1
        if "direct" not in runs:
            assert runs["old"][0]["outputSha256"] == runs["new"][0]["outputSha256"]
        medians = {v: {k: statistics.median(r[k] for r in rows) for k in ("seconds", "peakKiB")}
                   for v, rows in runs.items()}
        report["cases"][case] = {"n": n, "order": order, "runs": runs, "medians": medians}
        print(case, medians, flush=True)
    if args.output:
        args.output.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
