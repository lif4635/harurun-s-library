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
MODULE = "library_codex/graph_connectivity/FunctionalGraph.py"
BASE = "8d3434bc284932df1b6ff18daf860915131d2c10"
SEED = 122519
N = 200000
Q = 120000
CASES = ("cycle", "star", "chain", "binary", "random", "fork")
PHASES = ("build", "move", "dist", "first_meeting")


def data(case):
    rng = Random(SEED)
    if case == "cycle":
        to = list(range(1, N)) + [0]
    elif case == "star":
        to = [0] * N
    elif case == "chain":
        to = [0] + list(range(N - 1))
    elif case == "binary":
        to = [v // 2 for v in range(N)]
    elif case == "fork":
        to = [max(0, v - 2) for v in range(N)]
    else:
        to = [rng.randrange(N) for _ in range(N)]
    return to


def digest(value):
    return sha256(value.encode()).hexdigest()


def worker(case):
    import resource

    module = ModuleType("functional_graph")
    exec(compile(sys.stdin.read(), MODULE, "exec"), module.__dict__)
    to = data(case)
    rng = Random(SEED + 1)
    gc.collect()
    start = time.perf_counter()
    g = module.FunctionalGraph(to)
    times = [time.perf_counter() - start]
    build_peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    a = [rng.randrange(N) for _ in range(Q)]
    b = [rng.randrange(N) for _ in range(Q)]
    if case == "fork":
        for i in range(0, Q, 2):
            u = a[i]
            if 0 < u < N - 1:
                b[i] = u + 1 if u % 2 else u - 1
    steps = [rng.randrange(d) if d else rng.getrandbits(60) for d in (g.depth[v] for v in a)]
    output = []
    for op, args in ((g.move, steps), (g.dist, b), (g.first_meeting, b)):
        gc.collect()
        start = time.perf_counter()
        answers = [op(u, v) for u, v in zip(a, args)]
        times.append(time.perf_counter() - start)
        output.append(answers)
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    print(json.dumps(dict(seconds=times, buildPeakKiB=build_peak, peakKiB=peak,
                          inputSha256=digest(repr((to, a, b, steps))),
                          outputSha256=digest(repr(output)))))


def sources(revision):
    def read(ref):
        if ref == "working":
            return (ROOT / MODULE).read_text(encoding="utf-8")
        return subprocess.check_output(["git", "show", ref + ":" + MODULE], cwd=ROOT,
                                       text=True, encoding="utf-8")

    before = read(BASE)
    current = read(revision)
    capped = before.replace("(n - 1).bit_length()", "max(depth, default=0).bit_length()")
    if capped == before:
        raise ValueError("baseline height not found")
    plain = current
    for block in (
        "            if k < 8:\n                while k:\n                    v = self.to[v]\n                    k -= 1\n                return v\n",
        "            if du <= dv:\n                return 0 if u == v else -1\n",
        "            if self.to[first] == self.to[second]:\n                return 1\n",
    ):
        if block not in plain:
            raise ValueError("short path not found")
        plain = plain.replace(block, "")
    return {"before": before, "capped": capped, "plain": plain, "after": current}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--worker", choices=CASES)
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
        "phases": PHASES, "seed": SEED, "python": sys.version, "platform": platform.platform(),
        "cpu": next(line.split(":", 1)[1].strip() for line in Path("/proc/cpuinfo").read_text().splitlines()
                    if line.startswith("model name")),
        "scriptSha256": digest(Path(__file__).read_text(encoding="utf-8")),
        "sources": versions, "sha256": {k: digest(v) for k, v in versions.items()}, "cases": {},
    }
    rng = Random(SEED)
    for case in CASES:
        order = []
        variants = tuple(versions)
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
        medians = {}
        for variant, rows in runs.items():
            ms = [round(1000 * median(r["seconds"][i] for r in rows), 3) for i in range(len(PHASES))]
            medians[variant] = ms + [median(r[k] for r in rows) for k in ("buildPeakKiB", "peakKiB")]
        report["cases"][case] = dict(n=N, queriesPerPhase=Q, order=order, runs=runs, medianMsKiB=medians)
        print(case, medians, flush=True)
    if args.output:
        args.output.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
