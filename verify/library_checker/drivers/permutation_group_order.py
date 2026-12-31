import sys
from library_codex.algorithm.PermutationGroup import permutation_group_order

read = sys.stdin.buffer.readline
n, k = map(int, read().split())
generators = (list(map(int, read().split())) for _ in range(k))
print(permutation_group_order(n, generators) % 998244353)
