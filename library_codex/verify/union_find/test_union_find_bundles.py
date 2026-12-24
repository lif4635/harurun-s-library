from pathlib import Path
import re
import subprocess
import sys

import pytest


@pytest.mark.parametrize("name,code", [
    ("UnionFind", "u=UnionFind(4)\nu.merge(3,0)\nassert u.groups()==[[1],[2],[0,3]]\nu.groups()[0].clear()\nassert u.groups()==[[1],[2],[0,3]]\nassert UnionFind(0).groups()==[]"),
    ("EnumerateUnionFind", "u=EnumerateUnionFind(2)\nu.union(0,1)\nassert sorted(u.members(0))==[0,1]"),
    ("MonoidUnionFind", "u=MonoidUnionFind([2,3],lambda a,b:a+b)\nu.union(0,1)\nassert u.get(0)==5 and u.edges(0)==1"),
    ("ContiguousUnionFind", "u=ContiguousUnionFind(3)\nu.union(0,1)\nu.range_merge(0,3)\nassert u.interval(2)==(0,3)"),
])
def test_standalone_union(name, code, tmp_path, monkeypatch):
    root = Path(__file__).resolve().parents[2]
    monkeypatch.syspath_prepend(str(root / "tools"))
    from build_library_catalog import build_standalone_code
    bundle, dependencies = build_standalone_code(root / "union_find" / (name + ".py"), root)
    assert "from library_codex" not in bundle
    source = tmp_path / "main.py"
    if name in ("UnionFind", "EnumerateUnionFind"):
        article = (root / "docs/articles/union_find" / (name + ".md")).read_text(encoding="utf-8")
        example = "\n".join(re.findall(r"```python\n(.*?)```", article, re.S))
        assert "assert " in example
        code += "\n" + re.sub(r"(?m)^from library_codex.*$", "", example)
    source.write_text(bundle + "\n" + code, encoding="utf-8")
    subprocess.run([sys.executable, "-I", str(source)], cwd=tmp_path, check=True, timeout=10)
