from math import factorial, lcm

def permutation_group_order(n, permutations):
    """生成元を合成して得られる異なる置換の個数を、恒等置換を含めて返す。"""
    return _algorithm_permutation_group_stabilizer_chain(n, permutations, None)

def simplify_permutation_subgroup(n, permutations, force_size_n=True):
    """各点より大きい点を固定したときの移り先ごとに代表元を返す。"""
    return _algorithm_permutation_group_stabilizer_chain(n, permutations, bool(force_size_n))

def _algorithm_permutation_group_cycle_order(p):
    seen = bytearray(len(p))
    order = 1
    for i in range(len(p)):
        if not seen[i]:
            size = 0
            while not seen[i]:
                seen[i] = 1
                size += 1
                i = p[i]
            order = lcm(order, size)
    return order

def _algorithm_permutation_group_even(p):
    q = p[:]
    even = True
    for i in range(len(q)):
        while q[i] != i:
            j = q[i]
            (q[i], q[j]) = (q[j], j)
            even = not even
    return even

def _algorithm_permutation_group_stabilizer_chain(n, permutations, extend):
    if n < 1:
        raise ValueError('n must be positive')
    identity = list(range(n))
    rows = [[] for _ in range(n)]
    inverses = [None] * n

    def insert(p, size):
        for i in range(size - 1, 0, -1):
            j = p[i]
            if i == j:
                continue
            if inverses[i] is None:
                inverses[i] = [None] * i
            inverse = inverses[i][j]
            if inverse is None:
                rows[i].append(p)
                inverse = [0] * (i + 1)
                for k in range(i + 1):
                    inverse[p[k]] = k
                inverses[i][j] = inverse
                return
            for k in range(i):
                p[k] = inverse[p[k]]
            p[i] = i
    for permutation in permutations:
        if len(permutation) != n or sorted(permutation) != identity:
            raise ValueError('every generator must be a permutation of range(n)')
        insert(list(permutation), n)
    levels = None if extend is None else [[] for _ in range(n)]
    order = 1
    for i in range(n - 1, 0, -1):
        if not rows[i]:
            if levels is not None:
                levels[i].append(identity[:] if extend else identity[:i + 1])
            continue
        generators = [p for row in rows[:i + 1] for p in row]
        if levels is None:
            if len(generators) == 1:
                return order * _algorithm_permutation_group_cycle_order(generators[0])
            if all(rows[1:i + 1]):
                return order * factorial(i + 1)
            if i >= 2 and all(rows[2:i + 1]) and any((p[0] != 0 and p[1] != 1 for p in rows[2])) and all((_algorithm_permutation_group_even(p) for p in generators)):
                return order * (factorial(i + 1) // 2)
        orbit = [None] * (i + 1)
        orbit[i] = identity[:i + 1]
        images = [i]
        for u in images:
            for p in generators:
                v = p[u]
                if orbit[v] is None:
                    orbit[v] = [p[x] for x in orbit[u]]
                    images.append(v)
        order *= len(images)
        if levels is not None:
            suffix = identity[i + 1:] if extend else []
            levels[i] = [orbit[u] + suffix for u in images]
        inverse = [None] * (i + 1)
        for u in images:
            q = [0] * (i + 1)
            for (k, v) in enumerate(orbit[u]):
                q[v] = k
            inverse[u] = q
        rows[i] = inverses[i] = None
        for p in generators:
            for u in images:
                if u == i and p[i] == i:
                    continue
                q = inverse[p[u]]
                insert([q[p[x]] for x in orbit[u][:-1]], i)
    return order if levels is None else levels
import sys
read = sys.stdin.buffer.readline
(n, k) = map(int, read().split())
generators = (list(map(int, read().split())) for _ in range(k))
print(permutation_group_order(n, generators) % 998244353)
