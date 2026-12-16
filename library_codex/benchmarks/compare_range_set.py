import argparse
import gc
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
BASE = "354c7048d05590152d81e37d5ed20eb731b30e85"
CASES = {
    "covered": 32768, "split": 32768, "mixed": 32768, "merge": 65536,
    "erase": 65536, "partial": 65536, "shrink": 131072, "refill": 65536,
}


def digest(data):
    return hashlib.sha256(data.encode()).hexdigest()


def sources(revision):
    result = {}
    for name in ("TreapSet", "RangeSet"):
        path = "library_codex/ordered_set/" + name + ".py"
        result[name] = ((ROOT / path).read_text(encoding="utf-8") if revision == "working" else
                        subprocess.check_output(["git", "show", revision + ":" + path], cwd=ROOT, text=True, encoding="utf-8"))
    return result


def worker(case, variant):
    import resource

    code = json.load(sys.stdin)
    for name in ("TreapSet", "RangeSet"):
        module = types.ModuleType("library_codex.ordered_set." + name)
        sys.modules[module.__name__] = module
        exec(compile(code[name], name + ".py", "exec"), module.__dict__)
    n = CASES[case]
    ranges = module.RangeSet()
    if case in ("covered", "split"):
        ranges.add(0, 2 * n)
    else:
        for i in range(n):
            ranges.add(2 * i, 2 * i + 1)
    rng = random.Random(121619)
    keys = [rng.randrange(1, 2 * n - 1) for _ in range(2 * n)] if case in ("mixed", "covered", "split") else []
    input_hash = digest(repr((case, n, keys)))
    if case in ("shrink", "refill"):
        ranges.add(0, 2 * (n - 1024) - 1)
    changed = 0
    gc.collect()
    start = time.perf_counter()
    if case == "covered":
        for x in keys:
            changed += ranges.add(x, x + 1)
    elif case == "split":
        for x in keys:
            changed += ranges.discard(x, x + 1)
            changed += ranges.add(x, x + 1)
    elif case == "mixed":
        for x in keys:
            changed += ranges.discard(x, x + 2)
            changed += ranges.add(x - 1, x + 1)
    elif case == "merge":
        changed = ranges.add(0, 2 * n)
    elif case == "erase":
        changed = ranges.discard(0, 2 * n)
    elif case == "partial":
        changed = ranges.discard(n // 2, 3 * n // 2)
    else:
        if variant == "compact":
            ranges.compact()
        if case == "refill":
            for i in range(n - 1025):
                changed += ranges.discard(2 * i + 1, 2 * i + 2)
    seconds = time.perf_counter() - start
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    gc.collect()
    rss = int(next(x.split()[1] for x in Path("/proc/self/status").read_text().splitlines() if x.startswith("VmRSS:")))
    tree = ranges.starts
    items = ranges.intervals()
    result = (changed, ranges.covered_length, items)
    assert sum(r - l for l, r in items) == ranges.covered_length
    assert all(l < r for l, r in items) and all(a[1] < b[0] for a, b in zip(items, items[1:]))
    if case == "refill":
        assert items == [(2 * i, 2 * i + 1) for i in range(n)]
    if case == "shrink":
        assert len(items) == 1025 and items[0] == (0, 2 * (n - 1024) - 1)
    print(json.dumps({"seconds": seconds, "peakKiB": peak, "retainedKiB": rss, "slots": len(tree.key),
                      "live": len(tree), "inputSha256": input_hash, "outputSha256": digest(repr(result))}))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--revision", default="working")
    parser.add_argument("--repeat", type=int, default=5)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--worker", nargs=2)
    args = parser.parse_args()
    if args.worker:
        worker(*args.worker)
        return
    if args.repeat < 1:
        parser.error("repeat must be positive")
    versions = {"before": sources(BASE), "after": sources(args.revision)}
    report = {
        "baseline": BASE, "revision": args.revision, "command": [sys.executable, *sys.argv],
        "python": sys.version, "platform": platform.platform(),
        "affinity": subprocess.check_output(["taskset", "-pc", str(os.getpid())], text=True).strip(),
        "cpu": next(x.split(":", 1)[1].strip() for x in Path("/proc/cpuinfo").read_text().splitlines() if x.startswith("model name")),
        "scriptSha256": digest(Path(__file__).read_text(encoding="utf-8")), "sources": versions,
        "sha256": {k: {name: digest(src) for name, src in v.items()} for k, v in versions.items()},
        "timing": "Fresh processes; time updates or optional compact and refill only. RSS includes setup/JIT; retained after explicit GC with input and tree alive.",
        "cases": {},
    }
    rng = random.Random(121619)
    for case, n in CASES.items():
        variants = ["after", "compact"] if case in ("shrink", "refill") else ["before", "after"]
        runs = {v: [] for v in variants}
        order = []
        for _ in range(args.repeat):
            rng.shuffle(variants)
            for v in variants:
                source = versions["after" if v == "compact" else v]
                data = subprocess.check_output([sys.executable, __file__, "--worker", case, v],
                                               cwd=ROOT, text=True, input=json.dumps(source), timeout=90)
                runs[v].append(json.loads(data))
                order.append(v)
        for key in ("inputSha256", "outputSha256"):
            assert len({row[key] for rows in runs.values() for row in rows}) == 1
        medians = {v: {key: statistics.median(r[key] for r in rows)
                       for key in ("seconds", "peakKiB", "retainedKiB", "slots")} for v, rows in runs.items()}
        report["cases"][case] = {"n": n, "order": order, "runs": runs, "medians": medians}
        print(case, medians, flush=True)
    if args.output:
        args.output.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
