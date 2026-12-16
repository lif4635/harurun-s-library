import argparse
from collections import deque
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
BASE = "71e6478cd035ff7a14a520cfdc7f1667bcf4e983"
SEED = 121735
CASES = {
    "repeated": (150000, 150000, 1),
    "random": (150000, 150000, 4),
    "churn": (150000, 4096, 2),
    "count": (12000, 512, 2),
}


def digest(text):
    return hashlib.sha256(text.encode()).hexdigest()


def source(name, revision):
    path = "library_codex/string/" + name + ".py"
    if revision == "working":
        return (ROOT / path).read_text(encoding="utf-8")
    return subprocess.check_output(["git", "show", revision + ":" + path], cwd=ROOT, text=True, encoding="utf-8")


def operations(n, width, alphabet):
    rng = random.Random(SEED)
    result = bytearray()
    for i in range(n):
        front = rng.getrandbits(1)
        if i >= width and (i - width) % 2 == 0:
            result.append(2 + front)
        else:
            result.append(4 * rng.randrange(alphabet) + front)
    return result


def measure(tree, ops, radii, totals):
    answers = []
    kinds = prefixes = suffixes = 0
    for i, code in enumerate(ops, 1):
        if code == 2:
            tree.pop()
        elif code == 3:
            tree.popleft()
        elif code & 1:
            tree.appendleft(code >> 2)
        else:
            tree.append(code >> 2)
        if not totals:
            count, prefix, suffix = tree.query()
            kinds += i * count
            prefixes += i * prefix
            suffixes += i * suffix
        elif radii is None:
            answers.append(tree.palindrome_count)
        else:
            odd, even = radii(list(tree))
            answers.append(sum(odd) + sum(even))
    return answers, kinds, prefixes, suffixes


def worker(case, variant):
    import resource

    module = types.ModuleType(variant)
    exec(compile(sys.stdin.read(), variant + ".py", "exec"), module.__dict__)
    ops = operations(*CASES[case])
    radii = getattr(module, "palindrome_radii", None)
    cls = deque if radii else module.DequePalindromicTree
    gc.collect()
    start = time.perf_counter()
    tree = cls()
    result = measure(tree, ops, radii, case == "count")
    seconds = time.perf_counter() - start
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    final = list(tree) if radii else tree.tolist()
    assert len(final) == CASES[case][1]
    if case == "repeated" and variant == "after":
        assert tree.palindrome_count == len(final) * (len(final) + 1) // 2
    print(json.dumps({"seconds": seconds, "peakKiB": peak,
                      "inputSha256": hashlib.sha256(ops).hexdigest(),
                      "outputSha256": digest(repr((result, final)))}))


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
    sources = {"before": source("DequePalindromicTree", BASE),
               "after": source("DequePalindromicTree", args.revision),
               "manacher": source("Manacher", BASE)}
    report = {
        "baseline": BASE, "revision": args.revision, "command": [sys.executable, *sys.argv],
        "python": sys.version, "platform": platform.platform(), "seed": SEED,
        "affinity": subprocess.check_output(["taskset", "-pc", str(os.getpid())], text=True).strip(),
        "cpu": next(x.split(":", 1)[1].strip() for x in Path("/proc/cpuinfo").read_text().splitlines() if x.startswith("model name")),
        "scriptSha256": digest(Path(__file__).read_text(encoding="utf-8")), "sources": sources,
        "sha256": {name: digest(src) for name, src in sources.items()},
        "timing": "Serial fresh processes; time construction, updates and one query per step. Peak RSS includes input and JIT.",
        "checks": "Final sequence plus index-weighted sums of query triples; count case compares every total instead.",
        "cases": {},
    }
    rng = random.Random(SEED)
    for case, (n, width, alphabet) in CASES.items():
        variants = ["manacher" if case == "count" else "before", "after"]
        runs = {v: [] for v in variants}
        order = []
        for _ in range(args.repeat):
            rng.shuffle(variants)
            for v in variants:
                data = subprocess.check_output([sys.executable, __file__, "--worker", case, v],
                                               cwd=ROOT, text=True, input=sources[v], timeout=90)
                runs[v].append(json.loads(data))
                order.append(v)
        for key in ("inputSha256", "outputSha256"):
            assert len({row[key] for rows in runs.values() for row in rows}) == 1
        medians = {v: {key: statistics.median(r[key] for r in rows)
                       for key in ("seconds", "peakKiB")} for v, rows in runs.items()}
        report["cases"][case] = {"n": n, "maxLength": width, "alphabet": alphabet,
                                 "order": order, "runs": runs, "medians": medians}
        print(case, medians, flush=True)
    if args.output:
        args.output.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
