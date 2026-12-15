import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from library_codex.benchmarks.compare_heap_compaction import BASELINE, ROOT, SOURCE, source_for
from library_codex.benchmarks.official_benchmark import runtime_info
from library_codex.benchmarks.official_comparison import compare
from library_codex.tools.check_library_checker import load_official


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--official", type=Path, required=True)
    parser.add_argument("--repeat", type=int, default=5)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    name = "double_ended_priority_queue"
    problem = load_official(args.official)[name]
    base = subprocess.check_output(["git", "show", BASELINE + ":" + SOURCE], cwd=ROOT, text=True, encoding="utf-8")
    driver = (ROOT / "verify/library_checker/drivers" / (name + ".py")).read_text(encoding="utf-8")
    driver = driver.replace("from library_codex.sequence_structure.ErasableHeap import ErasableHeap", "")
    sources = {v: source_for(base, v) + "\n" + driver for v in ("before", "sorted", "sorted8")}
    with tempfile.TemporaryDirectory(prefix="heap-compaction-comparison-") as directory:
        directory = Path(directory)
        snapshot = directory / "snapshot.json"
        snapshot.write_text(json.dumps({"problem": name, "language": "pypy3", "submissions": []}), encoding="utf-8")
        variants = []
        for label, source in sources.items():
            path = directory / (label + ".py")
            path.write_text(source, encoding="utf-8")
            variants.append(label + "=" + str(path))
        compare(argparse.Namespace(snapshot=snapshot, reviewed=[], problem=problem.basedir,
            cases=["random_n_max_q_max_many_pop_00", "random_n_max_q_max_many_pop_01", "random_n_max_q_max_small_value_00"],
            variant=variants, python=sys.executable, repeat=args.repeat, seed=121512, timeout=30, output=args.output))
    report = json.loads(args.output.read_text(encoding="utf-8"))
    report.update(environment=runtime_info(sys.executable), baseline=BASELINE, sources=sources,
        benchmarkSha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(), command=[sys.executable, *sys.argv])
    args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
