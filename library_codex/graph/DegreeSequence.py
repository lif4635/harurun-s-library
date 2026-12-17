"""各頂点の次数を指定して、単純無向グラフ・直径最大の木・二部グラフを作る。"""


def is_graphical(degrees):
    """degreesを次数列にもつ単純無向グラフが存在するか返す。"""
    return _simple_counts(list(degrees)) is not None


def realize(degrees):
    """degreesを実現する単純無向グラフの辺listを返す。"""
    degree = list(degrees)
    counts = _simple_counts(degree)
    if counts is None:
        return None
    return _edges(degree, counts, None)


def realize_tree(degrees):
    """指定した次数を満たす木のうち直径が最大のものを1つ作る。"""
    if not isinstance(degrees, (list, tuple)):
        degrees = list(degrees)
    n = len(degrees)
    if n == 1:
        return [] if degrees[0] == 0 else None
    if not n or sum(degrees) != 2 * n - 2 or min(degrees) < 1:
        return None
    leaf = prev = degrees.index(1)
    edges = []
    for v, d in enumerate(degrees):
        if d == 1:
            continue
        edges.append((prev, v))
        prev = v
        for _ in range(d - 2):
            leaf = degrees.index(1, leaf + 1)
            edges.append((v, leaf))
    edges.append((prev, degrees.index(1, leaf + 1)))
    return edges


def is_bigraphical(left, right):
    """左右の次数を同時に満たす単純二部グラフが存在するか返す。"""
    return _bipartite_counts(list(left), list(right)) is not None


def realize_bipartite(left, right):
    """指定した行和と列和を持つ0–1行列で、1になる位置を辺として返す。"""
    left = list(left)
    if not any(left):
        return None if any(right) else []
    right = list(right)
    counts = _bipartite_counts(left, right)
    if counts is None:
        return None
    return _edges(right, counts, left)


def _counts(degrees, size):
    counts = [0] * size
    for d in degrees:
        if d < 0 or d >= size:
            return None
        counts[d] += 1
    return counts


def _simple_counts(degrees):
    n = len(degrees)
    counts = _counts(degrees, n)
    if counts is None or sum(degrees) & 1:
        return None
    return _feasible_counts(counts, counts, n, True)


def _bipartite_counts(left, right):
    if sum(left) != sum(right):
        return None
    rows = _counts(left, len(right) + 1)
    cols = _counts(right, len(left) + 1)
    if rows is None or cols is None:
        return None
    return _feasible_counts(rows, cols, len(right), False)


def _feasible_counts(rows, cols, active, simple):
    d = len(rows)
    remaining = demand = supply = 0
    for k in range(1, len(cols)):
        active -= cols[k - 1]
        if active < (k if simple else 1):
            break
        while not remaining:
            d -= 1
            remaining = rows[d]
        remaining -= 1
        demand += d
        supply += active - simple
        if demand > supply:
            return None
    return cols


def _edges(degree, first, left):
    top = len(degree)
    for d in range(1, len(first)):
        first[d] += first[d - 1]
    order = [0] * top
    for v, d in enumerate(degree):
        first[d] -= 1
        order[first[d]] = v
    edges = []
    for i in range(top if left is None else len(left)):
        if left is None:
            top -= 1
            u = order[top]
            need = degree[u]
            if not need:
                break
        else:
            u = i
            need = left[i]
        for j in range(top - need, top):
            d = degree[order[j]]
            p = first[d]
            v = order[p]
            first[d] = p + 1
            degree[v] = d - 1
            edges.append((u, v))
    return edges
