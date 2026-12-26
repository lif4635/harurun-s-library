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
MODULE = "library_codex/string/AhoCorasick.py"
BASE = "ca6510f03854b5715e98f0be4bb84f315387e6e0"
SEED = 122602
TRIE = "library_codex/string/Trie.py"
CASES = {
    "short_sparse": (None, False, 48, 120),
    "short_dense": (4, True, 48, 120),
    "long_sparse": (None, False, 600000, 1),
    "long_dense": (4, True, 600000, 1),
    "long_partial": (4, False, 600000, 1),
    "alphabet26": (26, True, 600000, 1),
    "overlap": (2, True, 400000, 1),
    "all_terminal": (4, True, 250000, 1),
    "duplicates": (4, True, 32, 120),
}


def data(case):
    sigma, _, length, queries = CASES[case]
    rng = Random(SEED)
    alphabet = "abcdefghijklmnopqrstuvwxyz"[:sigma or 4]

    def word(n):
        return "".join(rng.choices(alphabet, k=n))

    if case == "overlap":
        return ["a" * i for i in range(513)], ["a" * length]
    if case == "duplicates":
        patterns = ["", "a", "aa", "aba", "ab"] * 1000
    elif case == "all_terminal":
        from itertools import product
        patterns = ["".join(s) for i in range(8) for s in product(alphabet, repeat=i)]
    else:
        patterns = [word(32) for _ in range(4500)] + ["a", "ab", "ba", "baa"]
    texts = [word(length) for _ in range(queries)]
    return patterns, texts


def digest(value):
    return sha256(value.encode()).hexdigest()


def worker(case):
    import resource

    sys.path.insert(0, str(ROOT))
    module = ModuleType("aho")
    exec(compile(sys.stdin.read(), MODULE, "exec"), module.__dict__)
    sigma, complete, _, _ = CASES[case]
    patterns, texts = data(case)
    gc.collect()
    start = time.perf_counter()
    ac = module.AhoCorasick("abcdefghijklmnopqrstuvwxyz"[:sigma] if sigma else None)
    for pattern in patterns:
        ac.add(pattern)
    added = time.perf_counter()
    ac.build(complete)
    built = time.perf_counter()
    build_peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    gc.collect()
    scan = time.perf_counter()
    answers = [ac.count_by_pattern(t) for t in texts]
    end = time.perf_counter()
    totals = [ac.count_matches(t) for t in texts]
    done = time.perf_counter()
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    if list(map(sum, answers)) != totals:
        raise AssertionError(case)
    if case == "overlap" and answers[0] != [len(texts[0]) + 1 - len(p) for p in patterns]:
        raise AssertionError(case)
    print(json.dumps(dict(addMs=(added-start)*1000, buildMs=(built-added)*1000,
                          countMs=(end-scan)*1000, totalMs=(done-end)*1000,
                          buildKiB=build_peak, peakKiB=peak, states=len(ac), patterns=len(patterns),
                          inputSha256=digest(repr((patterns, texts))),
                          outputSha256=digest(repr((answers, ac.failure, ac.bfs_order, ac.output_link))))))


def sources(revision):
    def read(ref):
        if ref == "working":
            return (ROOT / MODULE).read_text(encoding="utf-8")
        return subprocess.check_output(["git", "show", ref + ":" + MODULE], cwd=ROOT,
                                       text=True, encoding="utf-8")

    before = read(BASE)
    current = read(revision)
    no_copy = before.replace("        for node in reversed(self.bfs_order[1:]):",
                             "        order = self.bfs_order\n        for i in range(len(order)-1, 0, -1):\n            node = order[i]")
    start = current.index("        n = len(self)", current.index("    def count_by_pattern"))
    end = current.index("        counts = [0]", start)
    terminals = current[:start] + current[end:]
    return {"before": before, "no_copy": no_copy, "terminals": terminals, "after": current}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--worker", choices=CASES)
    parser.add_argument("--repeat", type=int, default=5)
    parser.add_argument("--revision", default="working")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if args.worker:
        return worker(args.worker)
    if args.repeat < 1:
        parser.error("--repeat must be positive")
    versions = sources(args.revision)
    cases = CASES
    report = {
        "baseline": BASE, "revision": args.revision, "command": [sys.executable, *sys.argv],
        "seed": SEED, "python": sys.version, "platform": platform.platform(),
        "cpu": next(line.split(":", 1)[1].strip() for line in Path("/proc/cpuinfo").read_text().splitlines()
                    if line.startswith("model name")),
        "trieSha256": digest((ROOT / TRIE).read_text(encoding="utf-8")),
        "scriptSha256": digest(Path(__file__).read_text(encoding="utf-8")),
        "sources": versions, "sha256": {k: digest(v) for k, v in versions.items()}, "cases": {},
    }
    rng = Random(SEED)
    for case in cases:
        alphabet, complete, length, queries = CASES[case]
        order = []
        variants = list(versions)
        if case.startswith("short_"):
            variants.remove("terminals")
        runs = {v: [] for v in variants}
        for _ in range(args.repeat):
            for variant in rng.sample(variants, len(variants)):
                raw = subprocess.check_output([sys.executable, __file__, "--worker", case],
                                              cwd=ROOT, text=True, input=versions[variant], timeout=90)
                runs[variant].append(json.loads(raw))
                order.append(variant)
        for field in ("inputSha256", "outputSha256"):
            if len({r[field] for rows in runs.values() for r in rows}) != 1:
                raise AssertionError((case, field))
        fields = ("addMs", "buildMs", "countMs", "totalMs", "buildKiB", "peakKiB")
        medians = {v: {f: round(median(r[f] for r in rows), 3) for f in fields}
                   for v, rows in runs.items()}
        report["cases"][case] = dict(alphabet=alphabet, complete=complete, length=length, queries=queries,
                                     order=order, runs=runs, medians=medians)
        print(case, medians, flush=True)
    if args.output:
        args.output.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
