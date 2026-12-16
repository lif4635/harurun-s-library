from fractions import Fraction
from itertools import permutations, product
from math import comb, gcd
from pathlib import Path
import random
import re
import subprocess
import sys

import pytest

from library_codex.combinatorics.Polya import Polya, necklace
from library_codex.tools.build_library_catalog import build_standalone_code


def rotation_classes(n, colors, flip):
    representatives = set()
    for row in product(range(colors), repeat=n):
        rotations = [row[i:] + row[:i] for i in range(n)]
        if flip:
            rotations += [x[::-1] for x in rotations]
        representatives.add(min(rotations))
    return len(representatives)


def test_necklace_by_enumeration():
    for n in range(1, 8):
        for flip in (False, True):
            for colors in range(4):
                count = rotation_classes(n, colors, flip)
                assert necklace(n, colors, flip) == count
                for mod in (1, n, 2 * n, 12, 998244353):
                    assert necklace(n, colors, flip, mod) == count % mod


def test_necklace_against_gcd_sum():
    for n in (9, 16, 49, 72, 105, 125, 210, 256, 315, 997):
        colors = 11
        total = sum(colors ** gcd(i, n) for i in range(n))
        assert necklace(n, colors) == total // n
        assert necklace(n, colors, mod=2 * n) == total // n % (2 * n)
    prime = 1_000_000_007
    colors = 10**80 + 7
    mod = 2 * prime
    expected = (pow(colors, prime, prime * mod) + (prime - 1) * colors) // prime % mod
    assert necklace(prime, colors, mod=mod) == expected


def test_symmetric_group_and_empty_action():
    for n in range(7):
        group = Polya(permutations(range(n)))
        for colors in range(1, 7):
            expected = comb(n + colors - 1, n)
            assert group.count(colors) == expected
            assert group.count(colors, 6) == expected % 6
            assert group.cycle_index([colors] * n) == expected
        assert group.count(0) == int(n == 0)
    assert Polya([[]]).items() == [((), 1)]


def test_random_cyclic_groups_against_weighted_orbits():
    rng = random.Random(66127)
    for n in range(1, 9):
        for _ in range(10):
            p = rng.sample(range(n), n)
            identity = tuple(range(n))
            group = [identity]
            while True:
                q = tuple(p[i] for i in group[-1])
                if q == identity:
                    break
                group.append(q)
            representatives = {
                min(tuple(row[i] for i in q) for q in group)
                for row in product(range(2), repeat=n)
            }
            counter = Polya(iter(group))
            assert counter.count(2) == len(representatives)
            assert counter.count(2, len(group)) == len(representatives) % len(group)
            x = rng.randint(-3, 4)
            weights = [1 + x ** k for k in range(1, n + 1)]
            assert counter.cycle_index(weights) == sum(x ** sum(row) for row in representatives)


def test_cycle_index_and_items():
    group = [[0, 1, 2], [1, 2, 0], [2, 0, 1]]
    counter = Polya(group)
    group[0].clear()
    items = counter.items()
    assert items == [(((1, 3),), 1), (((3, 1),), 2)]
    assert str(counter) == str(items)
    assert repr(counter) == f"Polya({items})"
    items.clear()
    assert len(counter.items()) == 2
    assert counter.count(3) == 11
    assert counter.cycle_index([1, 0, 0]) == Fraction(1, 3)
    assert counter.cycle_index([Fraction(1, 2), 3, 1]) == Fraction(17, 24)
    assert type(counter.cycle_index([3, 3, 3])) is int


def test_invalid_inputs():
    for group in ([], [[0], [1, 0]], [[-1]], [[1]], [[1, 1]], [[0, 0]]):
        with pytest.raises(ValueError):
            Polya(group)
    counter = Polya([[0]])
    for colors, mod in ((-1, None), (1, 0), (1, -2)):
        with pytest.raises(ValueError):
            counter.count(colors, mod)
        with pytest.raises(ValueError):
            necklace(2, colors, mod=mod)
    with pytest.raises(ValueError):
        necklace(0, 2)
    with pytest.raises(ValueError):
        counter.cycle_index([])


def test_polya_article_and_standalone(tmp_path):
    root = Path(__file__).resolve().parents[2]
    article = (root / "docs/articles/combinatorics/Polya.md").read_text(encoding="utf-8")
    source, dependencies = build_standalone_code(root / "combinatorics/Polya.py", root)
    assert dependencies == []
    examples = re.findall(r"```python\n(.*?)```", article, re.S)
    assert len(examples) == 2
    for example in examples:
        exec(example, {})
        body = "\n".join(line for line in example.splitlines() if not line.startswith("from library_codex."))
        script = tmp_path / "main.py"
        script.write_text(source + "\n" + body, encoding="utf-8")
        subprocess.run([sys.executable, "-I", str(script)], cwd=tmp_path, check=True, timeout=30)
