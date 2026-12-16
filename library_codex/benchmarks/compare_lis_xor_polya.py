import argparse
from array import array
import gc
from math import gcd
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
BASE = "871a285e1cd91447a53bc602bb8e088464048fe3"
SEED = 261217
CASES = {
    "lis": (300000, 1, ("random", "sorted", "restore", "duplicates"), ("old", "new")),
    "weighted": (120000, 1, ("positive", "signed", "duplicates"), ("segtree", "bit", "new")),
    "xor": (32, 10000, ("plain", "masked"), ("binary", "new")),
    "necklace": (360360, 3, ("rotations", "flips"), ("gcd", "new")),
    "polya": (720, 1600, ("rotations",), ("direct", "new")),
}
MODULES = {
    "lis": "algorithm/SequenceAlgorithms",
    "weighted": "optimization/WeightedLIS",
    "segtree": "segment_tree/SegTree",
    "xor": "linear_algebra/XorBasis",
    "necklace": "combinatorics/Polya",
    "polya": "combinatorics/Polya",
}


def digest(text):
    return hashlib.sha256(text.encode()).hexdigest()


def source(path, revision):
    if revision == "working":
        return (ROOT / path).read_text(encoding="utf-8")
    return subprocess.check_output(["git", "show", revision + ":" + path], cwd=ROOT, text=True, encoding="utf-8")


def weighted_ref(a, weights, segment):
    ranks = {x: i for i, x in enumerate(sorted(set(a)), 1)}
    n = len(ranks)
    if segment:
        tree = segment(max, 0, [0] * n)
        for x, w in zip(a, weights):
            if w > 0:
                j = ranks[x] - 1
                tree.add(j, tree.prod(0, j) + w)
        return tree.all_prod()
    tree = [0] * (n + 1)
    for x, w in zip(a, weights):
        if w <= 0:
            continue
        i = ranks[x]
        j = i - 1
        best = 0
        while j:
            if tree[j] > best:
                best = tree[j]
            j &= j - 1
        score = best + w
        while i <= n:
            if score > tree[i]:
                tree[i] = score
            i += i & -i
    return max(tree)


def xor_search(basis, value, mask):
    shift = basis.minimum(mask) if mask else 0
    l = 0
    r = 1 << len(basis)
    while l < r:
        mid = (l + r) >> 1
        if basis.kth_smallest(mid) ^ shift < value:
            l = mid + 1
        else:
            r = mid
    return -1 if l == 1 << len(basis) else basis.kth_smallest(l) ^ shift


