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
BASE = "040642e5021f4f328c7e17f6f9400417b3e4868c"
SOURCE = "library_codex/segment_tree/RangeLinearAddRangeMin.py"
SEED = 10127
N = 32768


def workload():
    rng = Random(SEED)
    values = [x for _ in range(N // 2) for x in [rng.randint(-10000, 10000)] * 2]
    batches = []
    for i in range(1000):
        step = 2 if i < 250 else 1
        spans = []
        for _ in range(5):
            a, b = sorted(rng.sample(range(0, N + 1, step), 2))
            spans.append((a, b))
        slope = 0 if step == 2 else rng.randint(-100, 100)
        batches.append(((*spans[0], slope, rng.randint(-10000, 10000)), spans[1:]))
    return values, batches


def oracle(values, batches):
    values = values[:]
    minima, indices = [], []
    for (left, right, a, b), spans in batches:
        for i in range(left, right):
            values[i] += a * i + b
        for left, right in spans:
            value = min(values[left:right])
            minima.append(value)
            indices.append(values.index(value, left, right))
    return {"query": minima, "argmin": indices}


def binary_argmin(tree, left, right):
    value = tree.query(left, right)
    while right - left > 1:
        mid = (left + right) >> 1
        if tree.query(left, mid) == value:
            right = mid
        else:
            left = mid
    return left


def digest(data):
    return sha256(repr(data).encode()).hexdigest()


def worker(method):
    import resource

    module = ModuleType("RangeLinearAddRangeMin")
    exec(compile(sys.stdin.buffer.read(), SOURCE, "exec"), module.__dict__)
    cls = module.RangeLinearAddRangeMin
    lookup = binary_argmin if method == "binary" else getattr(cls, method)
    values, batches = workload()
    answers = []
    lookup_time = 0.0
    gc.collect()
    start = perf_counter()
    tree = cls(values)
    for update, spans in batches:
        tree.add(*update)
        begin = perf_counter()
        for left, right in spans:
            answers.append(lookup(tree, left, right))
        lookup_time += perf_counter() - begin
    elapsed = perf_counter() - start
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    print(json.dumps(dict(ms=elapsed * 1000, lookupMs=lookup_time * 1000, peakKiB=peak,
                          inputSha256=digest((values, batches)), outputSha256=digest(answers))))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--repeat", type=int, default=5)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--worker", choices=("query", "binary", "argmin"))
    args = parser.parse_args()
    if args.worker:
        return worker(args.worker)
    if args.repeat < 1 or sys.implementation.name != "pypy" or sys.platform != "linux":
        parser.error("use Linux pypy3 and a positive repeat count")
    sources = {"before": subprocess.check_output(["git", "show", f"{BASE}:{SOURCE}"], cwd=ROOT),
               "after": (ROOT / SOURCE).read_bytes()}
    cpu = next((line.split(":", 1)[1].strip() for line in Path("/proc/cpuinfo").read_text().splitlines()
                if line.startswith("model name")), platform.machine())
    data = workload()
    input_hash = digest(data)
    report = dict(measuredAt=datetime.now(timezone.utc).isoformat(), runtime=sys.version,
                  platform=platform.platform(), cpu=cpu, repeat=args.repeat, seed=SEED,
                  command=[sys.executable, *sys.argv], baseline=BASE, source=SOURCE,
                  sourceSha256={k: sha256(v).hexdigest() for k, v in sources.items()},
                  scriptSha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                  n=N, updates=len(data[1]), lookups=sum(len(spans) for _, spans in data[1]),
                  inputSha256=input_hash, workload="One add then four lookups. Equal pairs and aligned "
                  "constant adds for the first 250 batches; unrestricted ranges and signed slopes thereafter.",
                  timing="Serial fresh processes. Total includes build, updates, lookups and JIT. "
                  "lookupMs sums lookup batches only. Peak RSS includes setup, excludes validation.",
                  cases={})
    for index, (case, answers) in enumerate(oracle(*data).items()):
        expected = digest(answers)
        methods = {"before": "binary" if case == "argmin" else case, "after": case}
        runs = {key: [] for key in sources}
        order = []
        for trial in range(args.repeat):
            for key in reversed(sources) if (index + trial) % 2 else sources:
                cmd = [sys.executable, __file__, "--worker", methods[key]]
                run = json.loads(subprocess.check_output(cmd, input=sources[key], timeout=60))
                if run["inputSha256"] != input_hash or run["outputSha256"] != expected:
                    raise AssertionError((case, key, trial, "input or result mismatch"))
                runs[key].append(run)
                order.append(key)
        summary = {k: dict(medianMs=median(r["ms"] for r in rows),
                           medianLookupMs=median(r["lookupMs"] for r in rows),
                           medianKiB=median(r["peakKiB"] for r in rows),
                           maxKiB=max(r["peakKiB"] for r in rows)) for k, rows in runs.items()}
        report["cases"][case] = dict(methods=methods, expectedSha256=expected, order=order,
                                     runs=runs, summary=summary)
        print(case, summary, flush=True)
    if args.output:
        args.output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
