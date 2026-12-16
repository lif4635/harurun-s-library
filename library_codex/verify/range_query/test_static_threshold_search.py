from operator import ge, gt, le, lt
from pathlib import Path
import random
import re
import subprocess
import sys

import pytest

from library_codex.range_query.StaticThresholdSearch import StaticThresholdSearch


def test_random_queries_against_linear_search():
    rng = random.Random(142693)
    for n in (0, 1, 2, 7, 15, 16, 17, 31, 32, 33, 63, 64, 65, 127, 128, 129, 257, 513):
        values = [rng.randrange(-5, 6) for _ in range(n)]
        for smaller in (False, True):
            table = StaticThresholdSearch(values, smaller=smaller)
            for strict in (False, True):
                accept = ((ge, gt), (le, lt))[smaller][strict]
                for _ in range(40):
                    l, r = sorted((rng.randrange(n + 1), rng.randrange(n + 1)))
                    x = rng.randrange(-6, 7)
                    hits = [i for i, value in enumerate(values) if accept(value, x)]
                    first = next((i for i in hits if i >= l), n)
                    last = next((i for i in reversed(hits) if i < r), n)
                    assert table.next(l, x, strict) == first
                    assert table.prev(r, x, strict) == last
                    assert table.first(l, r, x, strict) == (first if first < r else n)
                    assert table.last(l, r, x, strict) == (last if last >= l else n)


def test_sparse_hits_across_blocks_and_partial_tail():
    n = 2051
    positions = [0, 63, 64, 127, 128, 512, 1023, 2048, n - 1]
    for sign in (1, -1):
        values = [0] * n
        x = sign * 10**40
        for i in positions:
            values[i] = x
        table = StaticThresholdSearch(values, smaller=sign < 0)
        for i in range(n + 1):
            assert table.next(i, x) == next((j for j in positions if j >= i), n)
            assert table.prev(i, x) == next((j for j in reversed(positions) if j < i), n)
        assert table.first(129, 2048, 0, strict=True) == 512
        assert table.last(129, 2048, 0, strict=True) == 1023
        assert table.first(129, 512, x) == table.last(129, 512, x) == n
        assert table.next(0, x, strict=True) == table.prev(n, x, strict=True) == n


def test_less_than_only():
    class Key:
        def __init__(self, value):
            self.value = value

        def __lt__(self, other):
            return self.value < other.value

    for sign in (1, -1):
        values = [Key(sign * v) for v in [1] * 300 + [2, 3, 2] + [1] * 180]
        table = StaticThresholdSearch(values, smaller=sign < 0)
        assert table.next(0, Key(2 * sign)) == 300
        assert table.prev(len(table), Key(2 * sign)) == 302
        assert table.first(0, 480, Key(2 * sign), strict=True) == 301
        assert table.last(0, 480, Key(2 * sign), strict=True) == 301


def test_boundaries_snapshot_and_display():
    for values in ([], [4], [4] * 130):
        n = len(values)
        table = StaticThresholdSearch(values)
        values.clear()
        table.tolist().clear()
        assert len(table) == n
        assert table.tolist() == [4] * n
        assert str(table) == str([4] * n)
        assert repr(table) == f"StaticThresholdSearch({[4] * n}, smaller=False)"
        assert table.next(0, 4) == 0
        assert table.prev(n, 4) == (n - 1 if n else n)
        assert table.next(n, 4) == table.prev(0, 4) == n
        assert table.first(0, 0, 4) == table.last(n, n, 4) == n
        for find in (table.next, table.prev):
            for i in (-1, n + 1):
                with pytest.raises(IndexError):
                    find(i, 4)
        for find in (table.first, table.last):
            for l, r in ((-1, n), (0, n + 1), (1, 0)):
                with pytest.raises(IndexError):
                    find(l, r, 4)


def test_standalone(tmp_path):
    from library_codex.tools.build_library_catalog import build_standalone_code

    root = Path(__file__).resolve().parents[2]
    source, _ = build_standalone_code(root / "range_query/StaticThresholdSearch.py", root)
    assert "from library_codex" not in source
    script = tmp_path / "threshold.py"
    article = (root / "docs/articles/range_query/StaticThresholdSearch.md").read_text(encoding="utf-8")
    examples = "\n".join(re.findall(r"```python\n(.*?)```", article, re.S))
    assert "high.next" in examples and "low.first" in examples
    exec(examples, {})
    script.write_text(source + "\n" + re.sub(r"(?m)^from library_codex.*$", "", examples), encoding="utf-8")
    subprocess.run([sys.executable, "-I", str(script)], cwd=tmp_path, check=True, timeout=30)
