import random

from library_codex.union_find.ContiguousUnionFind import ContiguousUnionFind


def test_merge_names_preserve_interval():
    rng = random.Random(121003)
    for n in (1, 2, 37):
        uf = ContiguousUnionFind(n)
        parts = [{i} for i in range(n)]
        for step in range(400 if n > 1 else 0):
            a = rng.randrange(n - 1)
            joined = parts[a] | parts[a + 1]
            getattr(uf, ("union", "merge", "unite")[step % 3])(a, a + 1)
            for v in joined:
                parts[v] = joined
            for v in range(n):
                assert uf.interval(v) == (min(parts[v]), max(parts[v]) + 1)
        uf.range_merge(0, n)
        assert uf.interval(0) == (0, n)
