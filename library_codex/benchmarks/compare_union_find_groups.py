import argparse
import hashlib
import json
import os
from pathlib import Path
import platform
import random
import resource
import statistics
import subprocess
import sys
import time
import types


ROOT = Path(__file__).resolve().parents[2]
SOURCE = "library_codex/union_find/UnionFind.py"
CASES = ("singletons", "pairs", "blocks", "connected", "balanced", "shuffled", "small")
BASELINE = "693bfebd7c9edc024736dbe061e2e2cda45309ad"


def read_source(revision):
    if revision == "working":
        return (ROOT / SOURCE).read_text(encoding="utf-8")
    return subprocess.check_output(["git", "show", revision + ":" + SOURCE], cwd=ROOT, text=True, encoding="utf-8")


def make_tree(cls, case, n):
    tree = cls(n)
    vertices = list(range(n))
    if case == "shuffled":
        random.Random(121019).shuffle(vertices)
    block = {"singletons": 1, "pairs": 2, "blocks": 64, "connected": n,
             "balanced": n, "shuffled": 64, "small": 8}[case]
    for left in range(0, n, block):
        right = min(n, left + block)
        step = 1
        while step < right - left:
            for i in range(left, right - step, 2 * step):
                tree.merge(vertices[i], vertices[i + step])
            step *= 2
    if case == "connected":
        for vertex in vertices:
            tree.find(vertex)
    return tree


def worker(args):
    source = read_source(args.revision)
    if args.variant == "shared":
        start = source.index("    def groups(self):")
        end = source.index("    def __str__", start)
        source = source[:start] + (
            "    def groups(self):\n"
            "        empty = []\n"
            "        result = [[] if size < 0 else empty for size in self.parent]\n"
            "        for node in range(self.n):\n"
            "            result[self.find(node)].append(node)\n"
            "        return [group for group in result if group]\n\n"
        ) + source[end:]
    module = types.ModuleType("bench_union_find")
    exec(compile(source, SOURCE, "exec"), module.__dict__)
    n = 32 if args.case == "small" else args.size
    iterations = 2000 if args.case == "small" else 5
    tree = make_tree(module.UnionFind, args.case, n)
    parent = tree.parent[:]
    input_hash = hashlib.sha256(repr((parent, iterations)).encode()).hexdigest()
    started = time.perf_counter()
    for _ in range(iterations):
        tree.parent = parent[:]
        result = tree.groups()
        del result
    seconds = time.perf_counter() - started
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    result = tree.groups()
    assert sum(map(len, result)) == n
    assert all(group == sorted(group) for group in result)
    assert [tree.find(group[0]) for group in result] == [i for i, p in enumerate(parent) if p < 0]
    print(json.dumps({"seconds": seconds, "peakRssKiB": peak, "n": n,
                      "iterations": iterations, "components": tree.component_count,
                      "inputSha256": input_hash,
                      "outputSha256": hashlib.sha256(repr(result).encode()).hexdigest(),
                      "sourceSha256": hashlib.sha256(source.encode()).hexdigest()}))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--baseline", default=BASELINE)
    parser.add_argument("--size", type=int, default=262144)
    parser.add_argument("--repeat", type=int, default=5)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--cases", nargs="+", choices=CASES, default=CASES)
    parser.add_argument("--case", choices=CASES)
    parser.add_argument("--revision", default="working")
    parser.add_argument("--variant", choices=("source", "shared"), default="source")
    args = parser.parse_args()
    if args.size < 1 or args.repeat < 1:
        parser.error("size and repeat must be positive")
    if args.case:
        worker(args)
        return
    report = {
        "python": sys.version, "executable": sys.executable, "platform": platform.platform(),
        "cpu": next(line.split(":", 1)[1].strip() for line in Path("/proc/cpuinfo").read_text().splitlines() if line.startswith("model name")),
        "cpuAffinity": subprocess.check_output(["taskset", "-pc", str(os.getpid())], text=True).strip(),
        "baseline": args.baseline,
        "workingBase": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip(),
        "command": [sys.executable, *sys.argv],
        "benchmarkSha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "timing": "Five groups calls, each starting from the same parent array, including parent copy, JIT and result deletion. Small case uses 2000 calls. Excludes construction, startup, source loading and hashes. RSS is whole worker before output validation.",
        "cases": {},
    }
    rng = random.Random(121020)
    for case in args.cases:
        runs = {"before": [], "after": [], "shared": []}
        execution_order = []
        for _ in range(args.repeat):
            order = [("before", args.baseline, "source"), ("after", "working", "source"),
                     ("shared", args.baseline, "shared")]
            rng.shuffle(order)
            for label, revision, variant in order:
                command = [sys.executable, __file__, "--case", case, "--revision", revision,
                           "--variant", variant, "--size", str(args.size)]
                start = time.perf_counter()
                result = json.loads(subprocess.check_output(command, cwd=ROOT, text=True, timeout=120))
                result["wallSeconds"] = time.perf_counter() - start
                runs[label].append(result)
                execution_order.append(label)
        assert len({r["inputSha256"] for rows in runs.values() for r in rows}) == 1
        assert len({r["outputSha256"] for rows in runs.values() for r in rows}) == 1
        medians = {label: {key: statistics.median(r[key] for r in rows)
                          for key in ("seconds", "wallSeconds", "peakRssKiB")}
                   for label, rows in runs.items()}
        report["cases"][case] = {"runs": runs, "executionOrder": execution_order, "medians": medians}
        print(case, json.dumps(medians), flush=True)
    if args.output:
        args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
