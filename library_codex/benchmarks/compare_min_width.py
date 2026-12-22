import argparse
from fractions import Fraction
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
BASE = "b68c9fe5eeababa90f8bdb3b6747d443b9aa29a0"
SEED = 122202
CASES = {
    "rectangle": (4, 10000),
    "small": (64, 1000),
    "once": (256, 1),
    "medium": (8192, 1),
    "many": (131072, 1),
    "large_int": (16384, 1),
}


def digest(s):
    return hashlib.sha256(s.encode()).hexdigest()


def sources(revision):
    result = {}
    for name in ("Orientation", "ConvexPolygon"):
        path = "library_codex/geometry/" + name + ".py"
        result[name] = ((ROOT / path).read_text(encoding="utf-8") if revision == "working" else
                        subprocess.check_output(["git", "show", revision + ":" + path], cwd=ROOT, text=True, encoding="utf-8"))
    return result


def inputs(case, n):
    if case == "rectangle":
        return [(0, 0), (4, 0), (4, 3), (0, 3)]
    m = n // 4
    lower = [(x, x*x) for x in range(-m, m)]
    points = lower + [(-x, 2*m*m - y) for x, y in lower]
    if case == "large_int":
        points = [(x * 10**20, y * 10**16) for x, y in points]
    return points[n//3:] + points[:n//3]


def width_by_support(poly):
    points = poly.points
    x, y = points[-1]
    best, scale = 0, 0
    for u, v in points:
        dx, dy = u - x, v - y
        a, b = poly.support((-dy, dx))
        area = dx * (b - y) - dy * (a - x)
        norm = dx * dx + dy * dy
        squared = area * area
        if not scale or squared * scale < best * norm:
            best, scale = squared, norm
        x, y = u, v
    return Fraction(best, scale)


def width_by_area(poly):
    points = poly.points
    n = len(points)
    x, y = points[-1]
    j = 0
    best, scale = 0, 0
    for u, v in points:
        dx, dy = u - x, v - y
        a, b = points[j]
        area = dx * (b - y) - dy * (a - x)
        while True:
            k = j + 1 if j + 1 < n else 0
            c, d = points[k]
            other = dx * (d - y) - dy * (c - x)
            if other <= area:
                break
            area, j = other, k
        norm = dx * dx + dy * dy
        squared = area * area
        if not scale or squared * scale < best * norm:
            best, scale = squared, norm
        x, y = u, v
    return Fraction(best, scale)


def worker(case, variant):
    import resource

    for name, code in json.load(sys.stdin).items():
        module = types.ModuleType("library_codex.geometry." + name)
        sys.modules[module.__name__] = module
        exec(compile(code, name + ".py", "exec"), module.__dict__)
    n, q = CASES[case]
    points = inputs(case, n)
    poly = module.ConvexPolygon(points)
    run = {"support": width_by_support, "area": width_by_area}.get(variant)
    if run is None:
        run = module.ConvexPolygon.min_width2
    stamp = digest(repr((points, q)))
    gc.collect()
    start = time.perf_counter()
    answers = [run(poly) for _ in range(q)]
    elapsed = time.perf_counter() - start
    print(json.dumps(dict(seconds=elapsed, peakKiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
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
        variants = ["support", "area", "candidate"]
        runs = {v: [] for v in variants}
        order = []
        for _ in range(args.repeat):
            rng.shuffle(variants)
            for v in variants:
                source = versions["before" if v != "candidate" else "after"]
                data = subprocess.check_output([sys.executable, __file__, "--worker", case, v],
                                               cwd=ROOT, text=True, input=json.dumps(source), timeout=90)
                runs[v].append(json.loads(data))
                order.append(v)
        for key in ("inputSha256", "outputSha256"):
            assert len({row[key] for rows in runs.values() for row in rows}) == 1
        medians = {v: [round(statistics.median(r["seconds"] for r in rows)*1000, 3),
                       statistics.median(r["peakKiB"] for r in rows)] for v, rows in runs.items()}
        report["cases"][case] = dict(n=n, q=q, order=order, runs=runs, medianMsKiB=medians)
        print(case, medians, flush=True)
    if args.output:
        args.output.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
