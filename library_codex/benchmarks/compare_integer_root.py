import argparse
import gc
from hashlib import sha256
import json
from pathlib import Path
import platform
from random import Random
from statistics import median
import subprocess
import sys
import time
from types import ModuleType


ROOT = Path(__file__).resolve().parents[2]
MODULE = "library_codex/algorithm/IntegerUtilities.py"
BASE = "d55cc537c71fe49f86f6cca82548e747a33e81f4"
SEED = 122503
CASES = {
    "square32": (32, 2, 160000),
    "square64": (64, 2, 160000),
    "near_square": (64, 2, 160000),
    "cube": (64, 3, 160000),
    "mixed": (64, 0, 160000),
    "high_degree": (64, 35, 160000),
    "square1024": (1024, 2, 4000),
    "cube256": (256, 3, 20000),
    "mixed256": (256, 0, 20000),
}


def data(case):
    rng = Random(SEED)
    bits, degree, size = CASES[case]
    if case == "near_square":
        return [(rng.randrange(1, 1 << 32) ** 2 + i % 3 - 1, 2) for i in range(size)]
    return [(rng.getrandbits(bits), degree or rng.randint(1, 64)) for _ in range(size)]


def digest(value):
    return sha256(value.encode()).hexdigest()


def worker(case):
    import resource

    module = ModuleType("integer_utilities")
    exec(compile(sys.stdin.read(), MODULE, "exec"), module.__dict__)
    root = module.integer_nth_root
    inputs = data(case)
    gc.collect()
    start = time.perf_counter()
    answers = [root(x, k) for x, k in inputs]
    elapsed = time.perf_counter() - start
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    for (x, k), r in zip(inputs, answers):
        if not r ** k <= x < (r + 1) ** k:
            raise AssertionError((x, k, r))
    print(json.dumps(dict(seconds=elapsed, peakKiB=peak, inputSha256=digest(repr(inputs)),
                          outputSha256=digest(repr(answers)))))


def sources(revision):
    def read(ref):
        if ref == "working":
            return (ROOT / MODULE).read_text(encoding="utf-8")
        return subprocess.check_output(["git", "show", ref + ":" + MODULE], cwd=ROOT,
                                       text=True, encoding="utf-8")

    before = read(BASE)
    current = read(revision)
    square = "from math import isqrt\n" + before.replace(
        "    bits = number.bit_length()",
        "    if degree == 2:\n        return isqrt(number)\n    bits = number.bit_length()",
    )
    return {"before": before, "isqrt_only": square, "after": current}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--worker", choices=CASES)
    parser.add_argument("--repeat", type=int, default=5)
    parser.add_argument("--revision", default="working")
    parser.add_argument("--output", type=Path)
    parser.add_argument("--square-trials", action="store_true")
    args = parser.parse_args()
    if args.worker:
        return worker(args.worker)
    if args.repeat < 1:
        parser.error("--repeat must be positive")
    versions = sources(args.revision)
    cases = CASES
    if args.square_trials:
        cases = ("square32", "square64", "near_square")
        versions.pop("after")
        for bits in (53, 64):
            versions["sqrt" + str(bits)] = versions["isqrt_only"].replace(
                "from math import isqrt", "from math import isqrt, sqrt"
            ).replace("        return isqrt(number)", f"""        if number.bit_length() > {bits}:
            return isqrt(number)
        root = int(sqrt(number))
        while root * root > number:
            root -= 1
        while (root + 1) * (root + 1) <= number:
            root += 1
        return root""")
    report = {
        "baseline": BASE, "revision": args.revision, "command": [sys.executable, *sys.argv],
        "seed": SEED, "python": sys.version, "platform": platform.platform(),
        "cpu": next(line.split(":", 1)[1].strip() for line in Path("/proc/cpuinfo").read_text().splitlines()
                    if line.startswith("model name")),
        "scriptSha256": digest(Path(__file__).read_text(encoding="utf-8")),
        "sources": versions, "sha256": {k: digest(v) for k, v in versions.items()}, "cases": {},
    }
    rng = Random(SEED)
    for case in cases:
        bits, degree, size = CASES[case]
        order = []
        runs = {v: [] for v in versions}
        for _ in range(args.repeat):
            for variant in rng.sample(list(versions), len(versions)):
                raw = subprocess.check_output([sys.executable, __file__, "--worker", case],
                                              cwd=ROOT, text=True, input=versions[variant], timeout=90)
                runs[variant].append(json.loads(raw))
                order.append(variant)
        for field in ("inputSha256", "outputSha256"):
            if len({r[field] for rows in runs.values() for r in rows}) != 1:
                raise AssertionError((case, field))
        medians = {v: [round(1000 * median(r["seconds"] for r in rows), 3),
                       median(r["peakKiB"] for r in rows)] for v, rows in runs.items()}
        report["cases"][case] = dict(bits=bits, degree=degree or "1..64", size=size,
                                     order=order, runs=runs, medianMsKiB=medians)
        print(case, medians, flush=True)
    if args.output:
        args.output.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
