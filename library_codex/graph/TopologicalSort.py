"""有向グラフのトポロジカル順序を求め、その順序が一意か調べる。"""

from library_codex.graph._TopologicalOrder import _lex_order


def topological_sort(graph, lexicographical=False, *, check_unique=False, in_deg=None):
    """辺の始点が終点より先に来るように全頂点を並べる。"""
    n = len(graph)
    if in_deg is None:
        indegree = [0] * n
        for row in graph:
            for entry in row:
                other = entry if isinstance(entry, int) else entry[0]
                indegree[other] += 1
    else:
        if len(in_deg) != n:
            raise ValueError("in_deg must have one entry per vertex")
        indegree = list(in_deg)

    if lexicographical:
        result, unique = _lex_order(graph, indegree, check_unique)
    else:
        result = [node for node in range(n) if not indegree[node]]
        unique = len(result) <= 1
        for node in result:
            before = len(result)
            for entry in graph[node]:
                other = entry if isinstance(entry, int) else entry[0]
                indegree[other] -= 1
                if indegree[other] == 0:
                    result.append(other)
            if len(result) > before + 1:
                unique = False
    if len(result) != n:
        return (None, False) if check_unique else None
    return (result, unique) if check_unique else result

