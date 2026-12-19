import argparse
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
BASE = "c2308ebd8e18c9637dcc1b806227adce30d91a72"
SEED = 121949
CASES = {
    "short": (65536, 32768, 3),
    "absent": (65536, 32768, 12),
    "unique": (65536, 32768, 16),
    "periodic": (65536, 2048, 1024),
    "near_miss": (65536, 2048, 1024),
    "view_unique": (65536, 8192, 512),
    "view_periodic": (65536, 2048, 1024),
    "view_long": (65536, 1024, 8192),
    "view_once": (65536, 1, 3),
    "view_long_once": (65536, 1, 1024),
}


def digest(s):
    return hashlib.sha256(s.encode()).hexdigest()


def sources(revision):
    result = {}
    for name in ("range_query/StaticRMQ", "string/SuffixArray"):
        path = "library_codex/" + name + ".py"
        result[name] = ((ROOT / path).read_text(encoding="utf-8") if revision == "working" else
                        subprocess.check_output(["git", "show", revision + ":" + path], cwd=ROOT, text=True, encoding="utf-8"))
    return result


def worker(case, variant):
    import resource

    for name, code in json.load(sys.stdin).items():
        module = types.ModuleType("library_codex." + name.replace("/", "."))
        sys.modules[module.__name__] = module
        exec(compile(code, name + ".py", "exec"), module.__dict__)
    n, q, m = CASES[case]
    rng = random.Random(SEED)
    text = "abca" * (n // 4) if case in ("periodic", "near_miss", "view_periodic", "view_long", "view_once", "view_long_once") else "".join(
        rng.choice("abcd") for _ in range(n))
    starts = [rng.randrange(n - m + 1) for _ in range(q)]
    stamp = digest(repr((text, starts, case, m)))
    index = module.SuffixArray(text)
    if case in ("near_miss", "absent"):
        patterns = [text[i:i+m-1] + "e" for i in starts]
    elif not case.startswith("view"):
        patterns = [text[i:i+m] for i in starts]
    gc.collect()
    start = time.perf_counter()
    if variant == "slice":
        answers = [index.search(text[i:i+m]) for i in starts]
    elif case.startswith("view"):
        answers = [index.search(index.substring(i, i+m)) for i in starts]
    else:
        answers = [index.search(p) for p in patterns]
    elapsed = time.perf_counter() - start
    print(json.dumps(dict(seconds=elapsed, peakKiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
                          rmq=index._rmq is not None, inputSha256=stamp, outputSha256=digest(repr(answers)))))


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
        n, q, m = CASES[case]
        variants = ["before", "after"]
        if case.startswith("view"):
            variants.append("slice")
        runs = {v: [] for v in variants}
        order = []
        for _ in range(args.repeat):
            rng.shuffle(variants)
            for v in variants:
                source = versions["before" if v == "before" else "after"]
                data = subprocess.check_output([sys.executable, __file__, "--worker", case, v],
                                               cwd=ROOT, text=True, input=json.dumps(source), timeout=90)
                runs[v].append(json.loads(data))
                order.append(v)
        for key in ("inputSha256", "outputSha256"):
            assert len({row[key] for rows in runs.values() for row in rows}) == 1
        medians = {v: [round(statistics.median(r["seconds"] for r in rows)*1000, 3),
                       statistics.median(r["peakKiB"] for r in rows)] for v, rows in runs.items()}
        report["cases"][case] = dict(n=n, q=q, m=m, order=order, runs=runs, medianMsKiB=medians)
        print(case, medians, flush=True)
    if args.output:
        args.output.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
