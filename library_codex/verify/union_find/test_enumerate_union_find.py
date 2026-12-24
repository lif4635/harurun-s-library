import random

import pytest

from library_codex.union_find.EnumerateUnionFind import EnumerateUnionFind


def test_members_checks_before_following_cycle():
    class Guard(list):
        def __getitem__(self, node):
            pytest.fail(f"unexpected link access at {node}")

    for n in (0, 1, 7):
        uf = EnumerateUnionFind(n)
        uf.next = Guard(uf.next)
        for i in (-1, n):
            with pytest.raises(IndexError):
                uf.members(i)


def test_merge_names_preserve_members():
    rng = random.Random(121001)
    for n in (0, 1, 2, 31):
        uf = EnumerateUnionFind(n)
        parts = [{i} for i in range(n)]
        assert uf.groups() == [[i] for i in range(n)]
        for step in range(500 if n else 0):
            a, b = rng.randrange(n), rng.randrange(n)
            joined = parts[a] | parts[b]
            root = getattr(uf, ("union", "merge", "unite")[step % 3])(a, b)
            for v in joined:
                parts[v] = joined
            assert root == uf.find(a) == uf.find(b)
            for v in range(n):
                assert set(uf.members(v)) == parts[v]
                assert len(uf.members(v)) == uf.size(v) == len(parts[v])
            assert uf.component_count == len({min(part) for part in parts})
