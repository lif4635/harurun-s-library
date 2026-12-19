from pathlib import Path
import random
import re
import subprocess
import sys

import pytest

from library_codex.ordered_set.RangeSet import RangeSet


def test_bulk_empty_and_unsorted_intervals():
    for source in ([], iter(()), [(0, 0), (4, -8)]):
        ranges = RangeSet(source)
        assert ranges.intervals() == []
        assert ranges.covered_length == len(ranges) == 0
        assert ranges.add(0, 1) == 1
        assert ranges.intervals() == [(0, 1)]

    spans = [[7, 9], [2, 5], [12, 13], [5, 8], [2, 4], [7, 9], [6, 6], [12, 9]]
    saved = [pair[:] for pair in spans]
    ranges = RangeSet(intervals=spans)
    assert spans == saved
    spans[0][1] = 99
    spans.clear()
    assert ranges.intervals() == [(2, 9), (12, 13)]
    assert ranges.covered_length == 8
    assert len(ranges) == 2
    assert str(ranges) == "[(2, 9), (12, 13)]"
    assert repr(ranges) == "RangeSet([(2, 9), (12, 13)])"
    assert ranges.mex(2) == 9
    assert ranges.prev(9) == 8
    assert ranges.next(9) == 12
    assert ranges.add(9, 12) == 3
    ranges.compact()
    assert ranges.discard(3, 12) == 9
    assert ranges.intervals() == [(2, 3), (12, 13)]


def test_bulk_huge_endpoints_and_single_pass():
    bound = 10**50
    spans = [(1, bound), (-bound, -1), (0, 1), (2, 3), (-bound, -2)]
    ranges = RangeSet((l, r) for l, r in spans)
    assert ranges.intervals() == [(-bound, -1), (0, bound)]
    assert ranges.covered_length == 2 * bound - 1
    assert ranges.mex(-bound) == -1
    assert ranges.add(-1, 0) == 1
    assert ranges.intervals() == [(-bound, bound)]
    assert ranges.discard(-bound, bound) == 2 * bound


def test_count_and_kth_across_huge_gaps():
    bound = 10**50
    ranges = RangeSet([(bound, 2 * bound), (-bound, 0), (-1, 0)])
    for _ in range(2):
        assert ranges.count(left=-1, right=bound + 1) == 2
        assert ranges.count(0, bound) == ranges.count(0, 0) == ranges.count(3, -1) == 0
        assert ranges.count(-2 * bound, 3 * bound) == 2 * bound
        assert ranges.kth(index=0) == -bound
        assert ranges.kth(bound - 1) == -1
        assert ranges.kth(bound) == bound
        assert ranges.kth(2 * bound - 1) == 2 * bound - 1
        for i in (-1, 2 * bound, 3 * bound):
            with pytest.raises(IndexError):
                ranges.kth(i)
        assert ranges.add(0, bound) == bound
        assert ranges.kth(bound) == 0
        ranges.compact()
        assert ranges.count(-bound, 2 * bound) == 3 * bound
        assert ranges.discard(0, bound) == bound
    ranges.discard(-bound, 2 * bound)
    assert ranges.count(-bound, 2 * bound) == 0
    with pytest.raises(IndexError):
        ranges.kth(0)
    ranges.add(-bound, 1 - bound)
    assert ranges.kth(0) == -bound
    assert ranges.count(-bound, 1 - bound) == 1


def test_short_counts_do_not_build_index_and_wide_counts_share_it():
    spans = [(-6, -3), (0, 4), (8, 10), (11, 13)]
    ranges = RangeSet(spans)
    for left in range(-8, 16):
        for right in range(left, 16):
            touched = [min(right, b) - max(left, a) for a, b in spans if max(left, a) < min(right, b)]
            if len(touched) <= 2:
                assert ranges.count(left, right) == sum(touched)
    assert not hasattr(ranges.starts, "sums")
    assert ranges.discard(1, 3) == 2
    assert ranges.count(-4, 10) == 5
    tree = ranges.starts
    assert tree.sums[tree.root] == ranges.covered_length
    assert ranges.kth(4) == 3
    assert ranges.starts is tree
    assert ranges.add(-2, 11) == 9
    assert ranges.count(-3, 13) == 15
    assert ranges.kth(3) == -2


