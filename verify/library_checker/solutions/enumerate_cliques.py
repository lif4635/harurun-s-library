"""無向グラフで、どの2頂点の間にも辺がある頂点集合をすべて列挙する。"""

def enumerate_cliques(graph, callback=None, include_empty=False):
    """各クリークの頂点を昇順で返す。callback 指定時は一つずつ渡し、件数を返す。"""
    result = []
    emit = result.append if callback is None else callback
    if include_empty:
        emit([])
    if len(graph) <= 63:
        count = _graph_enumeration_enumerate_cliques_small_cliques(graph, emit)
    else:
        count = _graph_enumeration_enumerate_cliques_sparse_cliques(graph, emit)
    return result if callback is None else count + bool(include_empty)

def _graph_enumeration_enumerate_cliques_small_cliques(graph, emit):
    forward = []
    for v, row in enumerate(graph):
        mask = 0
        for u in row:
            if u > v:
                mask |= 1 << u
        forward.append(mask)
    count = 0
    path = []
    stack = []
    for v, candidates in enumerate(forward):
        emit([v])
        count += 1
        if not candidates:
            continue
        path.append(v)
        pending = candidates
        while True:
            u = pending.bit_length() - 1
            pending ^= 1 << u
            emit(path + [u])
            count += 1
            common = candidates & forward[u]
            if common:
                stack.append((candidates, pending))
                path.append(u)
                candidates = pending = common
            while not pending and stack:
                path.pop()
                candidates, pending = stack.pop()
            if not pending:
                break
        path.pop()
    return count

def _graph_enumeration_enumerate_cliques_sparse_cliques(graph, emit):
    empty = set()
    forward = [{u for u in row if u > v} or empty for v, row in enumerate(graph)]
    count = 0
    stack = []
    for v, neighbors in enumerate(forward):
        emit([v])
        count += 1
        if not neighbors:
            continue
        for u in sorted(neighbors, reverse=True):
            emit([v, u])
            count += 1
            if not forward[u] or len(neighbors) == 1:
                continue
            common = neighbors & forward[u]
            if not common:
                continue
            path = [v, u]
            stack.append((common, sorted(common)))
            while stack:
                candidates, pending = stack[-1]
                if not pending:
                    stack.pop()
                    path.pop()
                    continue
                w = pending.pop()
                emit(path + [w])
                count += 1
                if forward[w] and len(candidates) > 1:
                    common = candidates & forward[w]
                    if common:
                        path.append(w)
                        stack.append((common, sorted(common)))
    return count
import sys

def main():
    data = iter(map(int, sys.stdin.buffer.read().split()))
    n, m = (next(data), next(data))
    values = [next(data) for _ in range(n)]
    graph = [[] for _ in range(n)]
    for _ in range(m):
        u, v = (next(data), next(data))
        graph[u].append(v)
        graph[v].append(u)
    answer = 0
    products = [1] * (n + 1)

    def collect(vertices):
        nonlocal answer
        k = len(vertices)
        products[k] = products[k - 1] * values[vertices[-1]] % 998244353
        answer += products[k]
    enumerate_cliques(graph, collect)
    print(answer % 998244353)
main()
