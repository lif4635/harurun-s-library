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
from time import perf_counter
from types import ModuleType


ROOT = Path(__file__).resolve().parents[2]
SOURCE = "library_codex/graph_enumeration/EnumerateCliques.py"
BASE = "40754c4aa6aee4021c8e2ba416813c73460a414b"
SEED = 122903
CASES = {"path": 12000, "star": 12000, "middle": 12000, "random": 12000,
         "blocks": 3001, "complete": 16, "bipartite": 300}


def data(case):
    n = CASES[case]
    graph = [[] for _ in range(n)]

    def add(i, j):
        graph[i].append(j)
        graph[j].append(i)

    if case == "path":
        for i in range(1, n):
            add(i - 1, i)
    elif case in ("star", "middle"):
        hub = 0 if case == "star" else n // 2
        for i in range(n):
            if i != hub:
                add(hub, i)
    elif case == "random":
        rng = Random(SEED)
        m = 0
        while m < 2 * n:
            i, j = rng.randrange(n), rng.randrange(n)
            if i != j and j not in graph[i]:
                add(i, j)
                m += 1
        for row in graph:
            rng.shuffle(row)
    elif case == "bipartite":
        for i in range(n // 2):
            for j in range(n // 2, n):
                add(i, j)
    else:
        size = 6 if case == "blocks" else n
        for start in range(0, n - 1, size - 1):
            for i in range(start, start + size):
                for j in range(start, i):
                    add(i, j)
    return graph


def worker(case):
    import resource

    module = ModuleType("EnumerateCliques")
    exec(compile(sys.stdin.buffer.read(), SOURCE, "exec"), module.__dict__)
    graph = data(case)
    visits = checksum = 0

    def collect(vertices):
        nonlocal visits, checksum
        visits += 1
        checksum = (checksum * 1000003 + sum(vertices) * 31 + len(vertices)) & ((1 << 40) - 1)

    gc.collect()
    start = perf_counter()
    count = module.enumerate_cliques(graph, collect)
    elapsed = perf_counter() - start
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    if count != visits:
        raise AssertionError((case, count, visits))
    print(json.dumps(dict(totalMs=elapsed * 1000, peakKiB=peak, count=count, checksum=checksum,
                          m=sum(map(len, graph)) // 2, inputSha256=sha256(repr(graph).encode()).hexdigest())))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--repeat", type=int, default=5)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--worker", choices=CASES)
    args = parser.parse_args()
    if args.worker:
        return worker(args.worker)
    if args.repeat < 1:
        parser.error("--repeat must be positive")
    sources = {"before": subprocess.check_output(["git", "show", f"{BASE}:{SOURCE}"], cwd=ROOT),
               "after": (ROOT / SOURCE).read_bytes()}
    cpu = next((line.split(":", 1)[1].strip() for line in Path("/proc/cpuinfo").read_text().splitlines()
                if line.startswith("model name")), platform.machine())
    report = dict(runtime=sys.version, platform=platform.platform(), cpu=cpu, seed=SEED,
                  repeat=args.repeat, command=[sys.executable, *sys.argv], baseline=BASE, source=SOURCE,
                  sourceSha256={k: sha256(v).hexdigest() for k, v in sources.items()},
                  scriptSha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                  timing="Serial fresh processes. Includes JIT and callback, excludes source loading and graph generation. RSS includes input.",
                  cases={})
    rng = Random(SEED)
    for case, n in CASES.items():
        runs = {v: [] for v in sources}
        order = []
        for _ in range(args.repeat):
            for variant in rng.sample(list(sources), len(sources)):
                cmd = [sys.executable, __file__, "--worker", case]
                run = json.loads(subprocess.check_output(cmd, input=sources[variant], timeout=60))
                runs[variant].append(run)
                order.append(variant)
        for key in ("inputSha256", "m", "count", "checksum"):
            if len({row[key] for rows in runs.values() for row in rows}) != 1:
                raise AssertionError((case, key))
        medians = {v: {k: round(median(row[k] for row in rows), 4)
                       for k in ("totalMs", "peakKiB")} for v, rows in runs.items()}
        report["cases"][case] = dict(n=n, m=run["m"], order=order, runs=runs, medians=medians)
        print(case, medians, flush=True)
    if args.output:
        args.output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
