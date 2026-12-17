def _parent_order(tree, root):
    n = len(tree)
    if not 0 <= root < n:
        raise IndexError("root is out of range")
    parent = [-2] * n
    parent[root] = -1
    order = [root]
    for vertex in order:
        for other in tree[vertex]:
            if other == parent[vertex]:
                continue
            if not 0 <= other < n or parent[other] != -2:
                raise ValueError("graph must be a tree")
            parent[other] = vertex
            order.append(other)
    if len(order) != n:
        raise ValueError("graph must be connected")
    return parent, order


def _decode(code, n, adjacency):
    if not isinstance(code, (list, tuple)):
        code = list(code)
    if n is None:
        n = len(code) + 2
    assert n >= 0 and len(code) == max(0, n - 2)
    if n <= 1:
        return [[]] if n and adjacency else []
    degree = [1] * n
    for vertex in code:
        assert 0 <= vertex < n
        degree[vertex] += 1
    result = [[] for _ in range(n)] if adjacency else []
    pointer = leaf = degree.index(1)
    for vertex in code:
        if adjacency:
            result[leaf].append(vertex)
            result[vertex].append(leaf)
        else:
            result.append((leaf, vertex))
        degree[vertex] -= 1
        if vertex < pointer and degree[vertex] == 1:
            leaf = vertex
        else:
            pointer = leaf = degree.index(1, pointer + 1)
    if adjacency:
        result[leaf].append(n - 1)
        result[n - 1].append(leaf)
    else:
        result.append((leaf, n - 1))
    return result


def prufer_decode_edges(code, n=None):
    return _decode(code, n, False)


def prufer_decode(code, n=None):
    return _decode(code, n, True)


def prufer_encode(tree):
    n = len(tree)
    if n <= 1:
        if n == 1 and tree[0]:
            raise ValueError("the graph must be a tree")
        return []
    parent, _ = _parent_order(tree, n - 1)
    degree = list(map(len, tree))
    pointer = 0
    leaf = -1
    code = []
    for _ in range(n - 2):
        if leaf == -1:
            while degree[pointer] != 1:
                pointer += 1
            leaf = pointer
        vertex = parent[leaf]
        code.append(vertex)
        degree[leaf] -= 1
        degree[vertex] -= 1
        if vertex < pointer and degree[vertex] == 1:
            leaf = vertex
        else:
            leaf = -1
    return code


def prufer_encode_extended(tree):
    n = len(tree)
    if n == 0:
        return []
    return prufer_encode(tree) + [n - 1]


def prufer_decode_extended(code):
    code = list(code)
    if not code:
        return []
    if code == [0]:
        return [[]]
    n = len(code) + 1
    last = code.pop()
    assert last == n - 1
    return prufer_decode(code, n)


encode_prufer = prufer_encode
decode_prufer = prufer_decode
