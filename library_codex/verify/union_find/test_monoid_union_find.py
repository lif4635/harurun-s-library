import random

from library_codex.union_find.MonoidUnionFind import MonoidUnionFind


def test_merge_names_preserve_values_and_edges():
    rng = random.Random(121002)
    for n in (1, 2, 29):
        values = [rng.randrange(-20, 21) for _ in range(n)]
        uf = MonoidUnionFind(values, lambda a, b: a + b)
        parts = [{i} for i in range(n)]
        edges = []
        for step in range(400):
            a, b = rng.randrange(n), rng.randrange(n)
            joined = parts[a] | parts[b]
            edges.append((a, b))
            root = getattr(uf, ("union", "unite", "merge")[step % 3])(a, b)
            for v in joined:
                parts[v] = joined
            assert root == uf.find(a) == uf.find(b)
            for v in range(n):
                count = sum(a in parts[v] for a, b in edges)
                assert uf.get(v) == sum(values[x] for x in parts[v])
                assert uf.edges(v) == count
                assert uf.has_cycle(v) == (count >= len(parts[v]))


def test_noncommutative_merge_and_set():
    uf = MonoidUnionFind(["a", "b", "c"], lambda a, b: a + b)
    uf.union(1, 0)
    assert uf.get(0) == "ba"
    uf.set(0, "X")
    uf.union(2, 0)
    assert uf.get(2) == "Xc"
    uf.union(0, 0)
    assert uf.get(0) == "Xc"
    assert uf.edges(0) == 3
