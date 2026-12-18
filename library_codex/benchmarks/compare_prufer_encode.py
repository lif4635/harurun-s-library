import argparse
from array import array
import hashlib
import inspect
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
SOURCE = "library_codex/tree/PruferCode.py"
BASELINE = "d4c3b4c6ee8125047c9a457bc4eb7da84bcd5314"
CASES = ("path", "star", "last_star", "balanced", "random", "permuted", "extended", "small")
SEED = 121819


def queue_encode(tree, extended):
    n = len(tree)
    if n <= 1:
        if n and tree[0]:
            raise ValueError("graph must be a tree")
        return [0] if n and extended else []
    parent = [-1] * n
    parent[-1] = -2
    code = [n - 1]
    for vertex in code:
        back = parent[vertex]
        for other in tree[vertex]:
            if not 0 <= other < n:
                raise ValueError("vertex is out of range")
            if other == back:
                back = -2
            elif parent[other] == -1:
                parent[other] = vertex
                code.append(other)
            else:
                raise ValueError("graph must be a tree")
        if back != -2:
            raise ValueError("missing reverse edge")
    if len(code) != n:
        raise ValueError("graph must be connected")
    degree = list(map(len, tree))
    pointer = leaf = -1
    for i in range(n - 2):
        if leaf == -1:
            pointer = leaf = degree.index(1, pointer + 1)
        vertex = parent[leaf]
        code[i] = vertex
        degree[vertex] -= 1
        leaf = vertex if vertex < pointer and degree[vertex] == 1 else -1
    code.pop()
    if extended:
        code[-1] = n - 1
    else:
        code.pop()
    return code


def worker(case):
    import resource

    source = json.load(sys.stdin)
    mod = types.ModuleType("prufer")
    exec(compile(source, SOURCE, "exec"), mod.__dict__)
    encode = mod.prufer_encode_extended if case == "extended" else mod.prufer_encode
    rng = random.Random(SEED)
    n = 16 if case == "small" else 400000
    tree = [[] for _ in range(n)]
    edges = array("I")
    for v in range(1, n):
        if case == "path":
            u = v - 1
        elif case in ("star", "last_star"):
            u = 0
        elif case == "balanced":
            u = (v - 1) // 2
        else:
            u = rng.randrange(v)
        if case == "permuted":
            u, v = u * 100003 % n, v * 100003 % n
        elif case == "last_star":
            u, v = n - 1, v - 1
        tree[v].append(u)
        tree[u].append(v)
        edges.append(u)
        edges.append(v)
    input_hash = hashlib.sha256(edges).hexdigest()
    del edges
    count = 20000 if case == "small" else 1
    start = time.perf_counter()
    for _ in range(count):
        code = encode(tree)
    elapsed = time.perf_counter() - start
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    print(json.dumps(dict(seconds=elapsed, peakRssKiB=peak, inputSha256=input_hash,
                          outputSha256=hashlib.sha256(array("I", code)).hexdigest())))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--case", choices=CASES)
    parser.add_argument("--repeat", type=int, default=5)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if args.case:
        worker(args.case)
        return
    before = subprocess.check_output(["git", "show", BASELINE + ":" + SOURCE], cwd=ROOT, text=True, encoding="utf-8")
    current = (ROOT / SOURCE).read_text(encoding="utf-8")
    queue = inspect.getsource(queue_encode).replace("queue_encode", "_encode")
    trial = current[:current.index("def _encode")] + queue + "\n\n" + current[current.index("def prufer_encode("):]
    sources = {"before": before, "queue": trial, "leaf": current}
    report = {"baseline": BASELINE, "python": sys.version, "platform": platform.platform(),
              "cpu": next(line.split(":", 1)[1].strip() for line in Path("/proc/cpuinfo").read_text().splitlines() if line.startswith("model name")),
              "affinity": subprocess.check_output(["taskset", "-pc", str(os.getpid())], text=True).strip(),
              "command": [sys.executable, *sys.argv], "benchmarkSha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              "sources": sources, "seed": SEED,
              "timing": "Encode with JIT, excluding startup, tree generation and digest. Process peak includes input. N=400000, small N=16 x 20000.", "cases": {}}
    rng = random.Random(SEED)
    for case in CASES:
        names = tuple(sources)
        runs = {v: [] for v in names}
        order = []
        for _ in range(args.repeat):
            variants = list(names)
            rng.shuffle(variants)
            for variant in variants:
                row = json.loads(subprocess.check_output([sys.executable, __file__, "--case", case],
                                                        input=json.dumps(sources[variant]), cwd=ROOT, text=True, timeout=120))
                runs[variant].append(row)
                order.append(variant)
        for key in ("inputSha256", "outputSha256"):
            assert len({row[key] for rows in runs.values() for row in rows}) == 1
        medians = {v: {key: statistics.median(row[key] for row in rows) for key in ("seconds", "peakRssKiB")} for v, rows in runs.items()}
        report["cases"][case] = {"runs": runs, "order": order, "medians": medians}
        print(case, json.dumps(medians), flush=True)
    if args.output:
        args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
