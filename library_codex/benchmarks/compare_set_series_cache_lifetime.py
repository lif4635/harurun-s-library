import argparse
import hashlib
import json
from pathlib import Path
import platform
import statistics
import subprocess
import sys
from time import perf_counter
from types import ModuleType

from library_codex.benchmarks.compare_set_series_cache import fixture


ROOT = Path(__file__).resolve().parents[2]
REVISION = "64b05dd886432ca7f826ccb29254258e925da267"
SOURCE = "library_codex/bitwise_convolution/SetFunction.py"
VARIANTS = ("retain", "clear", "consume")


def load_engine(variant):
    source = subprocess.check_output(["git", "show", REVISION + ":" + SOURCE], cwd=ROOT, text=True)
    if variant == "clear":
        old = "            for stage in range(stages):\n                half = 1 << stage\n"
        new = "            for stage in range(stages):\n                if stage == bits - 1:\n                    cache.clear()\n                half = 1 << stage\n"
    elif variant == "consume":
        old = "                    cache if stage < bits - 1 else None,\n                )\n"
        new = old + "                if degree == 0:\n                    cache.pop(half, None)\n"
    elif variant != "retain":
        raise ValueError("unknown variant")
    if variant != "retain":
        if source.count(old) != 1:
            raise ValueError("baseline no longer matches the intended experiment")
        source = source.replace(old, new)
    module = ModuleType("set_series_cache_" + variant)
    exec(compile(source, module.__name__, "exec"), module.__dict__)
    return module.SubsetConvolution, hashlib.sha256(source.encode()).hexdigest()


def worker(args):
    import resource

    cls, source_hash = load_engine(args.variant)
    series, coefficients, weights = fixture(args.bits, args.kind)
    input_hash = hashlib.sha256(repr((series, coefficients, weights)).encode()).hexdigest()
    engine = cls()
    start = perf_counter()
    result = engine.compose_egf(series, coefficients)
    seconds = perf_counter() - start
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    print(json.dumps(dict(seconds=seconds, peakRssKiB=rss, sourceSha256=source_hash,
                          inputSha256=input_hash, outputSha256=hashlib.sha256(repr(result).encode()).hexdigest())))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--sizes", type=int, nargs="+", default=[8, 18, 20])
    parser.add_argument("--repeat", type=int, default=3)
    parser.add_argument("--bits", type=int, default=20)
    parser.add_argument("--kind", choices=["dense", "sparse"], default="dense")
    parser.add_argument("--variant", choices=VARIANTS)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if args.variant:
        worker(args)
        return
    records = []
    for bits in args.sizes:
        for kind in ("dense", "sparse"):
            expected = None
            for repeat in range(args.repeat):
                for variant in VARIANTS if repeat % 2 == 0 else VARIANTS[::-1]:
                    run = subprocess.run([sys.executable, "-m", "library_codex.benchmarks.compare_set_series_cache_lifetime",
                                          "--bits", str(bits), "--kind", kind, "--variant", variant],
                                         cwd=ROOT, capture_output=True, text=True, check=True, timeout=240)
                    row = json.loads(run.stdout)
                    hashes = row["inputSha256"], row["outputSha256"]
                    if expected is not None and hashes != expected:
                        raise ValueError("paired input or output mismatch")
                    expected = hashes
                    row.update(bits=bits, kind=kind, variant=variant, repeat=repeat)
                    records.append(row)
                    print(bits, kind, variant, round(row["seconds"], 4), row["peakRssKiB"], flush=True)
    medians = []
    for bits, kind, variant in sorted({(r["bits"], r["kind"], r["variant"]) for r in records}):
        rows = [r for r in records if (r["bits"], r["kind"], r["variant"]) == (bits, kind, variant)]
        medians.append(dict(bits=bits, kind=kind, variant=variant,
                            seconds=statistics.median(r["seconds"] for r in rows),
                            peakRssKiB=statistics.median(r["peakRssKiB"] for r in rows)))
    sources = [Path(__file__), ROOT / "library_codex/benchmarks/compare_set_series_cache.py"]
    report = dict(baselineRevision=REVISION, python=sys.version, platform=platform.platform(),
                  cpuInfo=Path("/proc/cpuinfo").read_text().split("model name", 1)[-1].splitlines()[0].strip(),
                  protocol="Fresh serial processes, alternating order, no warmup or explicit GC; operation and JIT only; RSS includes fixture and input hash; no CPU affinity",
                  sourceHashes={str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest() for p in sources},
                  records=records, medians=medians)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    else:
        print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
