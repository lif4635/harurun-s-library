import argparse
from array import array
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
SOURCE = "library_codex/ordered_set/FastSet.py"
BASELINE = "a9755634385b193264255abfe6e4c9de2fcb2424"
CASES = ("full", "list", "duplicates", "sparse", "bits_empty", "bits_full", "bits_sparse", "bits_random", "bits_str", "mixed")
SEED = 121818


def digest(data):
    return hashlib.sha256(data).hexdigest()


def worker(case):
    import resource

    source, variant = json.load(sys.stdin)
    mod = types.ModuleType("fast_set")
    exec(compile(source, SOURCE, "exec"), mod.__dict__)
    cls = mod.FastSet
    rng = random.Random(SEED)
    n = 1000000
    binary = case.startswith("bits") or case == "mixed"
    if binary:
        if case == "bits_empty":
            values = b"0" * n
        elif case == "bits_full":
            values = b"1" * n
        else:
            limit = 128 if case == "bits_sparse" else 2
            values = bytes(48 + (rng.randrange(limit) == 0) for _ in range(n))
        raw = values
        if case == "bits_str":
            values = values.decode()
    elif case == "full":
        values = range(n)
        raw = repr(values).encode()
    else:
        limit = 32 if case == "duplicates" else n
        values = [rng.randrange(limit) for _ in range(512 if case == "sparse" else n)]
        raw = array("I", values).tobytes()
    queries = [rng.randrange(n) for _ in range(200000)] if case == "mixed" else []
    input_hash = digest(raw + array("I", queries).tobytes())
    del raw
    one = "1" if case == "bits_str" else 49
    start = time.perf_counter()
    if not binary:
        tree = cls(n, values)
    elif variant == "before":
        tree = cls(n, (i for i, value in enumerate(values) if value == one))
    else:
        tree = cls.from_bits(values)
    checksum = 0
    for i, value in enumerate(queries):
        if i % 4 == 0:
            tree.add(value)
        elif i % 4 == 1:
            tree.discard(value)
        elif i % 4 == 2:
            checksum += tree.next(value)
        else:
            checksum += tree.prev(value)
    elapsed = time.perf_counter() - start
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    print(json.dumps(dict(seconds=elapsed, peakRssKiB=peak, inputSha256=input_hash,
                          outputSha256=digest(repr((len(tree), tree.level, checksum)).encode()))))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--case", choices=CASES)
    parser.add_argument("--repeat", type=int, default=5)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if args.case:
        worker(args.case)
        return
    before = subprocess.check_output(["git", "show", BASELINE + ":" + SOURCE], cwd=ROOT, text=True, encoding="utf-8")
    current = (ROOT / SOURCE).read_text(encoding="utf-8")
    simple = current[:current.index("        if count == len(bits):")] + "        result = cls(len(bits))\n" + current[current.index("        leaf = result.level[0]"):]
    sources = {"before": before, "bulk": current, "always_pack": simple}
    report = {"baseline": BASELINE, "python": sys.version, "platform": platform.platform(),
              "cpu": next(line.split(":", 1)[1].strip() for line in Path("/proc/cpuinfo").read_text().splitlines() if line.startswith("model name")),
              "affinity": subprocess.check_output(["taskset", "-pc", str(os.getpid())], text=True).strip(),
              "command": [sys.executable, *sys.argv], "benchmarkSha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              "sources": sources, "seed": SEED,
              "timing": "Build + mixed operations with JIT, excluding input, startup and output digest. Process peak includes input preparation.", "cases": {}}
    rng = random.Random(SEED)
    for case in CASES:
        names = ("before", "bulk", "always_pack") if case in ("bits_empty", "bits_full", "bits_sparse") else ("before", "bulk")
        runs = {v: [] for v in names}
        order = []
        for _ in range(args.repeat):
            variants = list(names)
            rng.shuffle(variants)
            for variant in variants:
                row = json.loads(subprocess.check_output([sys.executable, __file__, "--case", case],
                                                        input=json.dumps([sources[variant], variant]), cwd=ROOT, text=True, timeout=120))
                runs[variant].append(row)
                order.append(variant)
        for key in ("inputSha256", "outputSha256"):
            assert len({row[key] for rows in runs.values() for row in rows}) == 1
        medians = {v: {key: statistics.median(row[key] for row in rows) for key in ("seconds", "peakRssKiB")} for v, rows in runs.items()}
        report["cases"][case] = {"runs": runs, "order": order, "medians": medians}
        print(case, json.dumps(medians), flush=True)
    if args.output:
        args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
