import os
from pathlib import Path
import subprocess
import sys

import pytest

from library_codex.benchmarks.library_checker_cases import make_case, standalone_source


ROOT = Path(__file__).resolve().parents[2]
PROBLEMS = ("set_xor_min", "vertex_add_subtree_sum", "subtree_dsu", "unionfind")


@pytest.mark.parametrize("problem", PROBLEMS)
def test_standalone_source_ignores_default_encoding(problem, monkeypatch):
    original = Path.read_text
    calls = []

    def read(path, encoding=None, errors=None):
        calls.append(encoding)
        return original(path, encoding=encoding or "cp932", errors=errors)

    monkeypatch.setattr(Path, "read_text", read)
    source = standalone_source(problem)
    assert calls and all(encoding == "utf-8" for encoding in calls)
    assert any(value >= 128 for value in source)
    compile(source, "submission.py", "exec")


@pytest.mark.parametrize("problem", PROBLEMS)
def test_generated_source_matches_with_utf8_mode_disabled(problem, tmp_path):
    env = dict(os.environ, PYTHONUTF8="0", PYTHONCOERCECLOCALE="0", LC_ALL="C")
    script = (
        "import sys\n"
        "assert not sys.flags.utf8_mode\n"
        "from library_codex.benchmarks.library_checker_cases import standalone_source\n"
        "sys.stdout.buffer.write(standalone_source(sys.argv[1]))\n"
    )
    source = subprocess.check_output(
        [sys.executable, "-X", "utf8=0", "-c", script, problem], cwd=ROOT, env=env, timeout=30,
    )
    assert source == standalone_source(problem)
    path = tmp_path / "submission.py"
    path.write_bytes(source)
    name = "vertex_add_subtree_sum" if problem == "subtree_dsu" else problem
    data, expected = make_case(name, 32, "random", 121101)
    actual = subprocess.check_output([sys.executable, "-I", str(path)], input=data, cwd=tmp_path, timeout=20)
    assert actual.split() == expected
