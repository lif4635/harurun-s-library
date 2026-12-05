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
from types import ModuleType


ROOT = Path(__file__).resolve().parents[2]
REVISION = "f845a950e772420447f92c577fa92ef1e353d1f4"
SOURCE = "library_codex/number_theory/MultiplicativeFunctions.py"
sys.path.insert(0, str(ROOT))


def load_variant(variant):
    name = variant
    if variant in ("selected_direct", "selected_split"):
        variant = "selected"
    source = subprocess.check_output(["git", "show", REVISION + ":" + SOURCE], cwd=ROOT, text=True)
    if variant in ("direct", "float"):
        old = "upper = upper if upper <= square else size - n // upper"
        if source.count(old) != 2:
            raise ValueError("unexpected baseline")
        source = source.replace(old, "upper = upper if upper <= square else size - z * x")
    if variant == "float":
        start = source.index("def dirichlet_multiply(")
        end = source.index("def enumerate_multiplicative_function(")
        section = source[start:end]
        section = section.replace("size - n // value", "size - _small_quotient(n, value)")
        section = section.replace("upper = value // x", "upper = _small_quotient(value, x)")
        source = source[:start] + section + source[end:]
    elif variant in ("prefix", "prefix_batch", "selected"):
        replacements = [
            ("        total = 0\n        for y in range(2, stop + 1):", "        for y in range(2, stop + 1):"),
            ("            total += weight\n", ""),
            ("                total %= mod\n        c[size - x + 1] -= total",
             "        total = ax * (b[stop] - b[1]) + bx * (a[stop] - a[1])\n        if mod is not None:\n            total %= mod\n        c[size - x + 1] -= total"),
            ("        weight_sum = 0\n", ""),
            ("            weight_sum += weight\n", ""),
            ("                weight_sum %= mod\n        delta[size - i + 1] -= weight_sum",
             "        weight_sum = ax * (b[stop] - b[1]) + bx * (a[stop] - a[1])\n        if mod is not None:\n            weight_sum %= mod\n        delta[size - i + 1] -= weight_sum"),
        ]
        for old, new in replacements:
            if source.count(old) != 1:
                raise ValueError("unexpected prefix baseline")
            source = source.replace(old, new)
    elif variant == "batched":
        replacements = [
            ("                c[target] %= mod\n                total %= mod",
             "                c[target] %= mod\n                if y & 3 == 0:\n                    total %= mod"),
            ("        c[size - x + 1] -= total",
             "        if mod is not None:\n            total %= mod\n        c[size - x + 1] -= total"),
            ("            if mod is not None:\n                total %= mod\n        c[size - z] = total",
             "            if mod is not None and x & 3 == 0:\n                total %= mod\n        c[size - z] = total if mod is None else total % mod"),
            ("                if mod is not None:\n                    total %= mod\n        b[i] = total",
             "                if mod is not None and x & 3 == 0:\n                    total %= mod\n        if mod is not None:\n            total %= mod\n        b[i] = total"),
            ("                delta[target] %= mod\n                weight_sum %= mod",
             "                delta[target] %= mod\n                if y & 3 == 0:\n                    weight_sum %= mod"),
            ("        delta[size - i + 1] -= weight_sum",
             "        if mod is not None:\n            weight_sum %= mod\n        delta[size - i + 1] -= weight_sum"),
        ]
        for old, new in replacements:
            if source.count(old) != 1:
                raise ValueError("unexpected reduction baseline")
            source = source.replace(old, new)
    elif variant not in ("baseline", "direct"):
        raise ValueError("unknown variant")
    if variant in ("prefix_batch", "selected"):
        replacements = [
            ("            if mod is not None:\n                total %= mod\n        c[size - z] = total",
             "            if mod is not None and x & 3 == 0:\n                total %= mod\n        c[size - z] = total if mod is None else total % mod"),
            ("                if mod is not None:\n                    total %= mod\n        b[i] = total",
             "                if mod is not None and x & 3 == 0:\n                    total %= mod\n        if mod is not None:\n            total %= mod\n        b[i] = total"),
        ]
        if variant == "selected":
            replacements = replacements[1:]
        for old, new in replacements:
            if source.count(old) != 1:
                raise ValueError("unexpected combined baseline")
            source = source.replace(old, new)
    if name == "selected_direct":
        start = source.index("def dirichlet_divide(")
        end = source.index("def enumerate_multiplicative_function(")
        section = source[start:end]
        old = "upper = upper if upper <= square else size - n // upper"
        if section.count(old) != 1:
            raise ValueError("unexpected selected baseline")
        section = section.replace(old, "upper = upper if upper <= square else size - z * x")
        source = source[:start] + section + source[end:]
    if name == "selected_split":
        for level, sign, condition in ((8, "+=", "mod is not None"), (12, "-=", "mod is not None and x & 3 == 0")):
            pad = " " * level
            body = (f"{pad}    lower = max(x, z)\n"
                    f"{pad}    total {sign} da[x] * (b[upper] - b[lower]) + db[x] * (a[upper] - a[lower])\n"
                    f"{pad}    if {condition}:\n"
                    f"{pad}        total %= mod\n")
            old = (f"{pad}for x in range(2, stop + 1):\n"
                   f"{pad}    upper = value // x\n"
                   f"{pad}    upper = upper if upper <= square else size - n // upper\n" + body)
            new = (f"{pad}split = min(stop, value // (square + 1))\n"
                   f"{pad}for x in range(2, split + 1):\n"
                   f"{pad}    upper = size - z * x\n" + body +
                   f"{pad}for x in range(max(2, split + 1), stop + 1):\n"
                   f"{pad}    upper = value // x\n" + body)
            if source.count(old) != 1:
                raise ValueError("unexpected split baseline")
            source = source.replace(old, new)
    module = ModuleType("dirichlet_" + name)
    exec(compile(source, module.__name__, "exec"), module.__dict__)
    return module, hashlib.sha256(source.encode()).hexdigest()