def direct_necklace(n, colors, flip, mod):
    order = n * (1 + flip)
    m = mod * order
    total = sum(pow(colors, gcd(n, i), m) for i in range(n))
    if flip:
        if n & 1:
            total += n * pow(colors, n // 2 + 1, m)
        else:
            total += n // 2 * (1 + colors) * pow(colors, n // 2, m)
    return total % m // order


def worker(kind, family, variant):
    import resource

    module = types.ModuleType("bench")
    exec(compile(sys.stdin.read(), "bench.py", "exec"), module.__dict__)
    n, q = CASES[kind][:2]
    rng = random.Random(SEED)
    if kind in ("lis", "weighted"):
        a = list(range(n))
        if family == "duplicates":
            a = [rng.randrange(64) for _ in range(n)]
        elif family != "sorted":
            rng.shuffle(a)
        weights = []
        if kind == "weighted":
            low = -100 if family == "signed" else 1
            weights = [rng.randint(low, 100) for _ in range(n)]
        inputs = hashlib.sha256(array("i", a).tobytes() + array("i", weights).tobytes()).hexdigest()
    elif kind == "xor":
        rows = [(1 << (i + 15)) | rng.getrandbits(15) for i in range(n)]
        queries = [(rng.getrandbits(n + 15), rng.getrandbits(n + 15) if family == "masked" else 0)
                   for _ in range(q)]
        inputs = digest(repr((rows, queries)))
    else:
        colors = [rng.randint(1, 1000) for _ in range(q)]
        flip = family == "flips"
        mod = 998244353
        inputs = digest(repr((n, colors, flip, mod)))
    gc.collect()
    start = time.perf_counter()
    if kind == "lis":
        out = module.lis(a, family != "duplicates", family == "restore")
    elif kind == "weighted":
        if variant == "new":
            out = module.weighted_lis(a, weights)
        else:
            out = weighted_ref(a, weights, getattr(module, "SegTree", None))
    elif kind == "xor":
        basis = module.XorBasis(rows)
        if variant == "new":
            out = [basis.lower_bound(v, mask) for v, mask in queries]
        else:
            out = [xor_search(basis, v, mask) for v, mask in queries]
    elif kind == "necklace":
        fn = module.necklace if variant == "new" else direct_necklace
        out = [fn(n, c, flip, mod) for c in colors]
    else:
        if variant == "new":
            group = module.Polya((list(range(i, n)) + list(range(i)) for i in range(n)))
            out = [group.count(c, mod) for c in colors]
        else:
            counts = [gcd(i, n) for i in range(n)]
            out = [sum(pow(c, x, n * mod) for x in counts) % (n * mod) // n for c in colors]
    elapsed = time.perf_counter() - start
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    print(json.dumps({"seconds": elapsed, "peakKiB": peak, "inputSha256": inputs,
                      "outputSha256": digest(repr(out))}))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--revision", default="working")
    parser.add_argument("--repeat", type=int, default=5)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--worker", nargs=3)
    args = parser.parse_args()
    if args.worker:
        worker(*args.worker)
        return
    if args.repeat < 1:
        parser.error("repeat must be positive")
    sources = {}
    for kind, (_, _, _, variants) in CASES.items():
        for variant in variants:
            rev = BASE if variant != "new" else args.revision
            path = MODULES["segtree" if variant == "segtree" else kind]
            code = source("library_codex/" + path + ".py", rev) if variant not in ("bit", "direct", "gcd") else ""
            sources[kind + ":" + variant] = code
    report = {
        "baseline": BASE, "revision": args.revision, "command": [sys.executable, *sys.argv],
        "python": sys.version, "platform": platform.platform(), "seed": SEED,
        "affinity": subprocess.check_output(["taskset", "-pc", str(os.getpid())], text=True).strip(),
        "cpu": next(x.split(":", 1)[1].strip() for x in Path("/proc/cpuinfo").read_text().splitlines() if x.startswith("model name")),
        "scriptSha256": digest(Path(__file__).read_text(encoding="utf-8")), "sources": sources,
        "sha256": {name: digest(src) for name, src in sources.items()},
        "timing": "Fresh processes, serial. Peak RSS includes inputs, outputs and JIT.",
        "cases": {},
    }
    rng = random.Random(SEED)
    for kind, (n, q, families, variants) in CASES.items():
        for family in families:
            case = kind + "_" + family
            runs = {v: [] for v in variants}
            order = []
            for _ in range(args.repeat):
                for v in rng.sample(variants, len(variants)):
                    code = sources[kind + ":" + v]
                    data = subprocess.check_output([sys.executable, __file__, "--worker", kind, family, v],
                                                   cwd=ROOT, text=True, input=code, timeout=90)
                    runs[v].append(json.loads(data))
                    order.append(v)
            for key in ("inputSha256", "outputSha256"):
                if len({row[key] for rows in runs.values() for row in rows}) != 1:
                    raise ValueError(case + ": " + key + " mismatch")
            medians = {v: {key: statistics.median(r[key] for r in rows)
                           for key in rows[0] if not key.endswith("Sha256")} for v, rows in runs.items()}
            report["cases"][case] = {"n": n, "q": q, "order": order, "runs": runs, "medians": medians}
            print(case, medians, flush=True)
    if args.output:
        args.output.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
