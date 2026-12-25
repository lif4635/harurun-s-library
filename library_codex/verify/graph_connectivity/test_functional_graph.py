from random import Random

from library_codex.graph_connectivity.FunctionalGraph import FunctionalGraph


def orbit(to, s):
    pos = {}
    path = []
    u = s
    while u not in pos:
        pos[u] = len(path)
        path.append(u)
        u = to[u]
    return path, pos[u]


def test_empty_and_cycles():
    empty = FunctionalGraph([])
    assert empty.n == 0 and empty.cycles == []
    to = [2, 0, 1, 3, 5, 4]
    fg = FunctionalGraph(to=to)
    to[0] = 3
    assert fg.move(v=0, k=10**120) == 2
    assert fg.jump(v=3, k=0) == 3
    assert fg.dist(u=2, v=0) == 2
    assert fg.get_cycle(1) == [0, 2, 1]
    assert fg.get_cycle(3) == [3]
    assert fg.cycle_size(5) == 2
    for v in range(fg.n):
        left, right = fg.subtree(v)
        assert right == left + 1
        assert fg.vertex_at(left) == v
        assert fg.root(v) == fg.lca(v, v) == v
    assert fg.lca(0, 1) == fg.lca(0, 4) == -1
    assert fg.first_meeting(0, 1) == fg.first_meeting(0, 4) == -1


def test_lca_and_equal_speed_walks():
    fg = FunctionalGraph([1, 2, 0, 0, 3, 3, 4, 5, 1, 8])
    assert fg.lca(6, 7) == 3
    assert fg.meeting_vertex(6, 7) == (2, 3)
    assert fg.lca(6, 4) == 4
    assert fg.first_meeting(6, 4) == -1
    assert fg.lca(3, 9) == -1
    assert fg.meeting_vertex(3, 9) == (2, 1)
    assert fg.meeting_vertex(4, 8) is None
    assert fg.meeting_vertex(first=7, second=7) == (0, 7)


def test_random():
    rng = Random(0)
    for n in range(1, 100):
        to = [rng.randrange(n) for _ in range(n)]
        fg = FunctionalGraph(to)
        walks = [orbit(to, s) for s in range(n)]
        ancestors = [path[:begin + 1] for path, begin in walks]
        order = [fg.vertex_at(i) for i in range(n)]
        assert sorted(order) == list(range(n))
        for s in range(n):
            path, begin = walks[s]
            cycle = fg.get_cycle(s)
            assert fg.depth[s] == begin
            assert fg.root(s) == path[begin]
            assert fg.in_cycle(s) == (begin == 0)
            assert fg.cycle_size(s) == len(path) - begin
            assert fg.reachable_size(s) == len(path)
            assert set(cycle) == set(path[begin:])
            assert all(to[cycle[i]] == cycle[(i + 1) % len(cycle)] for i in range(len(cycle)))

            interval = fg.subtree(s)
            assert isinstance(interval, tuple)
            left, right = interval
            assert 0 <= left < right <= n and order[left] == s
            assert set(order[left:right]) == {u for u in range(n) if s in ancestors[u]}

            for k in (0, 1, max(0, begin - 1), begin, n, n * 3 + 7, 10**18 + rng.randrange(1000)):
                i = k if k < begin else begin + (k - begin) % (len(path) - begin)
                assert fg.move(s, k) == fg.jump(s, k) == path[i]

        for _ in range(500):
            u = rng.randrange(n)
            v = rng.randrange(n)
            path, _ = walks[u]
            want = path.index(v) if v in path else -1
            assert fg.dist(u, v) == want
            expected = next((x for x in ancestors[u] if x in ancestors[v]), -1)
            assert fg.lca(u, v) == fg.lca(v, u) == expected


def test_first_meeting_random():
    rng = Random(734091)
    for n in range(1, 100):
        to = [rng.randrange(n) for _ in range(n)]
        fg = FunctionalGraph(to)
        for first in range(n):
            for second in range(n):
                a, b = first, second
                expected = None
                for t in range(n):
                    if a == b:
                        expected = (t, a)
                        break
                    a, b = to[a], to[b]
                assert fg.first_meeting(first, second) == (-1 if expected is None else expected[0])
                assert fg.meeting_vertex(first, second) == expected


def test_equal_depth_branches_near_powers_of_two():
    for power in (2, 8, 64, 1024):
        for d in (power - 1, power, power + 1):
            to = [0] + list(range(d)) + [0] + list(range(d + 1, 2 * d))
            fg = FunctionalGraph(to)
            assert fg.move(d, d - 1) == 1
            assert fg.move(2 * d, d - 1) == d + 1
            assert fg.move(d, d) == fg.move(2 * d, d + 1) == 0
            assert fg.meeting_vertex(d, 2 * d) == (d, 0)
            assert fg.lca(d, 2 * d) == 0
            assert fg.dist(2 * d, d + 1) == d - 1
            assert fg.dist(2 * d, 1) == -1


def test_long_path_without_recursion():
    n = 100000
    to = list(range(1, n)) + [n - 1]
    fg = FunctionalGraph(to)
    assert fg.depth[0] == n - 1
    assert fg.move(0, n - 2) == n - 2
    assert fg.move(0, 10**18) == n - 1
    assert fg.dist(0, n - 1) == n - 1
    assert fg.dist(n - 1, 0) == -1
    assert fg.first_meeting(0, 1) == n - 1
    assert fg.lca(0, n // 2) == n // 2
    assert fg.subtree(n - 1) == (0, n)
    assert fg.subtree(0) == (n - 1, n)
    assert fg.vertex_at(n - 1) == 0


def test_catalog_and_standalone_example(tmp_path):
    import json
    import re
    import subprocess
    import sys
    from pathlib import Path

    root = Path(__file__).resolve().parents[2]
    data = json.loads((root / "library-catalog.json").read_text(encoding="utf-8"))
    entry = next(m for m in data["modules"] if m["modulePath"] == FunctionalGraph.__module__)
    cls = entry["classes"][0]
    assert "O(N)" in cls["constructorComplexity"]
    methods = {m["name"]: m for m in cls["methods"]}
    assert methods["dist"]["complexity"] == "O(1)"
    assert "半開区間" in methods["subtree"]["returnDescription"]
    assert [p["name"] for p in methods["subtree"]["returnParts"]] == ["left", "right"]
    assert "-1" in methods["lca"]["returnDescription"]
    assert all(m["complexity"] for m in methods.values())
    example = "\n".join(re.findall(r"```python\n(.*?)```", entry["article"]["markdown"], re.S))
    assert "g.subtree" in example
    exec(example, {})
    source = entry["standaloneCode"]
    assert "from library_codex" not in source
    script = tmp_path / "example.py"
    script.write_text(source + "\n" + re.sub(r"(?m)^from library_codex.*$", "", example), encoding="utf-8")
    subprocess.run([sys.executable, "-I", str(script)], cwd=tmp_path, check=True, timeout=30)