def worker(args):
    import resource

    module, source_hash = load_variant(args.variant)
    first = module.DirichletQuotientSeries(args.n, mod=998244353)
    second = module.DirichletQuotientSeries(args.n, mod=998244353)
    rng = random.Random(32178)
    first.data = [0, 1] + [rng.randrange(first.mod) for _ in range(first.size - 2)]
    second.data = [0] + [rng.randrange(first.mod) for _ in range(first.size - 1)]
    input_hash = hashlib.sha256(repr((first.data, second.data)).encode()).hexdigest()
    function = getattr(module, "dirichlet_" + args.operation)
    start = perf_counter()
    result = function(second, first).data
    seconds = perf_counter() - start
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    return dict(n=args.n, operation=args.operation, variant=args.variant, seconds=seconds,
                peakRssKiB=rss, sourceSha256=source_hash, inputSha256=input_hash,
                outputSha256=hashlib.sha256(repr(result).encode()).hexdigest())


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--sizes", type=int, nargs="+", default=[10**8, 10**10])
    parser.add_argument("--variants", nargs="+", default=["baseline", "direct", "float"])
    parser.add_argument("--repeat", type=int, default=3)
    parser.add_argument("--operations", nargs="+", choices=["multiply", "divide"], default=["multiply", "divide"])
    parser.add_argument("--n", type=int)
    parser.add_argument("--operation", choices=["multiply", "divide"])
    parser.add_argument("--variant", choices=["baseline", "direct", "float", "batched", "prefix", "prefix_batch", "selected", "selected_direct", "selected_split"])
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if args.variant:
        print(json.dumps(worker(args)))
        return
    from library_codex.tools.build_codon import atomic_write

    report = dict(baselineRevision=REVISION, python=sys.version, platform=platform.platform(),
                  cpuInfo=Path("/proc/cpuinfo").read_text().split("model name", 1)[-1].splitlines()[0].strip(),
                  runnerSha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                  protocol="Fresh serial PyPy processes, alternating order, no warmup; same ModuleType loading; operation and JIT timed; RSS includes input preparation; no CPU affinity",
                  complete=False, records=[])
    for n in args.sizes:
        for operation in args.operations:
            expected = None
            for repeat in range(args.repeat):
                for variant in args.variants if repeat % 2 == 0 else args.variants[::-1]:
                    run = subprocess.run([sys.executable, __file__, "--n", str(n), "--operation", operation,
                                          "--variant", variant], cwd=ROOT, capture_output=True,
                                         text=True, check=True, timeout=180)
                    row = json.loads(run.stdout)
                    pair = row["inputSha256"], row["outputSha256"]
                    if expected is not None and pair != expected:
                        raise ValueError("paired input or output mismatch")
                    expected = pair
                    row["repeat"] = repeat
                    report["records"].append(row)
                    if args.output:
                        atomic_write(args.output, json.dumps(report, indent=2) + "\n")
                    print(n, operation, variant, round(row["seconds"], 4), row["peakRssKiB"], flush=True)
    report["complete"] = True
    report["medians"] = []
    for n in args.sizes:
        for operation in args.operations:
            for variant in args.variants:
                rows = [r for r in report["records"] if (r["n"], r["operation"], r["variant"]) == (n, operation, variant)]
                report["medians"].append(dict(n=n, operation=operation, variant=variant,
                    seconds=statistics.median(r["seconds"] for r in rows),
                    peakRssKiB=statistics.median(r["peakRssKiB"] for r in rows)))
    if args.output:
        atomic_write(args.output, json.dumps(report, indent=2) + "\n")
    else:
        print(json.dumps(report))


if __name__ == "__main__":
    main()
