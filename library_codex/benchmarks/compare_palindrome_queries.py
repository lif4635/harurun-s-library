import argparse
from array import array
import gc
from hashlib import sha256
import json
from pathlib import Path
import platform
from random import Random
from statistics import median
import subprocess
import sys
from time import perf_counter


ROOT = Path(__file__).resolve().parents[2]
SEED = 122819
BASE = 1473762503198495387
CASES = {
    "random": (200000, 200000),
    "short": (200000, 200000),
    "few": (200000, 64),
    "long": (4096, 8192),
}


def data(case):
    n, q = CASES[case]
    rng = Random(SEED)
    if case == "long":
        return "a" * n, rng.choices(range(n // 4 + 1), k=q), rng.choices(range(3 * n // 4, n + 1), k=q)
    text = "".join(rng.choices("abcd", k=n))
    if case == "short":
        left = rng.choices(range(n - 7), k=q)
        return text, left, [i + d for i, d in zip(left, rng.choices(range(9), k=q))]
    left = rng.choices(range(n + 1), k=q)
    right = rng.choices(range(n + 1), k=q)
    for i in range(q):
        if left[i] > right[i]:
            left[i], right[i] = right[i], left[i]
    return text, left, right


def direct(text, left, right):
    right -= 1
    while left < right:
        if text[left] != text[right]:
            return False
        left += 1
        right -= 1
    return True


def worker(case, variant):
    import resource

    sys.path.insert(0, str(ROOT))
    from library_codex.string.Manacher import PalindromeQuery
    from library_codex.string.RollingHash import ReversibleRollingHash

    text, left, right = data(case)
    gc.collect()
    start = perf_counter()
    if variant == "manacher":
        table = PalindromeQuery(text)
    elif variant == "hash":
        table = ReversibleRollingHash(text, base=BASE)
    built = perf_counter()
    if variant == "manacher":
        answer = [table.is_palindrome(l, r) for l, r in zip(left, right)]
    elif variant == "hash":
        answer = [table.get(l, r) == table.reverse_get(l, r) for l, r in zip(left, right)]
    else:
        answer = [direct(text, l, r) for l, r in zip(left, right)]
    end = perf_counter()
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    inputs = sha256(text.encode())
    inputs.update(array("I", left).tobytes())
    inputs.update(array("I", right).tobytes())
    print(json.dumps(dict(buildMs=1000 * (built - start), queryMs=1000 * (end - built),
                          totalMs=1000 * (end - start), peakKiB=peak, matches=sum(answer),
                          inputSha256=inputs.hexdigest(), outputSha256=sha256(bytes(answer)).hexdigest())))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--repeat", type=int, default=5)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--worker", nargs=2)
    args = parser.parse_args()
    if args.worker:
        return worker(*args.worker)
    if args.repeat < 1:
        parser.error("--repeat must be positive")
    files = [ROOT / "library_codex/string" / name for name in ("Manacher.py", "RollingHash.py")]
    cpu = next(line.split(":", 1)[1].strip() for line in Path("/proc/cpuinfo").read_text().splitlines()
               if line.startswith("model name"))
    report = dict(runtime=sys.version, platform=platform.platform(), cpu=cpu, seed=SEED,
                  hashBase=BASE, repeat=args.repeat, command=[sys.executable, *sys.argv],
                  sourceSha256={p.name: sha256(p.read_bytes()).hexdigest() for p in files + [Path(__file__)]},
                  timing="Serial fresh processes. Build and query include JIT but not imports, input generation or checks. RSS includes input.",
                  cases={})
    rng = Random(SEED)
    for case, (n, q) in CASES.items():
        runs = {"direct": [], "hash": [], "manacher": []}
        order = []
        for _ in range(args.repeat):
            for variant in rng.sample(list(runs), len(runs)):
                cmd = [sys.executable, __file__, "--worker", case, variant]
                runs[variant].append(json.loads(subprocess.check_output(cmd, timeout=60)))
                order.append(variant)
        for key in ("inputSha256", "outputSha256"):
            if len({row[key] for rows in runs.values() for row in rows}) != 1:
                raise AssertionError((case, key))
        medians = {v: {k: round(median(row[k] for row in rows), 4)
                       for k in ("buildMs", "queryMs", "totalMs", "peakKiB")} for v, rows in runs.items()}
        report["cases"][case] = dict(n=n, q=q, order=order, runs=runs, medians=medians)
        print(case, medians, flush=True)
    if args.output:
        args.output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
