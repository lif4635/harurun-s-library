import argparse
import gc
from hashlib import sha256
import json
from pathlib import Path
import platform
from random import Random
from statistics import median
import subprocess
import sys
import time
from types import ModuleType


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from library_codex.tools.benchmark_csr_graph import list_graph, make_edges


BASE = "bac18ff0c12b22eb039f874d1674f4c46bbafe19"
MODULE = "library_codex/graph/CSRGraph.py"
PLAIN = "library_codex/shortest_path/Dijkstra.py"
SEED = 8200
CASES = ("quick", "large", "uniform", "ties", "sinks", "chain", "goal", "float", "wide")


def digest(text):
    return sha256(text.encode()).hexdigest()


def data(case):
    n = 100000 if case in ("large", "chain", "sinks") else 20000
    if case == "chain":
        return n, [(i, i + 1, 1) for i in range(n - 1)], None
    rng = Random(SEED)
    if case == "sinks":
        return n, [(0, i, rng.randrange(1000000)) for i in range(1, n)], None
    if case in ("uniform", "ties"):
        bound = 4 if case == "ties" else 1000000
        return n, [(rng.randrange(n), rng.randrange(n), rng.randrange(bound)) for _ in range(5 * n)], None
    edges = make_edges(n, n * 5, SEED, True)
    if case == "wide":
        edges = [(u, v, w << 80) for u, v, w in edges]
    if case == "float":
        edges = [(u, v, w * 0.5) for u, v, w in edges]
    return n, edges, 10 if case == "goal" else None


def worker(case):
    import resource

    module = ModuleType("dijkstra_bench")
    exec(compile(sys.stdin.read(), MODULE, "exec"), module.__dict__)
    n, edges, goal = data(case)
    if hasattr(module, "CSRGraph"):
        build, solve = module.CSRGraph, module.dijkstra_csr
    else:
        build, solve = list_graph, module.dijkstra
    gc.collect()
    cpu_start = time.process_time()
    start = time.perf_counter()
    graph = build(n, edges)
    split = time.perf_counter()
    cpu_split = time.process_time()
    answers = solve(graph, 0, goal)
    stop = time.perf_counter()
    cpu_stop = time.process_time()
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    print(json.dumps(dict(build=split-start, solve=stop-split, total=stop-start,
                          buildCpu=cpu_split-cpu_start, solveCpu=cpu_stop-cpu_split,
                          peakKiB=peak, vertices=n, edges=len(edges), goal=goal,
                          inputSha256=digest(repr((n, edges, goal))), outputSha256=digest(repr(answers)),
                          checksum=sum(d for d in answers[0] if d != float("inf")))))


def sources(revision):
    def read(ref, path):
        if ref == "working":
            return (ROOT / path).read_text(encoding="utf-8")
        return subprocess.check_output(["git", "show", ref + ":" + path], cwd=ROOT,
                                       text=True, encoding="utf-8")

    current = read(revision, MODULE)
    simple = current.replace("    pending = 1\n", "", 1).replace("while pending:", "while heap:", 1)
    simple = simple.replace("        pending -= 1\n", "", 1)
    a = simple.index("                if offsets[other] ==")
    b = simple.index("                if packed and", a)
    simple = simple[:a] + simple[b:]
    return {"list": read(BASE, PLAIN), "before": read(BASE, MODULE), "packed": simple, "current": current}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--worker", choices=CASES)
    parser.add_argument("--case", choices=CASES, action="append")
    parser.add_argument("--repeat", type=int, default=5)
    parser.add_argument("--revision", default="working")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if args.worker:
        return worker(args.worker)
    if args.repeat < 1:
        parser.error("--repeat must be positive")
    versions = sources(args.revision)
    report = {
        "baseline": BASE, "revision": args.revision, "command": [sys.executable, *sys.argv],
        "seed": SEED, "python": sys.version, "platform": platform.platform(),
        "cpu": next(line.split(":", 1)[1].strip() for line in Path("/proc/cpuinfo").read_text().splitlines()
                    if line.startswith("model name")),
        "scriptSha256": digest(Path(__file__).read_text(encoding="utf-8")),
        "generatorSha256": digest((ROOT / "library_codex/tools/benchmark_csr_graph.py").read_text(encoding="utf-8")),
        "sources": versions, "sha256": {k: digest(v) for k, v in versions.items()}, "cases": {},
    }
    rng = Random(SEED)
    for case in args.case or CASES:
        order = []
        variants = list(versions)
        runs = {v: [] for v in variants}
        for _ in range(args.repeat):
            for variant in rng.sample(variants, len(variants)):
                raw = subprocess.check_output([sys.executable, __file__, "--worker", case],
                                              cwd=ROOT, text=True, input=versions[variant], timeout=90)
                runs[variant].append(json.loads(raw))
                order.append(variant)
        for field in ("inputSha256", "outputSha256"):
            if len({r[field] for rows in runs.values() for r in rows}) != 1:
                raise AssertionError((case, field))
        medians = {v: [round(1000 * median(r[k] for r in rows), 3) for k in ("build", "solve", "total")]
                      + [median(r["peakKiB"] for r in rows)] for v, rows in runs.items()}
        report["cases"][case] = dict(order=order, runs=runs, medianBuildSolveTotalMsKiB=medians)
        print(case, medians, flush=True)
    if args.output:
        args.output.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
