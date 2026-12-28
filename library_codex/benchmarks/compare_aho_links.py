import argparse
from hashlib import sha256
import json
from pathlib import Path
import platform
import random
from statistics import median
import subprocess
import sys
from time import perf_counter

ROOT = Path(__file__).resolve().parents[2]
CASES = ("random_19", "random_11", "almost_single_00", "bfs_00")


def worker(path, variant):
    import resource

    sys.path.insert(0, str(ROOT))
    from library_codex.string.AhoCorasick import AhoCorasick
    from library_codex.string.AhoCorasickLinks import aho_links

    start = perf_counter()
    with path.open("rb") as data:
        count = int(data.readline())
        words = data.read().split()
    read = perf_counter()
    if variant == "general":
        ac = AhoCorasick()
        for word in words:
            ac.add(word)
        added = perf_counter()
        ac.build()
        parent, failure, terminal = ac.parent, ac.failure, ac.pattern_nodes
    else:
        parent, failure, terminal = aho_links(words)
    built = perf_counter()
    build_peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    answer = [str(len(parent))]
    answer.extend(f"{parent[v]} {failure[v]}" for v in range(1, len(parent)))
    answer.append(" ".join(map(str, terminal)))
    output = "\n".join(answer).encode()
    done = perf_counter()
    if len(terminal) != count:
        raise AssertionError(path)
    result = dict(readMs=(read-start)*1000, constructMs=(built-read)*1000,
                  formatMs=(done-built)*1000, buildKiB=build_peak,
                  peakKiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
                  states=len(parent), patterns=count, outputSha256=sha256(output).hexdigest())
    if variant == "general":
        result.update(addMs=(added-read)*1000, buildMs=(built-added)*1000)
    print(json.dumps(result))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--official", type=Path, required=True)
    parser.add_argument("--worker", choices=("general", "links"))
    parser.add_argument("--repeat", type=int, default=3)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if args.worker:
        return worker(args.official, args.worker)
    if args.repeat < 1:
        parser.error("--repeat must be positive")
    files = [ROOT / "library_codex/string" / (s + ".py") for s in ("Trie", "AhoCorasick", "AhoCorasickLinks")]
    report = dict(runtime=sys.version, platform=platform.platform(), seed=92471,
                  sourceSha256={p.name: sha256(p.read_bytes()).hexdigest() for p in files + [Path(__file__)]},
                  cases={})
    rng = random.Random(report["seed"])
    for case in CASES:
        path = args.official / "string/aho_corasick/in" / (case + ".in")
        runs = {"general": [], "links": []}
        order = []
        for _ in range(args.repeat):
            for variant in rng.sample(list(runs), 2):
                cmd = [sys.executable, __file__, "--official", str(path), "--worker", variant]
                runs[variant].append(json.loads(subprocess.check_output(cmd, timeout=60)))
                order.append(variant)
        if len({r["outputSha256"] for rows in runs.values() for r in rows}) != 1:
            raise AssertionError(case)
        medians = {key: {f: round(median(row[f] for row in rows), 3)
                         for f in rows[0] if f.endswith(("Ms", "KiB"))} for key, rows in runs.items()}
        report["cases"][case] = dict(inputSha256=sha256(path.read_bytes()).hexdigest(),
                                     order=order, runs=runs, medians=medians)
        print(case, medians, flush=True)
    if args.output:
        args.output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
