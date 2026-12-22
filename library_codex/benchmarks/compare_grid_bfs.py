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
BASE = "3a632006645e4f53667f6e173a7c529805632320"
SEED = 122203
CASES = {
    "open": (768, 768),
    "walls": (768, 768),
    "near": (768, 768),
    "far": (768, 768),
    "restore": (768, 768),
    "multi": (384, 384),
    "directed": (512, 512),
    "tiny": (8, 8),
}


def digest(s):
    return hashlib.sha256(s.encode()).hexdigest()


def sources(revision):
    path = "library_codex/shortest_path/GridBFS.py"
    if revision == "working":
        return (ROOT / path).read_text(encoding="utf-8")
    return subprocess.check_output(["git", "show", revision + ":" + path], cwd=ROOT, text=True, encoding="utf-8")


def inputs(case, h, w):
    rng = random.Random(SEED)
    grid = ["." * w] * h
    if case == "walls":
        grid = ["." + "".join(rng.choices("...#", k=w-1)) for _ in range(h)]
    start = (0, 0)
    if case == "multi":
        start = [(rng.randrange(h), rng.randrange(w)) for _ in range(8)]
    goal = (4, 3) if case == "near" else (h-1, w-1)
    moves = ((1, 0), (0, 1), (1, 2)) if case == "directed" else ((1, 0), (-1, 0), (0, 1), (0, -1))
    return grid, start, goal, moves


def repeated_bfs(module, grid, starts):
    best = module.grid_bfs(grid, starts[0])
    for start in starts[1:]:
        new = module.grid_bfs(grid, start)
        for a, b in zip(best, new):
            for c, d in enumerate(b):
                if d >= 0 and (a[c] < 0 or d < a[c]):
                    a[c] = d
    return best


def worker(case, variant):
    import resource

    modules = {}
    for key, code in json.load(sys.stdin).items():
        module = types.ModuleType(key)
        exec(compile(code, key + ".py", "exec"), module.__dict__)
        modules[key] = module
    h, w = CASES[case]
    grid, start, goal, moves = inputs(case, h, w)
    module = modules["before" if variant == "before" else "after"]
    if variant != "generic" and case != "directed":
        moves = module.DIR4
    stamp = digest(repr((grid, start, goal, moves)))
    gc.collect()
    start_time = time.perf_counter()
    if case == "multi" and variant == "before":
        result = repeated_bfs(module, grid, start)
    elif case == "restore":
        if variant == "before":
            dist = module.grid_bfs(grid, start, moves)
            result = dist[goal[0]][goal[1]], modules["after"].grid_path(dist, goal, moves)
        else:
            result = module.grid_shortest_path(grid, start, goal, moves, restore=True)
    elif case in ("near", "far"):
        result = module.grid_shortest_path(grid, start, goal, moves)
    else:
        result = module.grid_bfs(grid, start, moves)
    elapsed = time.perf_counter() - start_time
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    print(json.dumps(dict(seconds=elapsed, peakKiB=peak, inputSha256=stamp, outputSha256=digest(repr(result)))))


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
        "sha256": {k: digest(src) for k, src in versions.items()},
        "cases": {},
    }
    rng = random.Random(SEED)
    for case in args.cases:
        h, w = CASES[case]
        variants = ["before", "candidate"] if case == "directed" else ["before", "generic", "candidate"]
        runs = {v: [] for v in variants}
        order = []
        for _ in range(args.repeat):
            rng.shuffle(variants)
            for v in variants:
                data = subprocess.check_output([sys.executable, __file__, "--worker", case, v],
                                               cwd=ROOT, text=True, input=json.dumps(versions), timeout=90)
                runs[v].append(json.loads(data))
                order.append(v)
        for key in ("inputSha256", "outputSha256"):
            assert len({row[key] for rows in runs.values() for row in rows}) == 1
        medians = {v: [round(statistics.median(r["seconds"] for r in rows)*1000, 3),
                       statistics.median(r["peakKiB"] for r in rows)] for v, rows in runs.items()}
        report["cases"][case] = dict(height=h, width=w, order=order, runs=runs, medianMsKiB=medians)
        print(case, medians, flush=True)
    if args.output:
        args.output.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
