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
BASE = "040642e5021f4f328c7e17f6f9400417b3e4868c"
SOURCE = "library_codex/graph_enumeration/ChromaticNumber.py"
SEED = 123101
CASES = ("random", "dense", "blocks", "join", "small")


def graphs(case):
    rng = Random(SEED)
    n = 8 if case == "small" else 20
    for _ in range(1000 if case == "small" else 1):
        if case == "blocks":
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


def worker(case):
    import resource

    sys.path.insert(0, str(ROOT))
    module = ModuleType("ChromaticNumber")
    exec(compile(sys.stdin.buffer.read(), SOURCE, "exec"), module.__dict__)
    solve = module.chromatic_number
    data = list(graphs(case))
    input_hash = digest(data)
    gc.collect()
    start = perf_counter()
    values = [solve(graph, exact=True) for graph in data]
    elapsed = perf_counter() - start
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    if digest(data) != input_hash:
        raise AssertionError((case, "input modified"))
    if any(type(value) is not int for value in values):
        raise AssertionError((case, "expected int"))
    print(json.dumps(dict(ms=elapsed * 1000, peakKiB=peak, values=values, inputSha256=input_hash)))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--repeat", type=int, default=5)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--worker", choices=CASES)
    args = parser.parse_args()
    if args.worker:
        return worker(args.worker)
    if args.repeat < 1 or sys.implementation.name != "pypy" or sys.platform != "linux":
        parser.error("use Linux pypy3 and a positive repeat count")
    sources = {"before": subprocess.check_output(["git", "show", f"{BASE}:{SOURCE}"], cwd=ROOT),
               "after": (ROOT / SOURCE).read_bytes()}
    cpu = next((line.split(":", 1)[1].strip() for line in Path("/proc/cpuinfo").read_text(encoding="utf-8").splitlines()
                if line.startswith("model name")), platform.machine())
    report = dict(measuredAt=datetime.now(timezone.utc).isoformat(), runtime=sys.version,
                  platform=platform.platform(), cpu=cpu, repeat=args.repeat, seed=SEED,
                  command=[sys.executable, *sys.argv], baseline=BASE, source=SOURCE,
                  operation="chromatic_number(graph, exact=True)",
                  sourceSha256={k: sha256(v).hexdigest() for k, v in sources.items()},
                  scriptSha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                  timing="Serial fresh processes; total time for all calls including JIT, excluding setup and validation. Peak RSS includes setup.",
                  cases={})
    for index, case in enumerate(CASES):
        data = list(graphs(case))
        input_hash = digest(data)
        expected = [oracle(graph) for graph in data]
        runs = {key: [] for key in sources}
        order = []
        for trial in range(args.repeat):
            for key in reversed(sources) if (index + trial) % 2 else sources:
                cmd = [sys.executable, __file__, "--worker", case]
                run = json.loads(subprocess.check_output(cmd, input=sources[key], timeout=60))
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
