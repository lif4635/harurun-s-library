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
BASE = "e35bfae213dc21705f947494b7ffbf0a8ca4d86a"
SEED = 122102
CASES = {"small": 64, "path": 100000, "star": 100000, "zero": 100000, "weighted": 100000, "signed": 100000}


def digest(s):
    return hashlib.sha256(s.encode()).hexdigest()


def sources(revision, module):
    path = "library_codex/tree/" + module + ".py"
    code = ((ROOT / path).read_text(encoding="utf-8") if revision == "working" else
            subprocess.check_output(["git", "show", revision + ":" + path], cwd=ROOT, text=True, encoding="utf-8"))
    return {module: code}


def make_tree(case):
    rng = random.Random(SEED)
    tree = [[] for _ in range(CASES[case])]
    for v in range(1, len(tree)):
        if case in ("path", "star"):
            u = v - 1 if case == "path" else 0
            tree[u].append(v)
            tree[v].append(u)
        else:
            u = rng.randrange(v)
            w = rng.randrange(-50 if case == "signed" else 0, 51)
            if case == "zero":
                w = 0
            tree[u].append((v, w))
            tree[v].append((u, w))
    return tree


def via_rerooting(module, tree):
    def put_edge(x, source, target, w):
        return x[0] + (1 if w is None else w), x[1]

    def put_vertex(x, v):
        return max(x, (0, -v))

    answer = module.rerooting_dp(tree, max, (-1, 0), put_edge, put_vertex)
    return [x[0] for x in answer], [-x[1] for x in answer]


def worker(case, variant):
    import resource

    name, code = next(iter(json.load(sys.stdin).items()))
    module = types.ModuleType(name)
    exec(compile(code, name + ".py", "exec"), module.__dict__)
    tree = make_tree(case)
    gc.collect()
    start = time.perf_counter()
    result = via_rerooting(module, tree) if variant == "rerooting" else module.tree_farthest(tree)
    elapsed = time.perf_counter() - start
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    print(json.dumps(dict(seconds=elapsed, peakKiB=peak, count=len(result[0]),
                          inputSha256=digest(repr(tree)), outputSha256=digest(repr(result)))))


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
    versions = {"rerooting": sources(BASE, "Rerooting"), "farthest": sources(args.revision, "TreeDiameter")}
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
        variants = list(versions)
        runs = {v: [] for v in variants}
        order = []
        for _ in range(args.repeat):
            rng.shuffle(variants)
            for v in variants:
                source = versions[v]
                data = subprocess.check_output([sys.executable, __file__, "--worker", case, v],
                                               cwd=ROOT, text=True, input=json.dumps(source), timeout=90)
                runs[v].append(json.loads(data))
                order.append(v)
        for key in ("inputSha256", "outputSha256", "count"):
            assert len({row[key] for rows in runs.values() for row in rows}) == 1
        medians = {v: [round(statistics.median(r["seconds"] for r in rows)*1000, 3),
                       statistics.median(r["peakKiB"] for r in rows)] for v, rows in runs.items()}
        report["cases"][case] = dict(n=CASES[case], order=order, runs=runs, medianMsKiB=medians)
        print(case, medians, flush=True)
    if args.output:
        args.output.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
