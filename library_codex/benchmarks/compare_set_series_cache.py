import argparse
import hashlib
import json
from pathlib import Path
import platform
import random
import statistics
import subprocess
import sys
from time import perf_counter

from library_codex.bitwise_convolution.SetFunction import SubsetConvolution
from library_codex.benchmarks.baselines.set_function_cache import SubsetConvolution as Baseline
from library_codex.benchmarks.experiments.set_series_cache import RightCached, PrefixCached


VARIANTS = {"baseline": Baseline, "current": SubsetConvolution, "right": RightCached, "prefix": PrefixCached}


def fixture(bits, kind):
    rng = random.Random(52026)
    size = 1 << bits
    series = [0] + [rng.randrange(998244353) for _ in range(size - 1)]
    if kind == "sparse":
        series = [0] * size
        for bit in range(bits):
            series[1 << bit] = bit + 1
    coefficients = [rng.randrange(998244353) for _ in range(bits + 1)]
    weights = [rng.randrange(998244353) for _ in range(size)]
    return series, coefficients, weights


def worker(args):
    import resource

    series, coefficients, weights = fixture(args.bits, args.kind)
    input_hash = hashlib.sha256(repr((series, coefficients, weights)).encode()).hexdigest()
    engine = VARIANTS[args.variant]()
    start = perf_counter()
    if args.operation == "compose":
        result = engine.compose_egf(series, coefficients)
    elif args.operation == "multiply":
        result = engine.multiply(series, weights)
    else:
        result = engine.transpose_compose_egf(series, weights)
    seconds = perf_counter() - start
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    print(json.dumps({"seconds": seconds, "peakRssKiB": rss, "inputSha256": input_hash,
                      "outputSha256": hashlib.sha256(repr(result).encode()).hexdigest()}))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--bits", type=int, default=18)
    parser.add_argument("--sizes", type=int, nargs="+", default=[8, 16, 18])
    parser.add_argument("--kind", choices=["dense", "sparse"], default="dense")
    parser.add_argument("--operation", choices=["compose", "project", "multiply"], default="compose")
    parser.add_argument("--repeat", type=int, default=3)
    parser.add_argument("--variant", choices=VARIANTS)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if args.variant:
        worker(args)
        return
    root = Path(__file__).resolve().parents[2]
    records = []
    for bits in args.sizes:
        for kind in ("dense", "sparse"):
            for operation in ("compose", "project", "multiply"):
                variants = ["baseline", "current", "right", "prefix"] if operation == "compose" else ["baseline", "current"]
                if operation == "project":
                    variants.append("right")
                expected = None
                for repeat in range(args.repeat):
                    for variant in variants if repeat % 2 == 0 else variants[::-1]:
                        command = [sys.executable, "-m", "library_codex.benchmarks.compare_set_series_cache", "--bits", str(bits),
                                   "--kind", kind, "--operation", operation, "--variant", variant]
                        run = subprocess.run(command, cwd=root, check=True, capture_output=True, text=True, timeout=240)
                        row = json.loads(run.stdout)
                        hashes = row["inputSha256"], row["outputSha256"]
                        if expected is not None and hashes != expected:
                            raise ValueError("paired input or result mismatch")
                        expected = hashes
                        row.update(bits=bits, kind=kind, operation=operation, variant=variant, repeat=repeat)
                        records.append(row)
                        print(bits, kind, operation, variant, round(row["seconds"], 4), flush=True)
    keys = sorted({(r["bits"], r["kind"], r["operation"], r["variant"]) for r in records})
    medians = []
    for bits, kind, operation, variant in keys:
        rows = [r for r in records if (r["bits"], r["kind"], r["operation"], r["variant"]) == (bits, kind, operation, variant)]
        medians.append(dict(bits=bits, kind=kind, operation=operation, variant=variant,
                            seconds=statistics.median(r["seconds"] for r in rows),
                            peakRssKiB=statistics.median(r["peakRssKiB"] for r in rows)))
    sources = [Path(__file__), root / "library_codex/benchmarks/experiments/set_series_cache.py",
               root / "library_codex/benchmarks/baselines/set_function_cache.py",
               root / "library_codex/bitwise_convolution/SetFunction.py"]
    report = {"python": sys.version, "platform": platform.platform(),
              "cpuInfo": Path("/proc/cpuinfo").read_text().split("model name", 1)[-1].splitlines()[0].strip(),
              "sourceRevision": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip(),
              "sourceHashes": {str(p.relative_to(root)): hashlib.sha256(p.read_bytes()).hexdigest() for p in sources},
              "timing": "fresh serial processes, no warmup; operation and JIT only; RSS includes fixture and input hashing; no CPU affinity",
              "records": records, "medians": medians}
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    else:
        print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
