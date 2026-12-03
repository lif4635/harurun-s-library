import argparse
import hashlib
import json
import platform
import statistics
import subprocess
import sys
import time
import types
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
SOURCE = "library_codex/combinatorial_series/StirlingNumbers.py"
BASELINE = "61f8f21b61e63e78dc023520fd145ef472a1d64f"
CASES = {
    "zero": (0, 500000, 998244353),
    "one": (1, 500000, 998244353),
    "two": (2, 500000, 998244353),
    "general_small_k": (927, 500000, 998244353),
    "general_large_k": (113367, 500000, 998244353),
    "near_diagonal": (499936, 500000, 998244353),
    "diagonal": (500000, 500000, 998244353),
    "small": (3, 32, 998244353),
    "other_mod": (2048, 4096, 1000000007),
}


def load_source(variant):
    source = (ROOT / SOURCE).read_text(encoding="utf-8") if variant == "current" else subprocess.check_output(
        ["git", "show", BASELINE + ":" + SOURCE], cwd=ROOT, text=True,
    )
    module = types.ModuleType("stirling_" + variant)
    exec(compile(source, SOURCE, "exec"), module.__dict__)
    return module, hashlib.sha256(source.encode()).hexdigest()


def worker(kind, case, variant):
    module, source_hash = load_source(variant)
    function = getattr(module, "stirling_" + kind + "_column")
    started = time.perf_counter()
    values = function(*CASES[case])
    elapsed = time.perf_counter() - started
    peak = int(next(line.split()[1] for line in Path("/proc/self/status").read_text().splitlines() if line.startswith("VmHWM:")))
    digest = hashlib.sha256()
    for start in range(0, len(values), 8192):
        digest.update((" ".join(map(str, values[start:start + 8192])) + " ").encode())
    return {"seconds": elapsed, "peakRssKiB": peak, "resultSha256": digest.hexdigest(), "sourceSha256": source_hash, "length": len(values)}


def dependencies_stamp():
    from library_codex.tools.build_library_catalog import transitive_internal_dependencies

    paths = transitive_internal_dependencies(ROOT / SOURCE, ROOT / "library_codex")
    return {p.relative_to(ROOT).as_posix(): hashlib.sha256(p.read_text(encoding="utf-8").encode()).hexdigest() for p in sorted(paths)}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--repeat", type=int, default=3)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--worker", choices=CASES)
    parser.add_argument("--kind", choices=("first", "second"))
    parser.add_argument("--variant", choices=("baseline", "current"))
    args = parser.parse_args()
    if args.worker:
        print(json.dumps(worker(args.kind, args.worker, args.variant)))
        return
    if args.repeat < 1:
        parser.error("repeat must be positive")
    stamps = dependencies_stamp()
    cpu = next(line.split(":", 1)[1].strip() for line in Path("/proc/cpuinfo").read_text().splitlines() if line.startswith("model name"))
    result = {"schemaVersion": 1, "python": sys.version, "platform": platform.platform(), "cpu": cpu, "baselineRevision": BASELINE, "dependencies": stamps, "repeat": args.repeat, "cases": {}}
    for kind in ("first", "second"):
        for case, parameters in CASES.items():
            samples = {"baseline": [], "current": []}
            expected = None
            for index in range(args.repeat):
                for variant in ("baseline", "current") if index % 2 == 0 else ("current", "baseline"):
                    data = json.loads(subprocess.check_output([
                        sys.executable, str(Path(__file__).resolve()), "--worker", case,
                        "--kind", kind, "--variant", variant,
                    ], cwd=ROOT, text=True))
                    expected = expected or data["resultSha256"]
                    assert data["resultSha256"] == expected
                    assert data["length"] == parameters[1] + 1
                    samples[variant].append(data)
            medians = {variant: statistics.median(item["seconds"] for item in values) for variant, values in samples.items()}
            result["cases"][kind + "/" + case] = {"parameters": parameters, "inputSha256": hashlib.sha256(json.dumps([kind, *parameters]).encode()).hexdigest(), "samples": samples, "medianSeconds": medians}
            print(kind, case, json.dumps(medians), flush=True)
    assert dependencies_stamp() == stamps
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
