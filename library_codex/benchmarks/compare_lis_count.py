import argparse
import gc
import hashlib
import inspect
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
SEED = 122301
MOD = 998244353
CASES = {
    "permutation": (200000, True, MOD),
    "small_keys": (200000, True, MOD),
    "wide": (200000, False, MOD),
    "equal": (200000, True, MOD),
    "ascending": (200000, True, MOD),
    "paired": (200000, True, MOD),
    "exact": (20000, True, None),
    "tiny": (32, True, None),
}


def digest(s):
    return hashlib.sha256(s.encode()).hexdigest()


def sources(revision):
    path = "library_codex/algorithm/SequenceAlgorithms.py"
    if revision == "working":
        return (ROOT / path).read_text(encoding="utf-8")
    return subprocess.check_output(["git", "show", revision + ":" + path], cwd=ROOT, text=True, encoding="utf-8")


def fenwick(values, strict, mod):
    ranks = {x: i for i, x in enumerate(sorted(set(values)), 1)}
    m = len(ranks)
    length = [0] * (m + 1)
    count = [0] * (m + 1)
    best, ways = 0, 1
    for x in values:
        p = ranks[x]
        i = p - strict
        k, c = 0, 1
        while i:
            if length[i] > k:
                k, c = length[i], count[i]
            elif length[i] == k:
                c += count[i]
            i &= i - 1
        k += 1
        if mod is not None:
            c %= mod
        if k > best:
            best, ways = k, c
        elif k == best:
            ways += c
        i = p
        while i <= m:
            if length[i] < k:
                length[i], count[i] = k, c
            elif length[i] == k:
                count[i] += c
                if mod is not None and count[i] >= mod:
                    count[i] -= mod
            i += i & -i
    return best, ways if mod is None else ways % mod


def flat(values, strict=True, mod=None):
    """最長増加部分列の長さと、それを作る添字列の個数を返す。"""
    if mod is not None and (not isinstance(mod, int) or mod <= 0):
        raise ValueError("mod must be a positive integer")
    if mod == 1:
        return _lis_scan(values, strict, None), 0
    if not isinstance(values, (list, tuple, range)):
        values = list(values)
    n = len(values)
    lengths = [0] * n
    size = _lis_scan(values, strict, lengths)
    if size == n:
        return size, 1
    if size == 1:
        return 1, n if mod is None else n % mod

    ends = [0] * (size + 1)
    for k in lengths:
        ends[k] += 1
    offset = 0
    for k in range(1, size + 1):
        ends[k], offset = offset, offset + ends[k]
    order = [0] * n
    for i, k in enumerate(lengths):
        order[ends[k]] = i
        ends[k] += 1

    prev = [1] * ends[1]
    for k in range(2, size + 1):
        start, mid = ends[k - 2], ends[k - 1]
        left = right = start
        total = 0
        curr = []
        for j in range(mid, ends[k]):
            i = order[j]
            x = values[i]
            while right < mid and order[right] < i:
                total += prev[right - start]
                right += 1
            while (not values[order[left]] < x if strict else x < values[order[left]]):
                total -= prev[left - start]
                left += 1
            curr.append(total if mod is None else total % mod)
        prev = curr
    count = sum(prev)
    return size, count if mod is None else count % mod


def inputs(case, n):
    rng = random.Random(SEED)
    if case == "equal":
        return [7] * n
    if case == "ascending":
        return list(range(n))
    if case == "paired":
        return [i ^ 1 for i in range(n)]
    if case in ("small_keys", "wide"):
        return [rng.randrange(16) for _ in range(n)]
    values = list(range(n))
    rng.shuffle(values)
    return values


def worker(case, variant):
    import resource

    module = types.ModuleType(variant)
    exec(compile(json.load(sys.stdin), variant + ".py", "exec"), module.__dict__)
    n, strict, mod = CASES[case]
    values = inputs(case, n)
    stamp = digest(repr((values, strict, mod)))
    gc.collect()
    start_time = time.perf_counter()
    result = module.lis_count(values, strict, mod)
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
    code = sources(args.revision)
    versions = {
        "fenwick": inspect.getsource(fenwick).replace("def fenwick(", "def lis_count("),
        "flat": code[:code.index("def lis_count(")] + inspect.getsource(flat).replace("def flat(", "def lis_count("),
        "linked": code,
    }
    report = {
        "revision": args.revision, "command": [sys.executable, *sys.argv],
        "seed": SEED, "python": sys.version, "platform": platform.platform(),
        "cpu": next(x.split(":", 1)[1].strip() for x in Path("/proc/cpuinfo").read_text().splitlines() if x.startswith("model name")),
        "scriptSha256": digest(Path(__file__).read_text(encoding="utf-8")),
        "sources": versions,
        "sha256": {k: digest(src) for k, src in versions.items()},
        "cases": {},
    }
    rng = random.Random(SEED)
    for case in args.cases:
        n, strict, mod = CASES[case]
        variants = list(versions)
        runs = {v: [] for v in variants}
        order = []
        for _ in range(args.repeat):
            rng.shuffle(variants)
            for v in variants:
                data = subprocess.check_output([sys.executable, __file__, "--worker", case, v],
                                               cwd=ROOT, text=True, input=json.dumps(versions[v]), timeout=90)
                runs[v].append(json.loads(data))
                order.append(v)
        for key in ("inputSha256", "outputSha256"):
            assert len({row[key] for rows in runs.values() for row in rows}) == 1
        medians = {v: [round(statistics.median(r["seconds"] for r in rows)*1000, 3),
                       statistics.median(r["peakKiB"] for r in rows)] for v, rows in runs.items()}
        report["cases"][case] = dict(n=n, strict=strict, mod=mod, order=order, runs=runs, medianMsKiB=medians)
        print(case, medians, flush=True)
    if args.output:
        args.output.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
