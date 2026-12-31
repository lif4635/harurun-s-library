import itertools
from math import factorial
import random
from pathlib import Path
import re

import pytest

from library_codex.algorithm.PermutationGroup import permutation_group_order, simplify_permutation_subgroup
import library_codex.algorithm.PermutationGroup as permutation_group_module


def _compose(first, second):
    return tuple(first[second[index]] for index in range(len(first)))


def _closure(n, generators):
    identity = tuple(range(n))
    seen = {identity}
    queue = [identity]
    for current in queue:
        for generator in generators:
            value = _compose(generator, current)
            if value not in seen:
                seen.add(value)
                queue.append(value)
    return seen


def test_simplify_permutation_subgroup_small_random_groups():
    rng = random.Random(314159)
    for n in range(1, 8):
        all_permutations = list(itertools.permutations(range(n)))
        for _ in range(30):
            generators = [list(rng.choice(all_permutations))
                          for _ in range(rng.randrange(5))]
            original = [p[:] for p in generators]
            group = _closure(n, generators)
            assert permutation_group_order(n, generators) == len(group)
            assert permutation_group_order(n, (tuple(p) for p in generators * 2)) == len(group)
            basis = simplify_permutation_subgroup(n, generators)
            flattened = [permutation for level in basis for permutation in level]
            assert group == _closure(n, flattened)
            assert generators == original
            order = 1
            for fixed, level in enumerate(basis):
                images = {permutation[fixed] for permutation in level}
                assert len(images) == len(level)
                for permutation in level:
                    assert tuple(permutation) in group
                    assert permutation[fixed + 1:] == list(range(fixed + 1, n))
                if fixed:
                    expected = {p[fixed] for p in group if p[fixed + 1:] == tuple(range(fixed + 1, n))}
                    assert images == expected
                order *= len(level) or 1
            assert order == len(group)


def test_permutation_group_order_alternating_and_symmetric():
    n = 9
    cycle = list(range(1, n)) + [0]
    triple = [1, 2, 0] + list(range(3, n))
    assert permutation_group_order(n, [cycle, triple]) == factorial(n) // 2

    n = 23
    cycle = list(range(1, n)) + [0]
    swap = [1, 0] + list(range(2, n))
    order = permutation_group_order(n, [cycle, swap])
    assert type(order) is int
    assert order == factorial(n)


def test_permutation_group_order_cyclic_blocks_with_even_swaps():
    rotate = [2, 3, 4, 5, 6, 7, 0, 1]
    swap_two = [1, 0, 3, 2, 4, 5, 6, 7]
    generators = [rotate, swap_two]
    assert permutation_group_order(8, generators) == len(_closure(8, generators)) == 4 * 2**3


def test_order_shortcuts_require_a_full_chain_and_correct_parity():
    triple = [1, 2, 0, 3, 4]
    a = [1, 3, 2, 0, 4]
    b = [1, 4, 2, 3, 0]
    swap = [4, 1, 2, 3, 0]
    for generators, expected in (
        ([triple, a, b], 60),
        ([triple, a, swap], 120),
        ([triple, b], 12),
        ([[1, 2, 0, 4, 3]], 6),
    ):
        assert permutation_group_order(5, generators) == len(_closure(5, generators)) == expected
    with pytest.raises(ValueError):
        permutation_group_order(5, [triple, a, b, [0] * 5])


@pytest.mark.parametrize("n,generators", [(1, []), (1, [[0]]), (4, []),
    (3, [[1, 2, 0]]), (3, [[1, 0, 2], [0, 2, 1]]),
    (4, [[1, 0, 2, 3], [0, 1, 3, 2]])])
def test_truncated_representatives(n, generators):
    assert permutation_group_order(n, generators) == len(_closure(n, generators))
    full = simplify_permutation_subgroup(n, generators)
    short = simplify_permutation_subgroup(n, generators, force_size_n=False)
    assert short[0] == []
    assert len(short) == n
    assert [[p + list(range(i + 1, n)) for p in level] for i, level in enumerate(short)] == full
    assert all(len(p) == i + 1 for i, level in enumerate(short) for p in level)
    if not generators:
        assert [len(level) for level in short] == [0] + [1] * (n - 1)


@pytest.mark.parametrize("n,generators", [(0, []), (-1, []), (2, [[0]]),
    (2, [[0, 0]]), (2, [[0, 2]]), (2, [[-1, 1]]), (2, [[1, 0], [0, 0]])])
def test_invalid_permutations(n, generators):
    with pytest.raises(ValueError):
        simplify_permutation_subgroup(n, generators)
    with pytest.raises(ValueError):
        permutation_group_order(n, generators)


def test_article_examples_and_standalone():
    from library_codex.tools.build_library_catalog import build_standalone_code

    root = Path(__file__).resolve().parents[2]
    article = (root / "docs/articles/algorithm/PermutationGroup.md").read_text(encoding="utf-8")
    namespace = {}
    for code in re.findall(r"```python\n(.*?)```", article, re.S):
        exec(code, namespace)
    assert namespace["sizes"] == [0, 2, 3]
    assert namespace["order"] == 6
    levels = namespace["levels"]
    assert sorted(p[2] for p in levels[2]) == [0, 1, 2]
    assert sorted(levels[1]) == [[0, 1, 2], [1, 0, 2]]
    short = simplify_permutation_subgroup(3, iter(namespace["generators"]), False)
    assert [[p + list(range(i + 1, 3)) for p in row] for i, row in enumerate(short)] == levels
    source, _ = build_standalone_code(root / "algorithm/PermutationGroup.py", root)
    assert "from library_codex" not in source
    standalone = {}
    exec(source, standalone)
    assert standalone["simplify_permutation_subgroup"](3, namespace["generators"]) == namespace["levels"]


