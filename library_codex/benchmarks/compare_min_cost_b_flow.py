import argparse
from datetime import datetime, timezone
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


ROOT = Path(__file__).resolve().parents[2]
BASE = "1c8b7e457fbb90dc8d4db4368c15670e160a61e9"
SOURCE = "library_codex/graph_flow/MinCostBFlow.py"
DEPENDENCY = "library_codex/graph_flow/MaxFlow.py"
SEED = 10158
CASES = ("transport", "circulation", "reverse_path", "parallel")


def workload(name):
    rng = Random(SEED)
    if name == "reverse_path":
        n = 3000
        return n, [1] + [0] * (n - 2) + [-1], [
            (i, i + 1, 0, 2, int(i == n - 2)) for i in range(n - 1)
        ]
    if name == "transport":
        n = 100
        return n, [1] * 50 + [-1] * 50, [
            (u, v, 0, 1, rng.randrange(10**9)) for u in range(50) for v in range(50, n)
        ]
    n, m = (100, 1000) if name == "circulation" else (20, 3000)
    edges = []
    for i in range(m):
        u = rng.randrange(n)
        v = rng.randrange(n) if name == "circulation" else (u + 1) % n
        cost = rng.randrange(-10**9, 10**9) if name == "circulation" else i % 7 - 3
        edges.append((u, v, -rng.randrange(1000), rng.randrange(1000), cost))
    return n, [0] * n, edges


def worker(name):
    import resource

    sys.path.insert(0, str(ROOT))
    ns = {}
    exec(compile(sys.stdin.buffer.read(), SOURCE, "exec"), ns)
    n, supply, edges = workload(name)
    solver = ns["MinCostBFlow"](n)
    for v, b in enumerate(supply):
        solver.add_supply(v, b)
    for edge in edges:
        solver.add_edge(*edge)
    gc.collect()
    start = perf_counter()
    feasible, cost = solver.run()
    elapsed = perf_counter() - start
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    assert feasible
    p = solver.dual
    balance = [0] * n
    total = 0
    for i, (u, v, lo, hi, c) in enumerate(edges):
        f = solver.get_flow(i)
        assert lo <= f <= hi
        assert f == hi or c + p[u] >= p[v]
        assert f == lo or c + p[u] <= p[v]
        total += f * c
        balance[u] += f
        balance[v] -= f
    assert total == cost and balance == supply
    print(json.dumps(dict(ms=elapsed * 1000, peakKiB=peak, cost=cost,
                          inputSha256=sha256(repr((n, supply, edges)).encode()).hexdigest())))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--repeat", type=int, default=5)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--worker", choices=CASES)
    args = parser.parse_args()
    if args.worker:
        return worker(args.worker)
    if args.repeat < 1 or sys.implementation.name != "pypy" or sys.platform != "linux" or not __debug__:
        parser.error("use Linux pypy3 with assertions and a positive repeat count")
    sources = {"before": subprocess.check_output(["git", "show", f"{BASE}:{SOURCE}"], cwd=ROOT),
               "after": (ROOT / SOURCE).read_bytes()}
    cpu = next((line.split(":", 1)[1].strip() for line in Path("/proc/cpuinfo").read_text().splitlines()
                if line.startswith("model name")), platform.machine())
    report = dict(measuredAt=datetime.now(timezone.utc).isoformat(), runtime=sys.version,
                  platform=platform.platform(), cpu=cpu, repeat=args.repeat, seed=SEED,
                  command=[sys.executable, *sys.argv], baseline=BASE, source=SOURCE,
                  sourceSha256={k: sha256(v).hexdigest() for k, v in sources.items()},
                  dependencySha256={DEPENDENCY: sha256((ROOT / DEPENDENCY).read_bytes()).hexdigest()},
                  scriptSha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                  timing="Serial fresh processes. run only, JIT included. Peak RSS includes setup. "
                  "After timing, verify feasibility, cost and residual reduced costs.",
                  cases={})
    for index, name in enumerate(CASES):
        runs = {k: [] for k in sources}
        order = []
        for trial in range(args.repeat):
            for key in reversed(sources) if (index + trial) % 2 else sources:
                cmd = [sys.executable, __file__, "--worker", name]
                run = json.loads(subprocess.check_output(cmd, input=sources[key], timeout=90))
                runs[key].append(run)
                order.append(key)
        assert len({(r["inputSha256"], r["cost"]) for rows in runs.values() for r in rows}) == 1
        summary = {k: dict(medianMs=median(r["ms"] for r in rows),
                           maxKiB=max(r["peakKiB"] for r in rows)) for k, rows in runs.items()}
        report["cases"][name] = dict(order=order, runs=runs, summary=summary)
        print(name, summary, flush=True)
    if args.output:
        args.output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
