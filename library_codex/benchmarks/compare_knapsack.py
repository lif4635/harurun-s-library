import argparse
import hashlib
import json
import platform
import random
import resource
import statistics
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from library_codex.optimization.BoundedKnapsack import knapsack_bounded
from library_codex.optimization.KnapsackMeetInMiddle import knapsack_mitm


def split_knapsack(weights, values, counts, capacity):
    dp = [None] * (capacity + 1)
    dp[0] = 0
    for w, v, c in zip(weights, values, counts):
        k = 1
        while c:
            take = min(k, c)
            c -= take
            k *= 2
            weight, value = w * take, v * take
            for s in range(capacity, weight - 1, -1):
                old = dp[s - weight]
                if old is not None:
                    candidate = old + value
                    if dp[s] is None or candidate > dp[s]:
                        dp[s] = candidate
    return dp


def enumerate_knapsack(weights, values, capacity):
    middle = len(weights) // 2
    halves = []
    for start, end in ((0, middle), (middle, len(weights))):
        states = [(0, 0)]
        for i in range(start, end):
            w, v = weights[i], values[i]
            states += [(s + w, t + v) for s, t in states if s + w <= capacity]
        states.sort()
        best = 0
        for i, (s, v) in enumerate(states):
            best = max(best, v)
            states[i] = (s, best)
        halves.append(states)
    left, right = halves
    j = len(right) - 1
    answer = 0
    for s, v in left:
        while j >= 0 and s + right[j][0] > capacity:
            j -= 1
        if j >= 0:
            answer = max(answer, v + right[j][1])
    return answer


def data(case):
    rng = random.Random(71209)
    if case == "bounded_many":
        return ([rng.randrange(1, 80) for _ in range(80)], [rng.randrange(-20, 100) for _ in range(80)], [1000] * 80, 60000)
    if case == "bounded_few":
        return ([71 * rng.randrange(1, 10) for _ in range(60)], [rng.randrange(-20, 100) for _ in range(60)], [2] * 60, 20000)
    if case == "mitm_random":
        w = [rng.randrange(10**10, 10**12) for _ in range(36)]
        return w, [rng.randrange(10**8) for _ in w], sum(w) // 2
    w = [1 << i for i in range(36)]
    rng.shuffle(w)
    return w, w[:], sum(w) // 2


def worker(case, variant):
    args = data(case)
    input_hash = hashlib.sha256(repr(args).encode()).hexdigest()
    if case.startswith("bounded"):
        fn = knapsack_bounded if variant == "new" else split_knapsack
    else:
        fn = knapsack_mitm if variant == "new" else enumerate_knapsack
    start = time.perf_counter()
    result = fn(*args)
    elapsed = time.perf_counter() - start
    return {"seconds": elapsed, "peakRssKiB": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss, "checksum": hashlib.sha256(repr(result).encode()).hexdigest(), "inputHash": input_hash}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--worker", nargs=2)
    parser.add_argument("--repeat", type=int, default=3)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if args.worker:
        print(json.dumps(worker(*args.worker)))
        return
    if args.repeat < 1 or args.output is None:
        parser.error("positive --repeat and --output are required")
    report = {"python": sys.version, "platform": platform.platform(), "processor": platform.processor(), "timing": "algorithm only, fresh process per sample; RSS is process peak", "references": ["https://github.com/kemuniku/cplib/blob/f835598fec8e14039cf654a67f0244e0a654d035/src/cplib/utils/knapsack.nim"], "sourceHashes": {}, "cases": {}}
    for relative in ("optimization/BoundedKnapsack.py", "optimization/KnapsackMeetInMiddle.py", "benchmarks/compare_knapsack.py"):
        report["sourceHashes"][relative] = hashlib.sha256((ROOT / "library_codex" / relative).read_bytes()).hexdigest()
    for case in ("bounded_many", "bounded_few", "mitm_random", "mitm_frontier"):
        samples = {"new": [], "baseline": []}
        for repeat in range(args.repeat):
            for variant in (("new", "baseline") if repeat % 2 else ("baseline", "new")):
                completed = subprocess.run([sys.executable, __file__, "--worker", case, variant], capture_output=True, text=True, check=True)
                samples[variant].append(json.loads(completed.stdout))
        assert len({(row["checksum"], row["inputHash"]) for rows in samples.values() for row in rows}) == 1
        result = {variant: {"medianSeconds": statistics.median(row["seconds"] for row in rows), "maxRssKiB": max(row["peakRssKiB"] for row in rows), "samples": rows} for variant, rows in samples.items()}
        report["cases"][case] = result
        print(case, {key: (round(value["medianSeconds"], 4), value["maxRssKiB"]) for key, value in result.items()}, flush=True)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
