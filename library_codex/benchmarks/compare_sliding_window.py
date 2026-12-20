import argparse
from array import array
from collections import deque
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
BASE = "36a2946451ea15dee4ab38f627a5d693afcdcf6f"
SEED = 122025
CASES = {
    "random": (1000000, 512),
    "increasing": (1000000, 65536),
    "decreasing": (1000000, 65536),
    "ties": (1000000, 512),
    "single": (1000000, 1),
    "whole": (1000000, 1000000),
    "maximum": (1000000, 512),
    "argmin_right": (1000000, 512),
    "argmin_left": (1000000, 512),
}


def digest(s):
    return hashlib.sha256(s.encode()).hexdigest()


def sources(revision):
    path = "library_codex/sequence_structure/SlidingWindowMinimum.py"
    code = ((ROOT / path).read_text(encoding="utf-8") if revision == "working" else
            subprocess.check_output(["git", "show", revision + ":" + path], cwd=ROOT, text=True, encoding="utf-8"))
    return {"SlidingWindowMinimum": code}


def positions(a, width, rightmost):
    q = deque()
    result = []
    for i, v in enumerate(a):
        if q and q[0] <= i - width:
            q.popleft()
        if rightmost:
            while q and a[q[-1]] >= v:
                q.pop()
        else:
            while q and a[q[-1]] > v:
                q.pop()
        q.append(i)
        if i + 1 >= width:
            result.append(q[0])
    return result


def worker(case, variant):
    import resource

    module = types.ModuleType("SlidingWindowMinimum")
    code = json.load(sys.stdin)["SlidingWindowMinimum"]
    exec(compile(code, "SlidingWindowMinimum.py", "exec"), module.__dict__)
    n, width = CASES[case]
    rng = random.Random(SEED)
    if case == "increasing":
        a = list(range(n))
    elif case == "decreasing":
        a = list(range(n, 0, -1))
    else:
        bound = 8 if case == "ties" or case.startswith("argmin") else 1 << 30
        a = [rng.randrange(bound) for _ in range(n)]
    stamp = hashlib.sha256(array("q", a)).hexdigest()
    minimum = module.sliding_window_minimum
    gc.collect()
    start = time.perf_counter()
    if case == "maximum":
        if variant == "before":
            answers = [-x for x in minimum([-x for x in a], width)]
        else:
            answers = module.sliding_window_maximum(a, width)
    elif case.startswith("argmin"):
        right = case == "argmin_right"
        if variant == "deque":
            answers = positions(a, width, right)
        else:
            answers = minimum(a, width, index=True, rightmost=right)
    else:
        answers = minimum(a, width)
    elapsed = time.perf_counter() - start
    print(json.dumps(dict(seconds=elapsed, peakKiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
                          inputSha256=stamp, outputSha256=hashlib.sha256(array("q", answers)).hexdigest())))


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
        n, width = CASES[case]
        variants = ["deque" if case.startswith("argmin") else "before", "after"]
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
        report["cases"][case] = dict(n=n, width=width, order=order, runs=runs, medianMsKiB=medians)
        print(case, medians, flush=True)
    if args.output:
        args.output.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