def test_count_and_kth_against_integer_set():
    rng = random.Random(851041)
    spans = [(x, x + rng.randrange(1, 6)) for x in range(-96, 96, 6)]
    ranges = RangeSet(spans)
    present = {x for l, r in spans for x in range(l, r)}
    for step in range(1000):
        left = rng.randrange(-100, 101)
        right = left + rng.randrange(1, 16)
        if rng.randrange(2):
            ranges.add(left, right)
            present.update(range(left, right))
        else:
            ranges.discard(left, right)
            present.difference_update(range(left, right))
        if step % 17 == 0:
            ranges.compact()
        ordered = sorted(present)
        assert [ranges.kth(i) for i in range(len(ordered))] == ordered
        a, b = sorted(rng.sample(range(-120, 121), 2))
        expected = sum(a <= x < b for x in present)
        for _ in range(2):
            assert ranges.count(a, b) == expected
        assert ranges.covered_length == len(ordered)


def test_bulk_and_followup_updates_against_integer_set():
    rng = random.Random(470816)
    for _ in range(120):
        starts = [rng.randrange(-40, 41) for _ in range(rng.randrange(40))]
        spans = [(x, x + rng.randrange(-2, 7)) for x in starts]
        present = {x for l, r in spans for x in range(l, r)}
        ranges = RangeSet(iter(spans))
        for step in range(30):
            expected = list(zip(
                sorted(x for x in present if x - 1 not in present),
                sorted(x + 1 for x in present if x + 1 not in present),
            ))
            assert ranges.intervals() == expected
            assert ranges.covered_length == len(present)
            assert len(ranges) == len(expected)
            x = rng.randrange(-45, 46)
            y = x + rng.randrange(-2, 10)
            span = set(range(x, y))
            assert ranges.contains(x) == (x in present)
            assert ranges.covers(x, y) == (span <= present)
            assert ranges.intersects(x, y) == bool(span & present)
            assert ranges.next(x) == min((i for i in present if i >= x), default=None)
            assert ranges.prev(x) == max((i for i in present if i <= x), default=None)
            missing = x
            while missing in present:
                missing += 1
            assert ranges.mex(x) == missing
            if step % 5 == 0:
                ranges.compact()
            if rng.randrange(2):
                assert ranges.add(x, y) == len(span - present)
                present |= span
            else:
                assert ranges.discard(x, y) == len(span & present)
                present -= span


def test_range_set_random_boolean_universe():
    rng = random.Random(731028)
    size = 300
    present = [False] * size
    solver = RangeSet()
    for _ in range(20000):
        left = rng.randrange(size + 1)
        right = rng.randrange(left, size + 1)
        if rng.randrange(2):
            expected_added = sum(not value for value in present[left:right])
            assert solver.add(left, right) == expected_added
            present[left:right] = [True] * (right - left)
        else:
            expected_removed = sum(present[left:right])
            assert solver.discard(left, right) == expected_removed
            present[left:right] = [False] * (right - left)
        assert solver.covered_length == sum(present)
        value = rng.randrange(size)
        assert solver.contains(value) == present[value]
        assert solver.prev(value) == next((i for i in range(value, -1, -1) if present[i]), None)
        assert solver.next(value) == next((i for i in range(value, size) if present[i]), None)
        assert solver.intersects(value, right) == any(present[value:right])
        assert solver.covers(value, right) == all(present[value:right])
        expected = value
        while expected < size and present[expected]:
            expected += 1
        assert solver.mex(value) == expected
        reconstructed = [False] * size
        for interval_left, interval_right in solver.intervals():
            reconstructed[interval_left:interval_right] = [True] * (interval_right - interval_left)
        assert reconstructed == present
        assert len(solver) == len(solver.intervals())


def test_negative_large_endpoints_and_adjacency():
    ranges = RangeSet()
    bound = 10**30
    assert ranges.add(-bound, 0) == bound
    assert ranges.add(0, bound) == bound
    assert ranges.intervals() == [(-bound, bound)]
    assert ranges.add(-2, 2) == 0
    assert ranges.mex(-bound) == bound
    assert ranges.mex(-bound - 1) == -bound - 1
    assert not ranges.contains(bound)
    assert ranges.prev(bound) == bound - 1
    assert ranges.next(-bound - 1) == -bound
    assert ranges.prev(-bound - 1) is ranges.next(bound) is None
    assert ranges.covers(-bound, bound)
    assert not ranges.intersects(bound, bound + 1)
    assert ranges.discard(-1, 1) == 2
    assert ranges.intervals() == [(-bound, -1), (1, bound)]
    assert ranges.covered_length == 2 * bound - 2
    assert len(ranges) == 2
    assert ranges.mex(-bound) == -1
    assert ranges.mex(0) == 0
    assert ranges.mex(1) == bound
    snapshot = ranges.intervals()
    for left, right in [(2, 2), (3, -3)]:
        assert ranges.add(left, right) == 0
        assert ranges.discard(left, right) == 0
    assert ranges.intervals() == snapshot
    snapshot.clear()
    assert len(ranges.intervals()) == 2
    assert ranges.discard(-bound, bound) == 2 * bound - 2
    assert ranges.covered_length == len(ranges) == 0
    assert ranges.intervals() == []


