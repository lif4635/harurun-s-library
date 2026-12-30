import sys
from library_codex.graph_matching.BipartiteMatching import BipartiteMatching

read = sys.stdin.buffer.readline
left, right, m = map(int, read().split())
matching = BipartiteMatching(left, right)
for _ in range(m):
    matching.add_edge(*map(int, read().split()))
a, b = matching.maximum_independent_set()
print(len(a) + len(b))
a.extend(left + v for v in b)
print(" ".join(map(str, a)))
