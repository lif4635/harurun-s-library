import random

import pytest

from library_codex.range_query.RangeMex import range_mex


def _mex(values):
    present = set(values)
    result = 0
    while result in present:
        result += 1
    return result


def test_range_mex_against_brute():
    rng = random.Random(671239)
    for length in range(50):
        for _ in range(30):
            values = [rng.randrange(-5, length + 6) for _ in range(length)]
            queries = [
                (rng.randrange(length + 1), rng.randrange(length + 1))
                for _ in range(100)
            ]
            queries = [
                (min(left, right), max(left, right))
                for left, right in queries
            ]
            expected = [_mex(values[left:right]) for left, right in queries]
            assert range_mex(values, queries) == expected


def test_range_mex_boundaries_and_validation():
    assert range_mex([0, 1], []) == []
    assert range_mex([], [(0, 0)]) == [0]
    assert range_mex([0, 1, 2], [(0, 3), (1, 1), (1, 3)]) == [3, 0, 0]
    for invalid in ((-1, 0), (0, 4), (2, 1), (4, 4), (), (1,), (0, 1, 2)):
        with pytest.raises(ValueError):
            range_mex([1, 2, 3], [(0, 3), invalid])


def test_sparse_disjoint_ranges():
    values = [-1] * 100_000
    values[7:11] = [1, 0, 0, 3]
    values[90_000:90_003] = [0, 2, 10**30]
    queries = [[90_000, 90_003], [7, 11], [8, 11], [7, 11], [11, 12]]
    original = values[:], [q[:] for q in queries]
    assert range_mex(values=values, queries=queries) == [1, 2, 1, 2, 0]
    assert (values, queries) == original
    assert range_mex(values, [(11, 90_000), (0, 90_003)]) == [0, 4]


def test_dense_repeated_values_and_shared_endpoints():
    rng = random.Random(838)
    for width in (255, 256, 257):
        period = list(range(width))
        rng.shuffle(period)
        values = period * 3
        queries = [(i, i + width) for i in range(width * 2 + 1)]
        queries += [(i, len(values)) for i in range(len(values) + 1)]
        rng.shuffle(queries)
        expected = [_mex(values[l:r]) for l, r in queries]
        assert range_mex(values, queries) == expected
    assert range_mex(range(65536), [(0, 65536)]) == [65536]


def test_one_shot_inputs():
    def intervals():
        pair = [0, 0]
        for right in (3, 0, 1, 3):
            pair[1] = right
            yield pair
        yield iter((1, 3))

    assert range_mex(iter([0, 2, 1]), intervals()) == [3, 0, 1, 3, 0]


def test_short_queries_mixed_with_long_ones():
    rng = random.Random(20301)
    for n in (127, 128, 129, 1000):
        values = list(range(n))
        for _ in range(12):
            rng.shuffle(values)
            queries = [(i, n - i) for i in range(20)] + [(0, 1), (0, 0), (n, n)]
            queries += [(i, i + 9) for i in range(n - 8)]
            rng.shuffle(queries)
            assert range_mex(values, queries) == [_mex(values[l:r]) for l, r in queries]
    values = [0, 1, 2] + [1] * 1000
    assert range_mex(values, [(0, 3)] + [(3, 1003)] * 32) == [3] + [0] * 32


def test_article_and_standalone(tmp_path):
    import json
    from pathlib import Path
    import re
    import subprocess
    import sys

    root = Path(__file__).resolve().parents[2]
    data = json.loads((root / "library-catalog.json").read_text(encoding="utf-8"))
    entry = next(m for m in data["modules"] if m["modulePath"] == range_mex.__module__)
    example = "\n".join(re.findall(r"```python\n(.*?)```", entry["article"]["markdown"], re.S))
    assert "range_mex(" in example
    exec(example, {})
    source = entry["standaloneCode"]
    assert "from library_codex" not in source
    script = tmp_path / "example.py"
    script.write_text(source + "\n" + re.sub(r"(?m)^from library_codex.*$", "", example), encoding="utf-8")
    subprocess.run([sys.executable, "-I", str(script)], cwd=tmp_path, check=True, timeout=30)
