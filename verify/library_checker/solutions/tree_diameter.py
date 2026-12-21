"""木の直径と経路、各頂点からの最遠点、木の中心を求める。"""

def _tree_tree_diameter_edge(entry):
    if isinstance(entry, int):
        return (entry, 1)
    return (entry[0], entry[1])

def tree_diameter(tree):
    n = len(tree)
    if n == 0:
        return (0, [])

    def farthest(start, keep_parent=False):
        parent = [-2] * n
        parent[start] = -1
        distance = [None] * n
        distance[start] = 0
        order = [start]
        best = start
        for node in order:
            value = distance[node]
            if value > distance[best]:
                best = node
            for entry in tree[node]:
                (other, weight) = _tree_tree_diameter_edge(entry)
                if other == parent[node]:
                    continue
                if parent[other] != -2:
                    raise ValueError('graph must be a tree')
                parent[other] = node
                distance[other] = value + weight
                order.append(other)
        if len(order) != n:
            raise ValueError('graph must be connected')
        return (best, distance, parent if keep_parent else None)
    (first, _, _) = farthest(0)
    (second, distance, parent) = farthest(first, True)
    path = []
    node = second
    while node >= 0:
        path.append(node)
        if node == first:
            break
        node = parent[node]
    return (distance[second], path)

def diameter(tree):
    return tree_diameter(tree)[0]

def tree_farthest(tree):
    """各頂点からの最大経路和と、それを達成する最小の頂点番号を返す。"""
    n = len(tree)
    if not n:
        return ([], [])
    parent = [-2] * n
    parent[0] = -1
    weight = [0] * n
    order = [0]
    for v in order:
        seen_parent = v == 0
        for entry in tree[v]:
            (u, w) = _tree_tree_diameter_edge(entry)
            if not 0 <= u < n:
                raise ValueError('vertex out of range')
            if u == parent[v]:
                if seen_parent or w != weight[v]:
                    raise ValueError('edges must be undirected')
                seen_parent = True
                continue
            if parent[u] != -2:
                raise ValueError('graph must be a tree')
            parent[u] = v
            weight[u] = w
            order.append(u)
        if not seen_parent:
            raise ValueError('edges must be undirected')
    if len(order) != n:
        raise ValueError('graph must be connected')
    dist = [0] * n
    to = list(range(n))
    second = [0] * n
    other = to.copy()
    for i in range(n - 1, 0, -1):
        v = order[i]
        p = parent[v]
        d = dist[v] + weight[v]
        t = to[v]
        if d > dist[p] or (d == dist[p] and t < to[p]):
            second[p] = dist[p]
            other[p] = to[p]
            dist[p] = d
            to[p] = t
        elif d > second[p] or (d == second[p] and t < other[p]):
            second[p] = d
            other[p] = t
    for i in range(1, n):
        v = order[i]
        p = parent[v]
        if to[p] == to[v]:
            d = second[p] + weight[v]
            t = other[p]
        else:
            d = dist[p] + weight[v]
            t = to[p]
        if d > dist[v] or (d == dist[v] and t < to[v]):
            dist[v] = d
            to[v] = t
        elif d > second[v] or (d == second[v] and t < other[v]):
            second[v] = d
            other[v] = t
    return (dist, to)

def tree_center(tree):
    """重みを無視し、最遠点までの辺数を最小にする頂点を返す。"""
    n = len(tree)
    if n == 0:
        return []
    parent = [-2] * n
    parent[0] = -1
    order = [0]
    for vertex in order:
        for entry in tree[vertex]:
            (other, _) = _tree_tree_diameter_edge(entry)
            if other == parent[vertex]:
                continue
            if parent[other] != -2:
                raise ValueError('graph must be a tree')
            parent[other] = vertex
            order.append(other)
    if len(order) != n:
        raise ValueError('graph must be connected')
    degree = list(map(len, tree))
    if sum(degree) != n - 1 << 1:
        raise ValueError('graph must be a tree')
    if n <= 2:
        return list(range(n))
    leaves = [vertex for vertex in range(n) if degree[vertex] == 1]
    remaining = n
    while remaining > 2:
        remaining -= len(leaves)
        next_leaves = []
        for leaf in leaves:
            degree[leaf] = 0
            for entry in tree[leaf]:
                (other, _) = _tree_tree_diameter_edge(entry)
                if degree[other] > 0:
                    degree[other] -= 1
                    if degree[other] == 1:
                        next_leaves.append(other)
        leaves = next_leaves
    leaves.sort()
    return leaves

def tree_metric_center(tree):
    """辺の途中にも中心を置けるときの半径と中心位置を返す。"""
    (diameter_value, path) = tree_diameter(tree)
    if not path:
        return (0, (-1, -1, 0))
    if len(path) == 1:
        return (0, (path[0], path[0], 0))
    target = diameter_value / 2
    elapsed = 0
    for (first, second) in zip(path, path[1:]):
        weight = None
        for entry in tree[first]:
            (other, current_weight) = _tree_tree_diameter_edge(entry)
            if other == second:
                weight = current_weight
                break
        if elapsed + weight == target:
            return (target, (second, second, 0))
        if elapsed + weight > target:
            return (target, (first, second, target - elapsed))
        elapsed += weight
    return (target, (path[-1], path[-1], 0))
import sys
read = sys.stdin.buffer.readline
n = int(read())
tree = [[] for _ in range(n)]
for _ in range(n - 1):
    (u, v, weight) = map(int, read().split())
    tree[u].append((v, weight))
    tree[v].append((u, weight))
(distance, path) = tree_diameter(tree)
print(distance, len(path))
print(*path)
