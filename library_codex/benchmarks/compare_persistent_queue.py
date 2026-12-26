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
MODULE = "library_codex/sequence_structure/PersistentQueue.py"
BASE = "ae8800eb8adb73809a88d37df9dd89a2cab25ba7"
SEED = 122703
N = 200000
CASES = ("append", "drain", "branch", "versions", "window", "refill", "peek", "branch_pop")


def digest(value):
    return sha256(value.encode()).hexdigest()


def data(case):
    rng = Random(SEED)
    if case == "branch":
        return [rng.randrange(1, N + 1) for _ in range(N)]
    if case == "versions":
        return [rng.randrange(i + 1) for i in range(N)]
    if case in ("peek", "branch_pop"):
        return [rng.randrange(N + 1, 2 * N) for _ in range(N)]
    return []


def worker(case):
    import resource

    module = ModuleType("queue_bench")
    exec(compile(sys.stdin.read(), MODULE, "exec"), module.__dict__)
    bases = data(case)
    q = module.PersistentQueue()
    initial = N if case in ("drain", "branch", "peek", "branch_pop") else 4096 if case == "window" else 0
    for i in range(initial):
        q.append(i)
    if case in ("peek", "branch_pop"):
        for _ in range(N - 1):
            q.popleft()
    answers = []
    gc.collect()
    start = time.perf_counter()
    if case == "append":
        for i in range(N):
            q.append(i)
    elif case == "drain":
        for i in range(N):
            answers.append(q.front())
            q.popleft()
    elif case in ("branch", "branch_pop"):
        for i, base in enumerate(bases):
            v = q.append(i + N, base)
            answers.append(q.front(v))
    elif case == "versions":
        for i, base in enumerate(bases):
            if base and i % 4 == 0 and q.length[base]:
                answers.append(q.front(base))
                q.popleft(base)
            else:
                q.append(i, base)
    elif case == "window":
        for i in range(N):
            q.append(i + initial)
            answers.append(q.front())
            q.popleft()
    elif case == "refill":
        for i in range(N):
            q.append(i)
            answers.append(q.front())
            q.popleft()
    else:
        for base in bases:
            answers.append(q.front(base))
    elapsed = time.perf_counter() - start
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    if case == "versions":
        snapshots = [()]
        expected = []
        for i, base in enumerate(bases):
            row = snapshots[base]
            if i % 4 == 0 and row:
                expected.append(row[0])
                snapshots.append(row[1:])
            else:
                snapshots.append(row + (i,))
        assert q.length == list(map(len, snapshots))
        assert all(q.front(i) == row[0] for i, row in enumerate(snapshots) if row)
    elif case == "branch":
        expected = [0] * N
        assert q.length[N+1:] == [i + 1 for i in bases]
    elif case == "append":
        expected = []
        assert len(q) == N and q.front() == 0 and q.front(1) == 0
    elif case in ("peek", "branch_pop"):
        expected = [v - N for v in bases]
    else:
        expected = list(range(N))
        assert len(q) == (initial if case == "window" else 0)
    assert answers == expected
    print(json.dumps(dict(seconds=elapsed, peakKiB=peak, versions=len(q.length),
                          inputSha256=digest(repr((case, N, initial, bases))),
                          outputSha256=digest(repr((answers, q.length))))))


def sources(revision):
    def read(ref):
        if ref == "working":
            return (ROOT / MODULE).read_text(encoding="utf-8")
        return subprocess.check_output(["git", "show", ref + ":" + MODULE], cwd=ROOT,
                                       text=True, encoding="utf-8")

    before = read(BASE)
    current = read(revision)
    plain = current.replace('"head", ', "").replace("        self.head = [0]\n", "")
    plain = plain.replace("        self.head.append(self.head[version] if parent else len(self.value))\n", "")
    plain = plain.replace("        self.head.append(0)\n", "")
    start = plain.index("        node = self.head[version]")
    end = plain.index("    def back", start)
    plain = plain[:start] + """        length = self.length[version]
        if not length:
            raise IndexError("front from empty PersistentQueue")
        node = self._ancestor(self.tail[version], length - 1)
        return self.value[node - 1]

""" + plain[end:]
    return {"before": before, "jump": plain, "cached": current}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--worker", choices=CASES)
    parser.add_argument("--case", choices=CASES, action="append")
    parser.add_argument("--repeat", type=int, default=5)
    parser.add_argument("--revision", default="working")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if args.worker:
        return worker(args.worker)
    if args.repeat < 1:
        parser.error("--repeat must be positive")
    versions = sources(args.revision)
    report = {
        "baseline": BASE, "revision": args.revision, "command": [sys.executable, *sys.argv],
        "seed": SEED, "python": sys.version, "platform": platform.platform(),
        "cpu": next(line.split(":", 1)[1].strip() for line in Path("/proc/cpuinfo").read_text().splitlines()
                    if line.startswith("model name")),
        "scriptSha256": digest(Path(__file__).read_text(encoding="utf-8")),
        "sources": versions, "sha256": {k: digest(v) for k, v in versions.items()}, "cases": {},
    }
    rng = Random(SEED)
    for case in args.case or CASES:
        order = []
        variants = list(versions)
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
        medians = {v: [round(1000 * median(r["seconds"] for r in rows), 3),
                       median(r["peakKiB"] for r in rows)] for v, rows in runs.items()}
        report["cases"][case] = dict(size=N,
                                     order=order, runs=runs, medianMsKiB=medians)
        print(case, medians, flush=True)
    if args.output:
        args.output.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
