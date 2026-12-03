import argparse
import hashlib
import json
import platform
import shutil
import statistics
import subprocess
import sys
import tempfile
import time
import types
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
SOURCE = "library_codex/tools/build_library_catalog.py"
BASELINE = "5270c50899b7ed16ad8fff177630bcb0fe4587bc"
CASES = ("add", "remove", "rename", "dependency", "unchanged")


def load_builder(path):
    module = types.ModuleType("catalog_builder")
    module.__file__ = str(path)
    exec(compile(path.read_text(encoding="utf-8"), str(path), "exec"), module.__dict__)
    return module


def write_module(root, name, dependency=None, value=1):
    source = f'def probe():\n    return {value}\n'
    if dependency:
        source = f'from library_codex.algorithm.{dependency} import probe as previous\n\ndef probe():\n    return previous() + 1\n'
    files = {
        f"algorithm/{name}.py": source,
        f"docs/api/algorithm/{name}.md": f"# `library_codex.algorithm.{name}`\n\n整数を返す。\n\n## Functions\n\n| signature | 用途 | 引数 | 返り値 | 計算量 |\n| --- | --- | --- | --- | --- |\n| `probe()` | 整数を返す。 | なし | int — 計算した整数。 | O(1) |\n",
        f"docs/articles/algorithm/{name}.md": "# 検査用の整数\n\n## 主な機能\n\n整数を返す。\n\n## 使い方\n\n`probe()`で取得する。\n",
    }
    for relative, content in files.items():
        path = root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")


def remove_module(root, name):
    for relative in (f"algorithm/{name}.py", f"docs/api/algorithm/{name}.md", f"docs/articles/algorithm/{name}.md"):
        (root / relative).unlink()


def mutate(root, case):
    if case == "add":
        write_module(root, "CatalogAdded")
    elif case == "remove":
        remove_module(root, "CatalogProbe")
        write_module(root, "CatalogConsumer", value=2)
    elif case == "rename":
        remove_module(root, "CatalogProbe")
        write_module(root, "CatalogRenamed")
        write_module(root, "CatalogConsumer", "CatalogRenamed")
    elif case == "dependency":
        write_module(root, "CatalogProbe", value=3)


def normalized(data):
    return {key: value for key, value in data.items() if key not in {
        "generatedAt", "sourceFingerprint", "generatorFingerprint", "inputStamp",
    }}


def prepare_fixture(root, builder_source, size=4):
    tools = root / "tools"
    tools.mkdir(parents=True)
    (tools / "build_library_catalog.py").write_text(builder_source, encoding="utf-8")
    (tools / "category_config.py").write_text('CATEGORY_LABELS = {"algorithm": "アルゴリズム"}\nCATEGORY_DOMAINS = {"algorithm": "algorithm"}\nDOMAIN_LABELS = {"algorithm": "Algorithms"}\n', encoding="utf-8")
    (tools / "api_metadata.py").write_text("PROTOCOL_METHODS = set()\n", encoding="utf-8")
    (root / "README.md").write_text("", encoding="utf-8")
    for index in range(size):
        write_module(root, f"Example{index}", value=index)
    write_module(root, "CatalogProbe")
    write_module(root, "CatalogConsumer", "CatalogProbe")
    (root / "docs/articles/legacy_modules.txt").write_text("", encoding="utf-8")
    return load_builder(tools / "build_library_catalog.py")


def worker(snapshot, case, variant, baseline_source):
    with tempfile.TemporaryDirectory(prefix="catalog-worker-") as directory:
        root = Path(directory) / "library_codex"
        shutil.copytree(snapshot, root)
        path = root / "tools/build_library_catalog.py"
        if variant == "baseline":
            path.write_text(baseline_source.read_text(encoding="utf-8"), encoding="utf-8")
        builder = load_builder(path)
        output = root / "library-catalog.json"
        before, _ = builder.build_catalog(root, output)
        builder.write_catalog_atomic(output, before, root)
        mutate(root, case)
        started = time.perf_counter()
        data, reparsed = builder.build_catalog(root, output)
        elapsed = time.perf_counter() - started
        peak = int(next(line.split()[1] for line in Path("/proc/self/status").read_text().splitlines() if line.startswith("VmHWM:")))
        full, _ = builder.build_catalog(root, root / "absent.json", force_full=True)
        assert normalized(data) == normalized(full)
        digest = hashlib.sha256(json.dumps(normalized(data), ensure_ascii=False, sort_keys=True).encode()).hexdigest()
        return {"seconds": elapsed, "peakRssKiB": peak, "reparsed": reparsed, "modules": len(data["modules"]), "resultSha256": digest}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--repeat", type=int, default=3)
    parser.add_argument("--cases", nargs="+", choices=CASES, default=CASES)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--worker", choices=CASES)
    parser.add_argument("--variant", choices=("baseline", "current"))
    parser.add_argument("--snapshot", type=Path)
    parser.add_argument("--baseline-source", type=Path)
    args = parser.parse_args()
    if args.worker:
        print(json.dumps(worker(args.snapshot, args.worker, args.variant, args.baseline_source)))
        return
    if args.repeat < 1:
        parser.error("repeat must be positive")
    builder = load_builder(ROOT / SOURCE)
    root = ROOT / "library_codex"
    builder.load_configuration(root)
    paths = builder.catalog_input_paths(root)
    stamp = builder.hash_paths(paths, ROOT)
    old_source = subprocess.check_output(["git", "show", BASELINE + ":" + SOURCE], cwd=ROOT, text=True)
    result = {"schemaVersion": 1, "python": sys.version, "platform": platform.platform(), "cpu": platform.processor(), "inputSha256": stamp, "baselineRevision": BASELINE, "baselineSourceSha256": hashlib.sha256(old_source.encode()).hexdigest(), "sourceSha256": hashlib.sha256((ROOT / SOURCE).read_text(encoding="utf-8").encode()).hexdigest(), "repeat": args.repeat, "cases": {}}
    with tempfile.TemporaryDirectory(prefix="catalog-comparison-") as directory:
        snapshot = Path(directory) / "snapshot"
        for path in paths:
            target = snapshot / path.relative_to(root)
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(path, target)
        write_module(snapshot, "CatalogProbe")
        write_module(snapshot, "CatalogConsumer", "CatalogProbe")
        baseline = Path(directory) / "baseline.py"
        baseline.write_text(old_source, encoding="utf-8")
        for case in args.cases:
            samples = {"baseline": [], "current": []}
            expected = None
            for index in range(args.repeat):
                for variant in ("baseline", "current") if index % 2 == 0 else ("current", "baseline"):
                    command = [sys.executable, str(Path(__file__).resolve()), "--worker", case, "--variant", variant, "--snapshot", str(snapshot), "--baseline-source", str(baseline)]
                    sample = json.loads(subprocess.check_output(command, text=True))
                    expected = expected or sample["resultSha256"]
                    assert sample["resultSha256"] == expected
                    samples[variant].append(sample)
            result["cases"][case] = {"samples": samples, "medianSeconds": {key: statistics.median(sample["seconds"] for sample in values) for key, values in samples.items()}}
            print(case, json.dumps(result["cases"][case]["medianSeconds"]), flush=True)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
