import argparse
from array import array
import gc
import hashlib
import json
import os
from pathlib import Path
import platform
import random
import statistics
import subprocess
import sys
import time
import types


ROOT = Path(__file__).resolve().parents[2]
BASE = "71e6478cd035ff7a14a520cfdc7f1667bcf4e983"
SEED = 241217
N = 200000
Q = 250000
LIMIT = 1 << 20


def digest(text):
    return hashlib.sha256(text.encode()).hexdigest()


def source(path, revision):
    if revision == "working":
        return (ROOT / path).read_text(encoding="utf-8")
    return subprocess.check_output(["git", "show", revision + ":" + path], cwd=ROOT, text=True, encoding="utf-8")


def queries(case):
    rng = random.Random(SEED)
    values = [rng.getrandbits(20) for _ in range(N)]
    positions = [rng.randrange(N + 1) for _ in range(Q)]
    if case == "uniform":
        thresholds = [rng.getrandbits(20) for _ in positions]
    elif case == "rare":
        thresholds = [LIMIT - 1 - rng.getrandbits(8) for _ in positions]
    elif case == "miss":
        thresholds = [LIMIT] * Q
    else:
        thresholds = [1 + rng.getrandbits(8) for _ in positions]
    return values, positions, thresholds


def segment_queries(tree, positions, thresholds, smaller):
    out = []
    for i in range(Q):
        p = positions[i]
        x = thresholds[i]
        ok = (lambda v: v >= x) if smaller else (lambda v: v < x)
        if i & 1:
            r = tree.min_left(p, ok)
            out.append(r - 1 if r else N)
        else:
            out.append(tree.max_right(p, ok))
    return out


def block_queries(tree, positions, thresholds, smaller):
    out = []
    for i in range(Q):
        p = positions[i]
        x = thresholds[i]
        out.append(tree.prev(p, x, smaller) if i & 1 else tree.next(p, x, smaller))
    return out


def worker(case, variant):
    import resource

    module = types.ModuleType(variant)
    exec(compile(sys.stdin.read(), variant + ".py", "exec"), module.__dict__)
    values, positions, thresholds = queries(case)
    inputs = hashlib.sha256()
    for seq in (values, positions, thresholds):
        inputs.update(array("i", seq).tobytes())
    smaller = case == "strict_lt"
    is_seg = variant == "segtree"
    if not is_seg:
        module._SHIFT = int(variant).bit_length() - 1
        module._BLOCK = int(variant)
        module._MASK = module._BLOCK - 1
    gc.collect()
    start = time.perf_counter()
    if is_seg:
        tree = module.SegTree(min, LIMIT, values) if smaller else module.SegTree(max, -1, values)
    else:
        tree = module.StaticThresholdSearch(values, smaller)
    built = time.perf_counter()
    run = segment_queries if is_seg else block_queries
    out = run(tree, positions, thresholds, smaller)
    end = time.perf_counter()
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    print(json.dumps({"build": built - start, "queries": end - built, "seconds": end - start,
                      "peakKiB": peak, "inputSha256": inputs.hexdigest(),
                      "outputSha256": hashlib.sha256(array("i", out).tobytes()).hexdigest()}))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--revision", default="working")
    parser.add_argument("--repeat", type=int, default=5)
    parser.add_argument("--blocks", type=int, nargs="+", default=[8, 16, 32, 64])
    parser.add_argument("--output", type=Path)
    parser.add_argument("--worker", nargs=2)
    args = parser.parse_args()
    if args.worker:
        worker(*args.worker)
        return
    if args.repeat < 1 or any(b < 1 or b & (b - 1) for b in args.blocks):
        parser.error("repeat must be positive and blocks must be powers of two")
    sources = {"segtree": source("library_codex/segment_tree/SegTree.py", BASE),
               "static": source("library_codex/range_query/StaticThresholdSearch.py", args.revision)}
    report = {
        "baseline": BASE, "revision": args.revision, "command": [sys.executable, *sys.argv],
        "python": sys.version, "platform": platform.platform(), "seed": SEED, "n": N, "q": Q,
        "affinity": subprocess.check_output(["taskset", "-pc", str(os.getpid())], text=True).strip(),
        "cpu": next(x.split(":", 1)[1].strip() for x in Path("/proc/cpuinfo").read_text().splitlines() if x.startswith("model name")),
        "scriptSha256": digest(Path(__file__).read_text(encoding="utf-8")), "sources": sources,
        "sha256": {name: digest(src) for name, src in sources.items()},
        "timing": "Fresh processes, serial. Build + alternating next/prev. Peak RSS includes input, output and JIT.",
        "cases": {},
    }
    rng = random.Random(SEED)
    for case in ("uniform", "rare", "miss", "strict_lt"):
        variants = ["segtree", *map(str, args.blocks)]
        runs = {v: [] for v in variants}
        order = []
        for _ in range(args.repeat):
            rng.shuffle(variants)
            for v in variants:
                code = sources["segtree" if v == "segtree" else "static"]
                data = subprocess.check_output([sys.executable, __file__, "--worker", case, v],
                                               cwd=ROOT, text=True, input=code, timeout=90)
                runs[v].append(json.loads(data))
                order.append(v)
        for key in ("inputSha256", "outputSha256"):
            assert len({row[key] for rows in runs.values() for row in rows}) == 1
        medians = {v: {key: statistics.median(r[key] for r in rows)
                       for key in ("build", "queries", "seconds", "peakKiB")} for v, rows in runs.items()}
        report["cases"][case] = {"order": order, "runs": runs, "medians": medians}
        print(case, medians, flush=True)
    if args.output:
        args.output.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
