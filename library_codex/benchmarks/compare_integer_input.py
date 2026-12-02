import argparse
import hashlib
import json
import platform
import statistics
import subprocess
import sys
import tempfile
import time
import types
from array import array
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from library_codex.algorithm.IntegerInput import read_ints

CASES = {
    "positive_array": (1000000, False, "I"),
    "signed_array": (1000000, True, "q"),
    "signed_list": (1000000, True, None),
    "small_list": (1000, True, None),
}
BASELINE = "beed8a30f30d57ebefd3977289247520b1a4a75e"


def old_reader():
    path = "verify/library_checker/drivers/convolution_mod_large.py"
    source = subprocess.check_output(["git", "show", BASELINE + ":" + path], cwd=ROOT, text=True)
    module = types.ModuleType("old_integer_reader")
    exec(compile(source, path, "exec"), module.__dict__)
    return module.read_coefficients, hashlib.sha256(source.encode()).hexdigest()


def digest_values(values):
    digest = hashlib.sha256()
    for start in range(0, len(values), 8192):
        digest.update((" ".join(map(str, values[start:start + 8192])) + " ").encode())
    return digest.hexdigest()


def worker(case, variant, path):
    n, _, code = CASES[case]
    old, old_hash = old_reader() if variant == "old_driver" else (None, None)
    with open(path, "rb") as stream:
        started = time.perf_counter()
        if old is not None:
            values = old(stream, n)
        elif variant == "streaming":
            values = read_ints(stream, n, typecode=code)
        else:
            tokens = stream.read().split()
            values = list(map(int, tokens)) if code is None else array(code, map(int, tokens))
            del tokens
        elapsed = time.perf_counter() - started
    peak = int(next(line.split()[1] for line in Path("/proc/self/status").read_text().splitlines() if line.startswith("VmHWM:")))
    assert len(values) == n
    return {"seconds": elapsed, "peakRssKiB": peak, "resultSha256": digest_values(values), "baselineSourceSha256": old_hash}


def prepare(path, n, signed):
    digest = hashlib.sha256()
    expected = hashlib.sha256()
    with open(path, "wb") as stream:
        for start in range(0, n, 8192):
            values = [(i * 1234567 + 91) % 998244353 for i in range(start, min(n, start + 8192))]
            if signed:
                values = [-v if (start + i) % 2 else v for i, v in enumerate(values)]
            expected.update((" ".join(map(str, values)) + " ").encode())
            data = (" ".join(map(str, values)) + "\n").encode()
            stream.write(data)
            digest.update(data)
    return digest.hexdigest(), expected.hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--repeat", type=int, default=3)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--worker", choices=CASES)
    parser.add_argument("--variant", choices=("streaming", "read_split", "old_driver"))
    parser.add_argument("--input", type=Path)
    args = parser.parse_args()
    if args.worker:
        print(json.dumps(worker(args.worker, args.variant, args.input)))
        return
    if args.repeat < 1:
        parser.error("repeat must be positive")
    cpu = next(line.split(":", 1)[1].strip() for line in Path("/proc/cpuinfo").read_text().splitlines() if line.startswith("model name"))
    source = ROOT / "library_codex/algorithm/IntegerInput.py"
    result = {"schemaVersion": 1, "python": sys.version, "platform": platform.platform(), "cpu": cpu, "sourceSha256": hashlib.sha256(source.read_text().encode()).hexdigest(), "baselineRevision": BASELINE, "repeat": args.repeat, "cases": {}}
    with tempfile.TemporaryDirectory(prefix="integer-input-") as directory:
        for case, (n, signed, code) in CASES.items():
            path = Path(directory) / (case + ".in")
            stamp, expected = prepare(path, n, signed)
            variants = ["read_split", "streaming"] + (["old_driver"] if case == "positive_array" else [])
            samples = {variant: [] for variant in variants}
            for index in range(args.repeat):
                for variant in variants if index % 2 == 0 else variants[::-1]:
                    data = json.loads(subprocess.check_output([sys.executable, str(Path(__file__).resolve()), "--worker", case, "--variant", variant, "--input", str(path)], cwd=ROOT, text=True))
                    assert data["resultSha256"] == expected
                    samples[variant].append(data)
            medians = {variant: statistics.median(item["seconds"] for item in values) for variant, values in samples.items()}
            result["cases"][case] = {"count": n, "signed": signed, "typecode": code, "inputSha256": stamp, "resultSha256": expected, "samples": samples, "medianSeconds": medians}
            print(case, json.dumps(medians), flush=True)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
