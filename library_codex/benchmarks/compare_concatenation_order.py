import argparse
from datetime import datetime, timezone
from functools import cmp_to_key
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
from types import ModuleType


ROOT = Path(__file__).resolve().parents[2]
SOURCE = "library_codex/string_sequence/ConcatenationOrder.py"
SEED = 123003
CASES = ("short", "fixed", "prefix", "periodic", "empty", "skew", "ordered")
VARIANTS = ("direct", "cached", "concat_order")


def data(case):
    rng = Random(SEED)

    def word(length):
        return format(rng.getrandbits(4 * length), "0%dx" % length)

    if case == "fixed":
        return [word(8) for _ in range(80000)]
    if case == "ordered":
        return ["a" * 4000 + "b"] * 500 + ["b"] * 500
    if case == "prefix":
        return ["a" * 256 + word(rng.randint(1, 8)) for _ in range(12000)]
    if case == "periodic":
        return [rng.choice(("a", "ab", "aba", "abab", "b")) * rng.randint(1, 12)
                for _ in range(80000)]
    if case == "empty":
        return [word(rng.randint(1, 12)) if rng.randrange(4) == 0 else "" for _ in range(80000)]
    if case == "skew":
        parts = [word(rng.randint(1, 5)) for _ in range(49999)]
        parts.insert(25000, "8" * 200000 + "9")
        return parts
    return [word(rng.randint(1, 12)) for _ in range(80000)]


def direct(parts):
    def compare(i, j):
        a, b = parts[i], parts[j]
        ab, ba = a + b, b + a
        return (ab > ba) - (ab < ba)

    empty = []
    order = []
    for i, part in enumerate(parts):
        (order if part else empty).append(i)
    order.sort(key=cmp_to_key(compare))
    return empty + order if empty else order


def cached_group(parts, group, reverse):
    width = 2 * max(len(parts[i]) for i in group)
    cache = {}

    def key(i):
        a = parts[i]
        value = cache.get(a)
        if value is None:
            value = (a * ((width - 1) // len(a) + 1))[:width]
            if len(cache) < 256:
                cache[a] = value
        return value

    group.sort(key=key, reverse=reverse)


def worker(case, variant):
    import resource

    module = ModuleType("ConcatenationOrder")
    exec(compile(sys.stdin.buffer.read(), SOURCE, "exec"), module.__dict__)
    if variant == "cached":
        module._sort_group = cached_group
    solve = direct if variant == "direct" else module.concat_order
    parts = data(case)
    gc.collect()
    start = perf_counter()
    result = solve(parts)
    elapsed = perf_counter() - start
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    print(json.dumps(dict(ms=elapsed * 1000, peakKiB=peak, n=len(parts),
                          totalLength=sum(map(len, parts)), maxLength=max(map(len, parts)),
                          empty=parts.count(""), inputSha256=sha256(repr(parts).encode()).hexdigest(),
                          outputSha256=sha256(repr(result).encode()).hexdigest())))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--repeat", type=int, default=5)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--worker", choices=CASES)
    parser.add_argument("--variant", choices=VARIANTS)
    args = parser.parse_args()
    if args.worker:
        return worker(args.worker, args.variant)
    if args.repeat < 1:
        parser.error("--repeat must be positive")
    source = (ROOT / SOURCE).read_bytes()
    cpu = next((line.split(":", 1)[1].strip() for line in Path("/proc/cpuinfo").read_text().splitlines()
                if line.startswith("model name")), platform.machine())
    report = dict(measuredAt=datetime.now(timezone.utc).isoformat(), runtime=sys.version,
                  platform=platform.platform(), cpu=cpu, seed=SEED, repeat=args.repeat,
                  command=[sys.executable, *sys.argv], source=SOURCE,
                  sourceSha256=sha256(source).hexdigest(),
                  scriptSha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                  timing="Serial fresh processes; includes JIT and index list, excludes source loading, input generation and checksums. RSS includes inputs and answers.",
                  cases={})
    rng = Random(SEED)
    for case in CASES:
        runs = {v: [] for v in VARIANTS}
        order = []
        for _ in range(args.repeat):
            for variant in rng.sample(VARIANTS, len(VARIANTS)):
                cmd = [sys.executable, __file__, "--worker", case, "--variant", variant]
                run = json.loads(subprocess.check_output(cmd, input=source, timeout=60))
                runs[variant].append(run)
                order.append(variant)
        for key in ("inputSha256", "outputSha256"):
            if len({run[key] for rows in runs.values() for run in rows}) != 1:
                raise AssertionError((case, key))
        summary = {v: dict(medianMs=round(median(r["ms"] for r in rows), 4),
                           maxKiB=max(r["peakKiB"] for r in rows)) for v, rows in runs.items()}
        report["cases"][case] = dict(order=order, runs=runs, summary=summary)
        print(case, summary, flush=True)
    if args.output:
        args.output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
