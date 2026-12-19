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
BASE = "c81d4ffb0d5d74bd28e4a689bb0c16ba4c695d86"
SEED = 121958
CASES = {
    "build": (131072, 0),
    "unchecked": (131072, 0),
    "location": (32768, 65536),
    "support_small": (4, 65536),
    "support_limit": (64, 65536),
    "support_medium": (128, 65536),
    "support": (8192, 4096),
    "support_once": (8192, 1),
    "tangents_small": (4, 65536),
    "tangents_limit": (128, 65536),
    "tangents_medium": (256, 65536),
    "tangents": (8192, 4096),
    "tangents_once": (8192, 1),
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


def scan_support(vertices, direction):
    dx, dy = direction
    best = vertices[0]
    score = best[0] * dx + best[1] * dy
    for p in vertices:
        v = p[0] * dx + p[1] * dy
        if v > score or (v == score and p < best):
            best = p
            score = v
    return best


def scan_tangents(vertices, point):
    x, y = point
    a = b = vertices[0]
    for p in vertices:
        dx, dy = p[0] - x, p[1] - y
        ax, ay = a[0] - x, a[1] - y
        bx, by = b[0] - x, b[1] - y
        ca = ax * dy - ay * dx
        cb = bx * dy - by * dx
        if ca > 0 or (not ca and dx*dx + dy*dy < ax*ax + ay*ay):
            a = p
        if cb < 0 or (not cb and dx*dx + dy*dy < bx*bx + by*by):
            b = p
    return a, b


def worker(case, variant):
    import resource

    for name, code in json.load(sys.stdin).items():
        module = types.ModuleType("library_codex.geometry." + name)
        sys.modules[module.__name__] = module
        exec(compile(code, name + ".py", "exec"), module.__dict__)
    n, q = CASES[case]
    if variant in ("binary", "linear"):
        module._SUPPORT_SCAN = module._TANGENT_SCAN = 0 if variant == "binary" else n
    rng = random.Random(SEED)
    points = [(x, x*x) for x in range(-n//2, n//2)]
    points = points[n//3:] + points[:n//3]
    if case.startswith("support"):
        queries = [(rng.randint(-n, n), rng.choice((-1, -1, 0, 1))) for _ in range(q)]
    elif case.startswith("tangents"):
        queries = [(rng.randint(-n, n), -rng.randint(1, n*n//4)) for _ in range(q)]
    else:
        queries = [(rng.randint(-n//2, n//2), rng.randint(0, n*n//3)) for _ in range(q)]
    stamp = digest(repr((points, queries)))
    construct = not q or q == 1
    if not construct and variant != "scan":
        poly = module.ConvexPolygon(points)
    gc.collect()
    start = time.perf_counter()
    if construct and variant != "scan":
        poly = module.ConvexPolygon(points, validate=case != "unchecked")
    if not q:
        answers = poly.points
    elif variant == "scan":
        scan = scan_support if case.startswith("support") else scan_tangents
        answers = [scan(points, p) for p in queries]
    else:
        query = getattr(poly, case.split("_")[0])
        answers = [query(p) for p in queries]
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
        baseline = "scan" if case.startswith(("support", "tangents")) else "before"
        variants = [baseline, "after"]
        if case.endswith(("small", "limit")):
            variants.append("binary")
        elif case.endswith("medium"):
            variants.append("linear")
        runs = {v: [] for v in variants}
        order = []
        for _ in range(args.repeat):
            rng.shuffle(variants)
            for v in variants:
                source = versions["before" if v == "before" else "after"]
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