def test_symmetric_group_three_has_stabilizer_chain_sizes_three_and_two():
    generators = [[1, 0, 2], [0, 2, 1]]
    levels = simplify_permutation_subgroup(3, generators)

    assert [len(level) for level in levels] == [0, 2, 3]
    assert {permutation[2] for permutation in levels[2]} == {0, 1, 2}
    assert {permutation[1] for permutation in levels[1]} == {0, 1}
    assert all(permutation[2] == 2 for permutation in levels[1])
    assert 2 * 3 == len(_closure(3, generators))


def test_no_redundant_camel_case_alias():
    assert not hasattr(permutation_group_module, "SimplifyPermutationSubgroup")


@pytest.mark.parametrize("force_size_n", [False, True])
def test_one_pass_generators(force_size_n):
    rng = random.Random(71207)
    for n in range(1, 7):
        for _ in range(12):
            generators = [rng.sample(range(n), n) for _ in range(rng.randrange(5))]
            expected = simplify_permutation_subgroup(n, generators, force_size_n)
            assert simplify_permutation_subgroup(n, iter(generators), force_size_n) == expected
            assert simplify_permutation_subgroup(n, (tuple(p) for p in generators), force_size_n) == expected
            restored = [p + list(range(len(p), n)) for level in expected for p in level]
            assert _closure(n, restored) == _closure(n, generators)


def test_stream_is_not_restarted_and_reused_buffer_is_copied():
    class Stream:
        def __init__(self):
            self.started = False
            self.buffer = [0, 1, 2]
            self.position = 0

        def __iter__(self):
            assert not self.started
            self.started = True
            return self

        def __next__(self):
            if self.position == 2:
                raise StopIteration
            self.buffer[:] = ([1, 0, 2], [0, 2, 1])[self.position]
            self.position += 1
            return self.buffer

    stream = Stream()
    result = simplify_permutation_subgroup(3, stream)
    assert result == simplify_permutation_subgroup(3, [[1, 0, 2], [0, 2, 1]])
    assert stream.buffer == [0, 2, 1]
    stream.buffer[:] = [2, 1, 0]
    assert result == simplify_permutation_subgroup(3, [[1, 0, 2], [0, 2, 1]])
    stream = Stream()
    assert permutation_group_order(3, stream) == 6
    assert stream.buffer == [0, 2, 1]


def test_stream_stops_at_invalid_generator():
    def stream():
        yield [1, 0, 2]
        yield [0, 0, 2]
        raise AssertionError("must stop at the invalid generator")

    with pytest.raises(ValueError, match="every generator"):
        simplify_permutation_subgroup(3, stream())
    with pytest.raises(ValueError, match="every generator"):
        permutation_group_order(3, stream())


def test_standalone_accepts_generator():
    from library_codex.tools.build_library_catalog import build_standalone_code

    root = Path(__file__).resolve().parents[2]
    source, _ = build_standalone_code(root / "algorithm/PermutationGroup.py", root)
    namespace = {}
    exec(source, namespace)
    generators = [[1, 0, 2], [0, 2, 1]]
    assert namespace["simplify_permutation_subgroup"](3, iter(generators)) == simplify_permutation_subgroup(3, generators)
    assert namespace["permutation_group_order"](3, iter(generators)) == 6


@pytest.mark.parametrize("force_size_n", [False, True])
def test_relabelled_product_groups(force_size_n):
    rng = random.Random(81207)
    n = 18
    for pairs, expected_order in [([(i, i + 1) for i in range(0, 16, 2)], 256),
                                  ([(i, i + 1) for start in (0, 3, 6) for i in (start, start + 1)], 216)]:
        for _ in range(4):
            labels = rng.sample(range(n), n)
            generators = []
            for a, b in pairs:
                p = list(range(n))
                a, b = labels[a], labels[b]
                p[a], p[b] = b, a
                generators.append(p)
            original = [p[:] for p in generators]
            group = _closure(n, generators)
            assert len(group) == expected_order
            levels = simplify_permutation_subgroup(n, iter(generators * 3), force_size_n)
            restored = [[p + list(range(len(p), n)) for p in level] for level in levels]
            assert _closure(n, [p for level in restored for p in level]) == group
            for i, level in enumerate(restored):
                assert all(tuple(p) in group and p[i + 1:] == list(range(i + 1, n)) for p in level)
                if i:
                    assert {p[i] for p in level} == {p[i] for p in group if p[i + 1:] == tuple(range(i + 1, n))}
            assert generators == original


@pytest.mark.parametrize("force_size_n", [False, True])
def test_generators_with_long_fixed_suffix(force_size_n):
    n = 64
    generators = [list(p) + list(range(4, n)) for p in itertools.permutations(range(4))]
    random.Random(81208).shuffle(generators)
    original = [p[:] for p in generators]
    group = _closure(n, generators)
    levels = simplify_permutation_subgroup(n, iter(generators * 3), force_size_n)
    restored = [[p + list(range(len(p), n)) for p in level] for level in levels]
    assert len(group) == 24
    assert _closure(n, [p for level in restored for p in level]) == group
    assert [len(level) for level in levels] == [0, 2, 3, 4] + [1] * (n - 4)
    for i, level in enumerate(restored):
        assert all(tuple(p) in group and p[i + 1:] == list(range(i + 1, n)) for p in level)
    assert generators == original
