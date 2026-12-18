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


def _encode(tree, extended):
    n = len(tree)
    if n <= 1:
        if n and tree[0]:
            raise ValueError("graph must be a tree")
        return [0] if n and extended else []
    degree = list(map(len, tree))
    code = [0] * (n - 1)
    pointer = leaf = -1
    for i in range(n - 1):
        if leaf == -1:
            try:
                pointer = leaf = degree.index(1, pointer + 1, n - 1)
            except ValueError:
                raise ValueError("graph must be a tree") from None
        parent = -1
        for other in tree[leaf]:
            if not 0 <= other < n:
                raise ValueError("vertex is out of range")
            if degree[other] == ~leaf:
                degree[other] = 0
            elif degree[other] > 0 and other != leaf and parent == -1:
                parent = other
            else:
                raise ValueError("graph must be a tree")
        if parent == -1:
            raise ValueError("missing parent")
        code[i] = parent
        degree[leaf] = ~parent
        degree[parent] -= 1
        leaf = parent if parent < pointer and degree[parent] == 1 else -1
    if degree[-1]:
        raise ValueError("graph must be a tree")
    for other in tree[-1]:
        if not 0 <= other < n or degree[other] != -n:
            raise ValueError("missing reverse edge")
        degree[other] = 0
    if not extended:
        code.pop()
    return code


def prufer_encode(tree):
    return _encode(tree, False)


def prufer_encode_extended(tree):
    return _encode(tree, True)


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
