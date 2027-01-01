import argparse
from datetime import datetime, timezone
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
BASE = "7dd7229440d289d9fae675a5178bbb6f97c58491"
SEED = 17015
SOURCES = {"divide": "library_codex/number_theory/BigIntegerDivision.py", "multiply": "library_codex/number_theory/BigIntegerMultiplication.py"}
DEPENDENCIES = ("library_codex/convolution/NTT998.py", "library_codex/convolution/NTT.py")
CASES = (
    ("multiply_decimal", 200000, 250),
    ("multiply_hex", 160000, 200),
    ("multiply_decimal", 200000, 200000),
    ("multiply_hex", 160000, 160000),
    ("divide_decimal", 200000, 9),
    ("divide_decimal", 200000, 4000),
    ("divide_decimal", 200000, 100000),
    ("divide_hex", 160000, 80000),
)


def read_number(text, radix):
    if radix == 16:
        return int(text, 16)
    value = 0
    for i in range(0, len(text), 500):
        block = text[i:i + 500]
        value = value * 10 ** len(block) + int(block)
    return value


def worker(index):
    import resource

    sys.path.insert(0, str(ROOT))
    name, n, m = CASES[index]
    source = SOURCES[name.split("_")[0]]
    module = ModuleType(Path(source).stem)
    exec(compile(sys.stdin.buffer.read(), source, "exec"), module.__dict__)
    operation = getattr(module, name)
    radix = 16 if name.endswith("hex") else 10
    alphabet = "0123456789abcdef"[:radix]
    rng = Random(SEED + index)
    a, b = ["7" + "".join(rng.choices(alphabet, k=size - 1)) for size in (n, m)]
    gc.collect()
    start = perf_counter()
    answer = operation(a, b)
    elapsed = perf_counter() - start
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    x, y = read_number(a, radix), read_number(b, radix)
    if name.startswith("divide"):
        q, r = (read_number(value, radix) for value in answer)
        assert 0 <= r < y and q * y + r == x
    else:
        assert read_number(answer, radix) == x * y
    print(json.dumps(dict(ms=elapsed * 1000, peakKiB=peak,
                          inputSha256=sha256((a + " " + b).encode()).hexdigest(),
                          outputSha256=sha256(repr(answer).encode()).hexdigest())))


def compare_official(root, repeat):
    import tempfile

    sys.path.insert(0, str(ROOT))
    from library_codex.benchmarks.official_comparison import measure
    from library_codex.tools.check_library_checker import file_digest

    name = "division_of_big_integers"
    case = "length_ratio_integer_05"
    path = f"verify/library_checker/solutions/{name}.py"
    problem = root / "big_integer" / name
    data = problem / "in" / (case + ".in")
    expected = problem / "out" / (case + ".out")
    hashes = json.loads((problem / "hash.json").read_text())
    for file in (data, expected):
        if file_digest(file) != hashes[file.name]:
            raise ValueError(f"official test hash mismatch: {file}")
    sources = {"before": subprocess.check_output(["git", "show", f"{BASE}:{path}"], cwd=ROOT),
               "after": (ROOT / path).read_bytes()}
    runs = {key: [] for key in sources}
    order = []
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp) / "actual.out"
        for key, source in sources.items():
            (Path(tmp) / (key + ".py")).write_bytes(source)
        for i in range(repeat):
            for key in reversed(sources) if i % 2 else sources:
                elapsed, rss = measure([sys.executable, str(Path(tmp) / (key + ".py"))],
                                       data, out, Path(tmp) / "rss", 60)
                subprocess.run([problem / "checker", data, out, expected], capture_output=True,
                               timeout=30, check=True)
                runs[key].append(dict(ms=elapsed * 1000, peakKiB=rss, outputSha256=file_digest(out)))
                order.append(key)
    summary = summarize(runs)
    print(case, summary, flush=True)
    return dict(problem=name, case=case, inputSha256=hashes[data.name], expectedSha256=hashes[expected.name],
                checkerSha256=file_digest(problem / "checker"), order=order, runs=runs, summary=summary,
                upstreamRevision=subprocess.check_output(["git", "-C", str(root), "rev-parse", "HEAD"],
                                                          text=True).strip(),
                sourceSha256={k: sha256(s).hexdigest() for k, s in sources.items()},
                timing="Full standalone program with startup, JIT and I/O. Official checker after timing.")


def summarize(runs):
    return {k: dict(medianMs=median(r["ms"] for r in rows),
                    maxKiB=max(r["peakKiB"] for r in rows)) for k, rows in runs.items()}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--repeat", type=int, default=5)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--official", type=Path)
    parser.add_argument("--worker", type=int)
    args = parser.parse_args()
    if not __debug__:
        parser.error("assertions must be enabled")
    if args.worker is not None:
        return worker(args.worker)
    if args.repeat < 1 or sys.implementation.name != "pypy" or sys.platform != "linux":
        parser.error("use Linux pypy3 and a positive repeat count")
    cpu = next((line.split(":", 1)[1].strip() for line in Path("/proc/cpuinfo").read_text().splitlines()
                if line.startswith("model name")), platform.machine())
    report = dict(measuredAt=datetime.now(timezone.utc).isoformat(), runtime=sys.version,
                  platform=platform.platform(), cpu=cpu, seed=SEED, repeat=args.repeat,
                  command=[sys.executable, *sys.argv], baseline=BASE, sourceSha256={},
                  dependencySha256={p: sha256((ROOT / p).read_bytes()).hexdigest() for p in DEPENDENCIES},
                  scriptSha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                  timing="Serial fresh processes; one string operation including JIT; RSS includes setup. "
                  "Inputs generated before timing, exact integer validation after timing.", cases=[])
    programs = {}
    for op, path in SOURCES.items():
        sources = {"before": subprocess.check_output(["git", "show", f"{BASE}:{path}"], cwd=ROOT),
                   "after": (ROOT / path).read_bytes()}
        report["sourceSha256"][path] = {k: sha256(s).hexdigest() for k, s in sources.items()}
        programs[op] = sources
    for index, (name, n, m) in enumerate(CASES):
        sources = programs[name.split("_")[0]]
        runs = {k: [] for k in sources}
        order = []
        for trial in range(args.repeat):
            for key in reversed(sources) if (index + trial) % 2 else sources:
                cmd = [sys.executable, __file__, "--worker", str(index)]
                row = json.loads(subprocess.check_output(cmd, input=sources[key], timeout=90))
                runs[key].append(row)
                order.append(key)
        assert len({(r["inputSha256"], r["outputSha256"]) for rows in runs.values() for r in rows}) == 1
        summary = summarize(runs)
        report["cases"].append(dict(name=name, digits=[n, m], order=order, runs=runs, summary=summary))
        print(name, n, m, summary, flush=True)
    if args.official:
        report["official"] = compare_official(args.official, args.repeat)
    if args.output:
        args.output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
