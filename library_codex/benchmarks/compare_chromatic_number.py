import argparse
from datetime import datetime, timezone
import gc
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path
import platform
from random import Random
from statistics import median
import subprocess
import sys
from time import perf_counter
from types import ModuleType


ROOT = Path(__file__).resolve().parents[2]
BASE = "0a575c66474d492b22272fa171d8552ae6e33831"
SOURCE = "library_codex/graph_enumeration/ChromaticNumber.py"
SEED = 123101
CASES = ("random", "dense", "blocks", "join", "small", "path", "triangles", "petals", "petals21", "cycle")
ALL_CASES = CASES + ("twins", "squares", "mixed", "mycielski")


def symmetric_graph(squares):
    a = 36 if squares else 13
    edges = list(combinations(range(4), 2))
    edges.extend((u, v) for u in (0, 1) for v in range(4, a))
    if squares:
        for start in range(4, a, 4):
            edges.extend((start + i, start + (i + 1) % 4) for i in range(4))
    edges.extend(((0, a), (1, a + 1), (a, a + 1)))
    for i in range(5):
        v = a + 2 + i
        edges.extend(((a, v), (a + 1, v), (v, a + 2 + (i + 1) % 5)))
    return a + 7, edges


def mycielski():
    n = 5
    edges = [(i, (i + 1) % n) for i in range(n)]
    for _ in range(2):
        edges += [(u + n, v) for u, v in edges] + [(u, v + n) for u, v in edges]
        edges.extend((i + n, 2 * n) for i in range(n))
        n = 2 * n + 1
    return n, edges


def petals(count):
    edges = []
    for i in range(count):
        start = 4 * i + 1
        ring = [0, *range(start, start + 4), 0]
        edges.extend(zip(ring, ring[1:]))
    a = 4 * count + 1
    for i in range(5):
        u, v = a + i, a + (i + 1) % 5
        edges.extend(((u, v), (u + 5, v), (u, v + 5), (u + 5, a + 10)))
    edges.extend(((0, a + 11), (a + 11, a + 10)))
    return a + 12, edges


def graphs(case):
    rng = Random(SEED)
    n = 8 if case == "small" else 20
    for index in range({"small": 1000, "mixed": 300}.get(case, 1)):
        if case in ("twins", "squares"):
            n, edges = symmetric_graph(case == "squares")
        elif case == "mycielski":
            n, edges = mycielski()
        elif case == "mixed":
            p = (0.3, 0.5, 0.8)[index % 3]
            edges = [(u, v) for u, v in combinations(range(n), 2) if rng.random() < p]
        elif case in ("petals", "petals21"):
            n, edges = petals(3 if case == "petals" else 2)
        elif case == "path":
            n = 500
            edges = [(i, i + 1) for i in range(n - 1)]
        elif case == "triangles":
            n = 301
            edges = [edge for i in range(0, n - 1, 2)
                     for edge in ((i, i + 1), (i, i + 2), (i + 1, i + 2))]
        elif case == "cycle":
            n = 101
            edges = [(i, (i + 1) % n) for i in range(n)]
        elif case == "blocks":
            edges = [(u, v) for start in range(0, 15, 3)
                     for u, v in combinations(range(start, start + 4), 2)]
            edges.extend(combinations(range(15, 20), 2))
        elif case == "join":
            edges = [(u, v) for u, v in combinations(range(n), 2)
                     if u // 5 != v // 5 or v - u in (1, 4)]
        else:
            p = 0.8 if case == "dense" else 0.5
            edges = [(u, v) for u, v in combinations(range(n), 2) if rng.random() < p]
        graph = [[] for _ in range(n)]
        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)
        yield graph


def oracle(graph):
    order = sorted(range(len(graph)), key=lambda v: -len(graph[v]))
    adj = [sum(1 << u for u in graph[v]) for v in order]
    best = len(graph) + 1
    stack = [(0, ())]
    while stack:
        i, groups = stack.pop()
        if len(groups) >= best:
            continue
        if i == len(graph):
            best = len(groups)
            continue
        bit = 1 << order[i]
        stack.append((i + 1, groups + (bit,)))
        for j, mask in enumerate(groups):
            if not adj[i] & mask:
                stack.append((i + 1, groups[:j] + (mask | bit,) + groups[j + 1:]))
    return best


def digest(data):
    return sha256(repr(data).encode()).hexdigest()