def test_repeated_split_merge_reuses_storage():
    ranges = RangeSet()
    ranges.add(-10**30, 10**30)
    for _ in range(10000):
        assert ranges.discard(-1, 1) == 2
        assert ranges.add(-1, 1) == 2
        assert ranges.add(-2, 2) == 0
    assert ranges.intervals() == [(-10**30, 10**30)]
    assert len(ranges.starts.key) == 2


def test_all_small_interval_updates():
    for mask in range(64):
        original = {i for i in range(6) if mask >> i & 1}
        for left in range(-1, 8):
            for right in range(-1, 8):
                span = set(range(left, right))
                for insert in (False, True):
                    ranges = RangeSet()
                    for x in sorted(original):
                        ranges.add(x, x + 1)
                    assert ranges.covers(left, right) == (span <= original)
                    assert ranges.intersects(left, right) == bool(span & original)
                    assert ranges.prev(left) == max((x for x in original if x <= left), default=None)
                    assert ranges.next(left) == min((x for x in original if x >= left), default=None)
                    expected = original | span if insert else original - span
                    update = ranges.add if insert else ranges.discard
                    assert update(left, right) == len(original ^ expected)
                    assert ranges.covered_length == len(expected)
                    assert ranges.intervals() == list(zip(
                        sorted(x for x in expected if x - 1 not in expected),
                        sorted(x + 1 for x in expected if x + 1 not in expected),
                    ))


def test_compact_and_refill():
    ranges = RangeSet()
    for i in range(4096):
        ranges.add(2 * i, 2 * i + 1)
    assert ranges.add(0, 8000) == 4000
    saved = ranges.intervals()
    state = ranges.starts.state
    assert ranges.add(13, 8000) == 0
    assert ranges.starts.state == state
    assert len(ranges.starts.key) == 4096
    for _ in range(2):
        assert ranges.compact() is None
        assert len(ranges.starts.key) == len(ranges) == len(saved)
        assert ranges.intervals() == saved
        assert str(ranges) == str(saved)
        assert repr(ranges) == f"RangeSet({saved})"
        assert ranges.covered_length == 8096
        assert ranges.mex(13) == 8001
        assert ranges.next(8001) == 8002
        assert ranges.prev(8001) == 8000
    for i in range(4000):
        assert ranges.discard(2 * i + 1, 2 * i + 2) == 1
    assert ranges.intervals() == [(2 * i, 2 * i + 1) for i in range(4096)]
    assert ranges.discard(-1, 8192) == 4096
    ranges.compact()
    assert not ranges.starts.key and not ranges.ends
    assert ranges.add(-2, 1) == 3
    assert ranges.intervals() == [(-2, 1)]


def test_article_examples_and_standalone(tmp_path):
    from library_codex.tools.build_library_catalog import build_standalone_code

    root = Path(__file__).resolve().parents[2]
    article = (root / "docs/articles/ordered_set/RangeSet.md").read_text(encoding="utf-8")
    namespace = {}
    for code in re.findall(r"```python\n(.*?)```", article, re.S):
        exec(code, namespace)
    assert [namespace[key] for key in ("added_first", "added_second", "removed", "count", "pieces", "next_free")] == [4, 3, 3, 4, 2, 4]
    assert namespace["merged"] == [(2, 9)]
    assert namespace["remaining"] == [(2, 4), (7, 9)]
    assert namespace["has_right_end"] is False
    assert namespace["joined"] == [(-3, 2)]
    assert namespace["from_negative"] == 2
    assert namespace["empty_added"] == 0
    source, _ = build_standalone_code(root / "ordered_set/RangeSet.py", root)
    assert "from library_codex" not in source
    script = tmp_path / "ranges.py"
    examples = "\n".join(re.findall(r"```python\n(.*?)```", article, re.S))
    script.write_text(source + "\n" + re.sub(r"(?m)^from library_codex.*$", "", examples)
                      + "\nassert reduced == [(0, 19)]\n", encoding="utf-8")
    subprocess.run([sys.executable, "-I", str(script)], cwd=tmp_path, check=True, timeout=30)
    standalone = {}
    exec(source, standalone)
    built = standalone["RangeSet"]([(4, 8), (0, 2), (2, 4)])
    assert built.intervals() == [(0, 8)]
    assert built.covered_length == 8
    ranges = standalone["RangeSet"]()
    assert ranges.add(-3, 2) == 5
    assert ranges.discard(-1, 1) == 2
    assert ranges.intervals() == [(-3, -1), (1, 2)]
    assert ranges.count(-2, 2) == 2
    assert ranges.kth(2) == 1
