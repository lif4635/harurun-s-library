import argparse
import hashlib
import json
import platform
import resource
import statistics
import subprocess
import sys
import time
import types
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
SOURCE = "library_codex/tools/check_changed.py"
CASES = {
    "policy": ["AGENTS.md"],
    "metadata": ["library_codex/tools/api_metadata.py"],
    "single_module": ["library_codex/string/LongestCommonSubsequence.py"],
    "multiple_modules": ["library_codex/segment_tree/SegTree.py", "library_codex/convolution/NTT998.py"],
}


def load_planner(variant, revision):
    source = (ROOT / SOURCE).read_text(encoding="utf-8") if variant == "current" else subprocess.check_output(
        ["git", "show", revision + ":" + SOURCE], cwd=ROOT, text=True,
    )
    module = types.ModuleType("planning_" + variant)
    module.__file__ = str(ROOT / SOURCE)
    exec(compile(source, module.__file__, "exec"), module.__dict__)
    return module, hashlib.sha256(source.encode()).hexdigest()


def normalize(value):
    result = [None]
    stack = [(value, result, 0, False)]
    while stack:
        item, parent, key, finish = stack.pop()
        if finish:
            parent[key].sort()
        elif isinstance(item, Path):
            parent[key] = item.relative_to(ROOT).as_posix()
        elif isinstance(item, dict):
            target = {}
            parent[key] = target
            stack.extend((child, target, name, False) for name, child in reversed(list(item.items())))
        elif isinstance(item, (list, set)):
            target = [None] * len(item)
            parent[key] = target
            if isinstance(item, set):
                stack.append((None, parent, key, True))
            stack.extend((child, target, index, False) for index, child in enumerate(item))
        else:
            parent[key] = item
    return result[0]


def input_fingerprint():
    planner, _ = load_planner("current", "")
    paths = sorted(set(planner.source_files().values()) | set((ROOT / "library_codex/verify").rglob("test_*.py")))
    digest = hashlib.sha256()
    for path in paths:
        digest.update(path.relative_to(ROOT).as_posix().encode() + b"\0")
        digest.update(path.read_text(encoding="utf-8").encode() + b"\0")
    return digest.hexdigest()


def worker(case, variant, revision):
    planner, source_hash = load_planner(variant, revision)
    started = time.perf_counter()
    result = planner.plan_for(CASES[case])
    elapsed = time.perf_counter() - started
    return {
        "seconds": elapsed,
        "peakRssKiB": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
        "sourceSha256": source_hash,
        "plan": normalize(result),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--baseline", default="955a26b48c7f746944ffd600ca794a36753b390e")
    parser.add_argument("--repeat", type=int, default=3)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--worker", choices=CASES)
    parser.add_argument("--variant", choices=("baseline", "current"))
    args = parser.parse_args()
    if args.worker:
        print(json.dumps(worker(args.worker, args.variant, args.baseline)))
        return
    if args.repeat < 1:
        parser.error("repeat must be positive")
    stamp = input_fingerprint()
    cpu = next((line.split(":", 1)[1].strip() for line in Path("/proc/cpuinfo").read_text().splitlines() if line.startswith("model name")), "unknown")
    result = {
        "schemaVersion": 1,
        "python": sys.version,
        "platform": platform.platform(),
        "cpu": cpu,
        "baselineRevision": args.baseline,
        "inputSha256": stamp,
        "repeat": args.repeat,
        "cases": {},
    }
    for case, paths in CASES.items():
        samples = {variant: [] for variant in ("baseline", "current")}
        expected = None
        for index in range(args.repeat):
            order = ("baseline", "current") if index % 2 == 0 else ("current", "baseline")
            for variant in order:
                data = json.loads(subprocess.check_output([
                    sys.executable, str(Path(__file__).resolve()), "--worker", case,
                    "--variant", variant, "--baseline", args.baseline,
                ], cwd=ROOT, text=True))
                plan = data.pop("plan")
                if expected is None:
                    expected = plan
                if plan != expected:
                    raise AssertionError((case, variant, "selected checks differ"))
                samples[variant].append(data)
        medians = {variant: statistics.median(item["seconds"] for item in values) for variant, values in samples.items()}
        result["cases"][case] = {"paths": paths, "plan": expected, "samples": samples, "medianSeconds": medians}
        print(case, json.dumps(medians), flush=True)
    if input_fingerprint() != stamp:
        raise AssertionError("inputs changed while measuring")
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
