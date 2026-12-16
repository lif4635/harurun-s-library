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
BASE = "61cfeb1672ed83309efb9bce32aa4c64ede81aca"
CASES = {
    "half": (65536, 32768), "sparse": (131072, 1024),
    "empty": (65536, 0), "refill": (65536, 2048),
    "map_cross": (65536, 32735), "map_batch": (65536, 16384),
    "map_small": (96, 15), "map_control": (65536, 49152),
}


def digest(data):
    return hashlib.sha256(data.encode()).hexdigest()


def sources(revision):
    result = {}
    for name in ("TreapSet", "IntervalMap"):
        path = "library_codex/ordered_set/" + name + ".py"
        result[name] = ((ROOT / path).read_text(encoding="utf-8") if revision == "working" else
                        subprocess.check_output(["git", "show", revision + ":" + path], cwd=ROOT, text=True, encoding="utf-8"))
    return result


def worker(case, variant):
    import resource

    code = json.load(sys.stdin)
    for name in ("TreapSet", "IntervalMap"):
        module = types.ModuleType("library_codex.ordered_set." + name)
        sys.modules[module.__name__] = module
        exec(compile(code[name], name + ".py", "exec"), module.__dict__)
    cls = sys.modules["library_codex.ordered_set.TreapSet"].TreapSet
    n, keep = CASES[case]
    is_map = case.startswith("map_")
    keys = list(range(n))
    if not is_map:
        random.Random(121619).shuffle(keys)
    input_hash = digest(repr((case, keys, keep)))
    if is_map:
        ranges = module.IntervalMap()
        for i in keys:
            ranges.assign(2 * i, 2 * i + 1, i)
        if case in ("map_cross", "map_small"):
            ranges.erase(0, 2 * (n - keep - 1))
            assert len(ranges._starts.key) == n
    else:
        tree = cls(keys)
        for i in range(n - keep):
            tree.discard(i)
    gc.collect()
    start = time.perf_counter()
    if is_map:
        removed = ranges.erase(0, 2 * (n - keep))
        tree = ranges._starts
    else:
        if variant == "rebuild":
            tree = cls(tree)
        elif variant == "compact":
            tree.compact()
        if case == "refill":
            for i in range(n - keep):
                tree.add(i)
    seconds = time.perf_counter() - start
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    gc.collect()
    rss = int(next(x.split()[1] for x in Path("/proc/self/status").read_text().splitlines() if x.startswith("VmRSS:")))
    first = 0 if case == "refill" else n - keep
    if is_map:
        result = (removed, ranges.covered_length, ranges.items())
        assert result == (1 if case in ("map_cross", "map_small") else n - keep, keep,
                          [(2 * i, 2 * i + 1, i) for i in range(first, n)])
    else:
        result = list(tree)
        assert result == list(range(first, n))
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
    versions = {"before": sources(BASE), "compact": sources(args.revision)}
    report = {
        "baseline": BASE, "revision": args.revision, "command": [sys.executable, *sys.argv],
        "python": sys.version, "platform": platform.platform(),
        "affinity": subprocess.check_output(["taskset", "-pc", str(os.getpid())], text=True).strip(),
        "cpu": next(x.split(":", 1)[1].strip() for x in Path("/proc/cpuinfo").read_text().splitlines() if x.startswith("model name")),
        "scriptSha256": digest(Path(__file__).read_text(encoding="utf-8")), "sources": versions,
        "sha256": {k: {name: digest(src) for name, src in v.items()} for k, v in versions.items()},
        "timing": "Fresh processes; time only shrink action and optional refill or final map erase. RSS includes setup/JIT; retained after explicit GC with input and tree alive.",
        "cases": {},
    }
    rng = random.Random(121619)
    for case, (n, keep) in CASES.items():
        variants = ["before", "compact"] if case.startswith("map_") else ["before", "rebuild", "compact"]
        runs = {v: [] for v in variants}
        order = []
        for _ in range(args.repeat):
            rng.shuffle(variants)
            for v in variants:
                source = versions["before" if v == "rebuild" else v]
                data = subprocess.check_output([sys.executable, __file__, "--worker", case, v],
                                               cwd=ROOT, text=True, input=json.dumps(source), timeout=90)
                runs[v].append(json.loads(data))
                order.append(v)
        for key in ("inputSha256", "outputSha256"):
            assert len({row[key] for rows in runs.values() for row in rows}) == 1
        medians = {v: {key: statistics.median(r[key] for r in rows)
                       for key in ("seconds", "peakKiB", "retainedKiB", "slots")} for v, rows in runs.items()}
        report["cases"][case] = {"n": n, "keep": keep, "order": order, "runs": runs, "medians": medians}
        print(case, medians, flush=True)
    if args.output:
        args.output.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
