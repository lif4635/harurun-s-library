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
import types
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from library_codex.string.LongestCommonSubsequence import lcs_length, restore_lcs
from library_codex.string.PalindromePartition import PalindromePartition
from library_codex.string.PalindromicTree import PalindromicTree


def suffix_dp(sequence):
    tree = PalindromicTree(sequence)
    dp = [0]
    length, link = tree.length, tree.link
    for end, node in enumerate(tree.suffix_states, 1):
        answer = end
        while length[node] > 0:
            value = dp[end - length[node]] + 1
            if value < answer:
                answer = value
            node = link[node]
        dp.append(answer)
    return dp


def is_subsequence(sequence, text):
    iterator = iter(text)
    return all(any(value == item for item in iterator) for value in sequence)


def inputs(case):
    rng = random.Random(73518)
    if case == "pal_uniform":
        return "a" * 12000
    if case == "pal_periodic":
        return "ab" * 6000
    if case == "pal_random":
        return "".join(chr(97 + rng.randrange(26)) for _ in range(100000))
    if case in ("lcs_sparse_length", "lcs_sparse_restore"):
        n = 20000 if case.endswith("length") else 12000
        a, b = list(range(n)), list(range(n))
        rng.shuffle(a)
        rng.shuffle(b)
        return a, b
    n = 3000
    return tuple("".join(rng.choice("ab") for _ in range(n)) for _ in range(2))


def old_module(revision):
    module = types.ModuleType("lcs_comparison_baseline")
    source = subprocess.check_output(["git", "show", revision + ":library_codex/string/LongestCommonSubsequence.py"], cwd=ROOT, text=True)
    exec(compile(source, "baseline_lcs.py", "exec"), module.__dict__)
    return module


def worker(case, variant, revision):
    data = inputs(case)
    stamp = hashlib.sha256(repr(data).encode()).hexdigest()
    old = old_module(revision) if case == "lcs_default" and variant == "baseline" else None
    start = time.perf_counter()
    if case.startswith("pal_"):
        result = PalindromePartition(data).tolist() if variant == "new" else suffix_dp(data)
    elif case.endswith("restore"):
        result = restore_lcs(*data, sparse=variant == "new")
    elif case == "lcs_default":
        result = lcs_length(*data) if variant == "new" else old.lcs_length(*data)
    else:
        result = lcs_length(*data, sparse=variant == "new")
    seconds = time.perf_counter() - start
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    if case.endswith("restore"):
        assert is_subsequence(result, data[0]) and is_subsequence(result, data[1])
        result = len(result)
    return {"seconds": seconds, "peakRssKiB": rss, "inputHash": stamp, "answerHash": hashlib.sha256(repr(result).encode()).hexdigest()}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--worker", nargs=2)
    parser.add_argument("--repeat", type=int, default=3)
    parser.add_argument("--baseline", default="276df5094c2b72a80a479190e33a954e23e03579")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if args.worker:
        print(json.dumps(worker(*args.worker, args.baseline)))
        return
    if args.repeat < 1 or args.output is None:
        parser.error("positive --repeat and --output required")
    cpu = Path("/proc/cpuinfo").read_text()
    cpu = next((line.split(":", 1)[1].strip() for line in cpu.splitlines() if line.startswith("model name")), platform.processor())
    report = {"python": sys.version, "platform": platform.platform(), "cpu": cpu, "baselineRevision": args.baseline, "timing": "algorithm only including construction; fresh process per sample; process peak RSS", "sourceHashes": {}, "cases": {}}
    for path in ("string/LongestCommonSubsequence.py", "string/PalindromePartition.py", "string/PalindromicTree.py", "benchmarks/compare_string_dp.py"):
        report["sourceHashes"][path] = hashlib.sha256((ROOT / "library_codex" / path).read_bytes()).hexdigest()
    for case in ("pal_uniform", "pal_periodic", "pal_random", "lcs_sparse_length", "lcs_sparse_restore", "lcs_dense_length", "lcs_dense_restore", "lcs_default"):
        samples = {"baseline": [], "new": []}
        for repeat in range(args.repeat):
            for variant in (("baseline", "new") if repeat % 2 == 0 else ("new", "baseline")):
                result = subprocess.run([sys.executable, __file__, "--worker", case, variant, "--baseline", args.baseline], capture_output=True, text=True, check=True)
                samples[variant].append(json.loads(result.stdout))
        assert len({(row["inputHash"], row["answerHash"]) for rows in samples.values() for row in rows}) == 1
        summary = {variant: {"medianSeconds": statistics.median(row["seconds"] for row in rows), "maxRssKiB": max(row["peakRssKiB"] for row in rows), "samples": rows} for variant, rows in samples.items()}
        report["cases"][case] = summary
        print(case, {key: (round(value["medianSeconds"], 6), value["maxRssKiB"]) for key, value in summary.items()}, flush=True)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