def worker(case, restore):
    import resource

    sys.path.insert(0, str(ROOT))
    module = ModuleType("ChromaticNumber")
    exec(compile(sys.stdin.buffer.read(), SOURCE, "exec"), module.__dict__)
    solve = module.minimum_vertex_coloring if restore else module.chromatic_number
    data = list(graphs(case))
    input_hash = digest(data)
    gc.collect()
    start = perf_counter()
    values = [solve(graph) for graph in data] if restore else [solve(graph, exact=True) for graph in data]
    elapsed = perf_counter() - start
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    if digest(data) != input_hash:
        raise AssertionError((case, "input modified"))
    if restore:
        for graph, colors in zip(data, values):
            k = len(set(colors))
            if len(colors) != len(graph) or set(colors) != set(range(k)):
                raise AssertionError((case, "invalid colors"))
            if any(colors[v] == colors[u] for v, row in enumerate(graph) for u in row):
                raise AssertionError((case, "monochromatic edge"))
        values = [len(set(colors)) for colors in values]
    if any(type(value) is not int for value in values):
        raise AssertionError((case, "expected int"))
    print(json.dumps(dict(ms=elapsed * 1000, peakKiB=peak, values=values, inputSha256=input_hash)))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--repeat", type=int, default=5)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--worker", choices=ALL_CASES)
    parser.add_argument("--cases", choices=ALL_CASES, nargs="+", default=CASES)
    parser.add_argument("--baseline", default=BASE)
    parser.add_argument("--restore", action="store_true")
    args = parser.parse_args()
    if args.worker:
        return worker(args.worker, args.restore)
    if args.repeat < 1 or sys.implementation.name != "pypy" or sys.platform != "linux":
        parser.error("use Linux pypy3 and a positive repeat count")
    base = subprocess.check_output(["git", "rev-parse", "--verify", "--end-of-options", args.baseline + "^{commit}"], cwd=ROOT, text=True).strip()
    sources = {"before": subprocess.check_output(["git", "show", f"{base}:{SOURCE}"], cwd=ROOT),
               "after": (ROOT / SOURCE).read_text(encoding="utf-8").encode()}
    cpu = next((line.split(":", 1)[1].strip() for line in Path("/proc/cpuinfo").read_text(encoding="utf-8").splitlines()
                if line.startswith("model name")), platform.machine())
    report = dict(measuredAt=datetime.now(timezone.utc).isoformat(), runtime=sys.version,
                  platform=platform.platform(), cpu=cpu, repeat=args.repeat, seed=SEED,
                  command=[sys.executable, *sys.argv], baseline=base, source=SOURCE,
                  operation="minimum_vertex_coloring(graph)" if args.restore else "chromatic_number(graph, exact=True)",
                  sourceSha256={k: sha256(v).hexdigest() for k, v in sources.items()},
                  scriptSha256=sha256(Path(__file__).read_text(encoding="utf-8").encode()).hexdigest(),
                  timing="Serial fresh processes; total time for all calls including JIT, excluding setup and validation. Peak RSS includes setup.",
                  cases={})
    known = {"path": 2, "triangles": 3, "petals": 4, "petals21": 4, "cycle": 3,
             "twins": 5, "squares": 5, "mycielski": 5}
    for index, case in enumerate(args.cases):
        data = list(graphs(case))
        input_hash = digest(data)
        expected = [known[case]] if case in known else [oracle(graph) for graph in data]
        runs = {key: [] for key in sources}
        order = []
        for trial in range(args.repeat):
            for key in reversed(sources) if (index + trial) % 2 else sources:
                cmd = [sys.executable, __file__, "--worker", case]
                if args.restore:
                    cmd.append("--restore")
                run = json.loads(subprocess.check_output(cmd, input=sources[key], timeout=15))
                values = run.pop("values")
                if run["inputSha256"] != input_hash or values != expected:
                    raise AssertionError((case, key, trial, "input or result mismatch"))
                run["outputSha256"] = digest(values)
                runs[key].append(run)
                order.append(key)
        summary = {k: dict(medianMs=round(median(r["ms"] for r in rows), 6),
                           maxKiB=max(r["peakKiB"] for r in rows)) for k, rows in runs.items()}
        report["cases"][case] = dict(n=len(data[0]), calls=len(data),
                                     totalEdges=sum(sum(map(len, graph)) for graph in data) // 2,
                                     expected=expected[0] if len(data) == 1 else digest(expected),
                                     order=order, runs=runs, summary=summary)
        print(case, summary, flush=True)
    if args.output:
        args.output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
