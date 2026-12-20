import argparse
from itertools import islice
import gc
import hashlib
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
BASE = "88be82412dfd3ddd50435a3e031b285ce6bf6bde"
SEED = 122101
CASES = {
    "small_list": (20, None),
    "list": (56, None),
    "stream": (56, None),
    "prefix": (56, None),
    "few_parts": (56, 3),
    "many_parts": (56, 16),
    "up_to": (42, None),
}


def digest(s):
    return hashlib.sha256(s.encode()).hexdigest()


def sources(revision):
    path = "library_codex/combinatorics/IntegerPartitions.py"
    code = ((ROOT / path).read_text(encoding="utf-8") if revision == "working" else
            subprocess.check_output(["git", "show", revision + ":" + path], cwd=ROOT, text=True, encoding="utf-8"))
    return {"IntegerPartitions": code}


def worker(case, variant):
    import resource

    module = types.ModuleType("IntegerPartitions")
    code = json.load(sys.stdin)["IntegerPartitions"]
    exec(compile(code, "IntegerPartitions.py", "exec"), module.__dict__)
    n, parts = CASES[case]
    old = variant == "before"
    partition = module.integer_partitions
    if variant == "via_iter":
        partition = lambda n: list(module.iter_partitions(n))
    gc.collect()
    start = time.perf_counter()
    if case == "up_to":
        if variant == "via_iter":
            result = [partition(i) for i in range(n + 1)]
        else:
            result = module.integer_partitions_up_to(n)
    elif case == "stream":
        rows = partition(n) if old else module.iter_partitions(n)
        count = total = 0
        for row in rows:
            count += 1
            total += row[0]
    elif case == "prefix":
        result = partition(n)[:100] if old else list(islice(module.iter_partitions(n), 100))
    elif parts is not None:
        result = [p for p in partition(n) if len(p) == parts] if old else partition(n, parts)
    else:
        result = partition(n)
    elapsed = time.perf_counter() - start
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    if case == "stream":
        answers = (count, total)
        checksum = digest(repr(answers))
    else:
        rows = (row for group in result for row in group) if case == "up_to" else result
        h = hashlib.sha256()
        count = 0
        for row in rows:
            count += 1
            h.update(bytes(row) + bytes(1))
        checksum = h.hexdigest()
    print(json.dumps(dict(seconds=elapsed, peakKiB=peak, count=count,
                          inputSha256=digest(repr((case, n, parts))), outputSha256=checksum)))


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
    versions = {"before": sources(BASE), "after": sources(args.revision)}
    report = {
        "baseline": BASE, "revision": args.revision, "command": [sys.executable, *sys.argv],
        "seed": SEED, "python": sys.version, "platform": platform.platform(),
        "cpu": next(x.split(":", 1)[1].strip() for x in Path("/proc/cpuinfo").read_text().splitlines() if x.startswith("model name")),
        "scriptSha256": digest(Path(__file__).read_text(encoding="utf-8")),
        "sources": versions,
        "sha256": {k: {name: digest(src) for name, src in v.items()} for k, v in versions.items()},
        "cases": {},
    }
    rng = random.Random(SEED)
    for case in args.cases:
        n, parts = CASES[case]
        variants = ["before", "after"]
        if case in ("small_list", "list", "up_to"):
            variants.append("via_iter")
        runs = {v: [] for v in variants}
        order = []
        for _ in range(args.repeat):
            rng.shuffle(variants)
            for v in variants:
                source = versions["after" if v == "via_iter" else v]
                data = subprocess.check_output([sys.executable, __file__, "--worker", case, v],
                                               cwd=ROOT, text=True, input=json.dumps(source), timeout=90)
                runs[v].append(json.loads(data))
                order.append(v)
        for key in ("inputSha256", "outputSha256", "count"):
            assert len({row[key] for rows in runs.values() for row in rows}) == 1
        medians = {v: [round(statistics.median(r["seconds"] for r in rows)*1000, 3),
                       statistics.median(r["peakKiB"] for r in rows)] for v, rows in runs.items()}
        report["cases"][case] = dict(n=n, parts=parts, order=order, runs=runs, medianMsKiB=medians)
        print(case, medians, flush=True)
    if args.output:
        args.output.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
