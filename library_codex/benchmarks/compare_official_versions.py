import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import statistics
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from library_codex.benchmarks.official_benchmark import runtime_info
from library_codex.benchmarks.official_comparison import measure
from library_codex.tools.check_library_checker import digest, file_digest, load_official, save_json, solution


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("problems", nargs="+")
    parser.add_argument("--base", required=True)
    parser.add_argument("--official", type=Path, required=True)
    parser.add_argument("--case", required=True)
    parser.add_argument("--repeat", type=int, default=5)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if args.repeat < 1 or Path(args.case).name != args.case:
        parser.error("invalid repeat or case")
    problems = load_official(args.official)
    if any(name not in problems for name in args.problems):
        parser.error("unknown problem")
    revision = subprocess.check_output(["git", "rev-parse", "--verify", args.base + "^{commit}"], cwd=ROOT, text=True).strip()
    report = dict(measuredAt=datetime.now(timezone.utc).isoformat(), baselineRevision=revision,
                  currentHead=subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip(),
                  environment=runtime_info(sys.executable), runnerSha256=file_digest(Path(__file__)),
                  upstreamRevision=subprocess.check_output(["git", "-C", str(args.official), "rev-parse", "HEAD"], text=True).strip(),
                  protocol="fresh serial PyPy processes; alternating order; startup, JIT and I/O included; official checker; no affinity or warmup; memory limit not enforced",
                  repeat=args.repeat, complete=False, inputs=[], records=[])
    save_json(args.output, report)
    with tempfile.TemporaryDirectory(prefix="harurun-version-comparison-") as directory:
        temporary = Path(directory)
        for name in args.problems:
            problem = problems[name]
            input_path = problem.basedir / "in" / (args.case + ".in")
            expected_path = problem.basedir / "out" / (args.case + ".out")
            hashes_path = problem.basedir / "hash.json"
            hashes = json.loads(hashes_path.read_text())
            for path in (input_path, expected_path):
                if file_digest(path) != hashes.get(path.name):
                    raise ValueError("official test hash mismatch")
            checker = problem.checker.with_suffix("")
            report["inputs"].append(dict(problem=name, case=args.case, inputSha256=file_digest(input_path),
                expectedSha256=file_digest(expected_path), checkerSha256=file_digest(checker),
                officialHashSha256=file_digest(hashes_path), timeLimitSeconds=float(problem.config["timelimit"])))
            current, _ = solution(name)
            if current is None:
                raise ValueError("missing current solution")
            baseline = subprocess.check_output(["git", "show", revision + ":verify/library_checker/solutions/" + name + ".py"], cwd=ROOT, text=True)
            sources = {"baseline": baseline, "current": current}
            scripts = {}
            for variant, source in sources.items():
                path = temporary / (variant + ".py")
                path.write_text(source)
                scripts[variant] = path
            for repeat in range(args.repeat):
                for variant in ("baseline", "current") if repeat % 2 == 0 else ("current", "baseline"):
                    output = temporary / "actual.out"
                    seconds, rss = measure([sys.executable, str(scripts[variant])], input_path, output,
                                           temporary / "rss.txt", max(30, float(problem.config["timelimit"])))
                    checked = subprocess.run([str(checker), str(input_path), str(output), str(expected_path)], capture_output=True, timeout=30)
                    if checked.returncode:
                        raise ValueError(checked.stderr.decode(errors="replace"))
                    report["records"].append(dict(problem=name, case=args.case, variant=variant, repeat=repeat,
                        seconds=seconds, peakRssKiB=rss, sourceSha256=digest(sources[variant].encode()),
                        outputSha256=file_digest(output), checkerPassed=True,
                        withinTimeLimit=seconds <= float(problem.config["timelimit"])))
                    save_json(args.output, report)
                    print(name, variant, round(seconds, 4), rss, flush=True)
    report["medians"] = []
    for name in args.problems:
        for variant in ("baseline", "current"):
            rows = [r for r in report["records"] if (r["problem"], r["variant"]) == (name, variant)]
            report["medians"].append(dict(problem=name, variant=variant,
                seconds=statistics.median(r["seconds"] for r in rows),
                peakRssKiB=statistics.median(r["peakRssKiB"] for r in rows)))
    report["complete"] = True
    save_json(args.output, report)


if __name__ == "__main__":
    main()
