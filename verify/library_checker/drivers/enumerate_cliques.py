import sys

from library_codex.graph_enumeration.EnumerateCliques import enumerate_cliques


def main():
    data = iter(map(int, sys.stdin.buffer.read().split()))
    n, m = next(data), next(data)
    values = [next(data) for _ in range(n)]
    graph = [[] for _ in range(n)]
    for _ in range(m):
        u, v = next(data), next(data)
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
