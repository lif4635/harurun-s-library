"""辺listからbit mask形式の無向隣接表を作る。"""

def graph_from_edges(n, edges):
    """Build an undirected adjacency list from pairs."""
    graph = [[] for _ in range(n)]
    for u, v in edges:
        if u != v:
            graph[u].append(v)
            graph[v].append(u)
    return graph
'隣接頂点が異なる色になる最小色数と、各頂点の色を求める。'

def _graph_enumeration_chromatic_number_adjacency_masks(graph):
    n = len(graph)
    adj = [0] * n
    for v in range(n):
        a = 0
        for u in graph[v]:
            if u != v:
                a |= 1 << u
        adj[v] = a
    return adj

def _graph_enumeration_chromatic_number_component(adj, vertices, complement):
    seen = todo = vertices & -vertices
    while todo:
        bit = todo & -todo
        row = adj[bit.bit_length() - 1]
        add = (~row if complement else row) & vertices & ~seen
        seen |= add
        todo = todo ^ bit | add
    return seen

def _graph_enumeration_chromatic_number_search(adj, vertices, colors, budget):
    n = len(adj)
    forbidden = [0] * n
    blocked = [0] * n
    remaining = clique = vertices
    used = 0
    while clique:
        best_degree = -1
        candidates = clique
        while candidates:
            bit = candidates & -candidates
            candidates ^= bit
            v = bit.bit_length() - 1
            degree = (clique & adj[v]).bit_count()
            if degree > best_degree:
                chosen, best_degree = (v, degree)
        remaining ^= 1 << chosen
        clique &= adj[chosen]
        if colors is not None:
            colors[chosen] = used
        blocked[used] = neighbors = adj[chosen] & remaining
        while neighbors:
            bit = neighbors & -neighbors
            neighbors ^= bit
            forbidden[bit.bit_length() - 1] |= 1 << used
        used += 1
    lower = used
    best = vertices.bit_count() + 1
    path = []
    while True:
        if remaining:
            best_score = -1
            candidates = remaining
            while candidates:
                bit = candidates & -candidates
                candidates ^= bit
                u = bit.bit_length() - 1
                score = forbidden[u].bit_count() * n + (adj[u] & remaining).bit_count()
                if score > best_score:
                    v, best_score = (u, score)
            remaining ^= 1 << v
            choices = (1 << min(used + 1, best - 1)) - 1 & ~forbidden[v]
        else:
            best = used
            if colors is not None:
                for _, _, u, _, c, _ in path:
                    colors[u] = c
            if best == lower:
                return best
            choices = 0
        while not choices:
            if not path:
                return best
            remaining, used, v, choices, c, change = path.pop()
            blocked[c] ^= change
            while change:
                bit = change & -change
                change ^= bit
                forbidden[bit.bit_length() - 1] ^= 1 << c
            choices = choices & (1 << best - 1) - 1 if used < best else 0
            pending = choices
            while pending:
                bit = pending & -pending
                pending ^= bit
                if not (blocked[c] ^ blocked[bit.bit_length() - 1]) & remaining:
                    choices ^= bit
        budget -= 1
        if budget == 0:
            return None
        bit = choices & -choices
        c = bit.bit_length() - 1
        choices ^= bit
        change = adj[v] & remaining & ~blocked[c]
        path.append((remaining, used, v, choices, c, change))
        blocked[c] |= change
        while change:
            at = change & -change
            change ^= at
            forbidden[at.bit_length() - 1] |= bit
        if c == used:
            used += 1

def _graph_enumeration_chromatic_number_blocks(adj):
    n = len(adj)
    unseen = (1 << n) - 1
    active = 0
    back = [0] * n
    group = [0] * n
    blocks = []
    stack = []
    while unseen or stack:
        children = adj[stack[-1]] & unseen if stack else unseen
        if children:
            bit = children & -children
            v = bit.bit_length() - 1
            stack.append(v)
            unseen ^= bit
            back[v] = adj[v] & active
            active |= bit
            group[v] = bit
            continue
        v = stack.pop()
        active ^= 1 << v
        if stack:
            parent = stack[-1]
            reach = back[v] & ~(1 << parent)
            if reach:
                back[parent] |= reach
                group[parent] |= group[v]
            else:
                blocks.append((group[v], parent))
    return blocks

def _graph_enumeration_chromatic_number_solve_parts(adj, block, colors, budget, connected=False):
    tasks = [block]
    values = []
    while tasks:
        vertices = tasks.pop()
        if vertices <= 0:
            b = values.pop()
            a = values.pop()
            if not vertices:
                values.append(max(a, b))
            else:
                values.append(a + b)
                if colors is not None:
                    right = -vertices
                    while right:
                        bit = right & -right
                        right ^= bit
                        colors[bit.bit_length() - 1] += a
            continue
        if vertices & vertices - 1 == 0:
            values.append(1)
            continue
        for complement in (True,) if connected and vertices == block else (False, True):
            left = _graph_enumeration_chromatic_number_component(adj, vertices, complement)
            right = vertices ^ left
            if right:
                tasks.extend((-right if complement else 0, right, left))
                break
        else:
            count = _graph_enumeration_chromatic_number_search(adj, vertices, colors, budget)
            if count is None:
                return None
            values.append(count)
    return values[0]

def _graph_enumeration_chromatic_number_solve(graph, exact, colors):
    n = len(graph)
    if not n:
        return 0
    adj = _graph_enumeration_chromatic_number_adjacency_masks(graph)
    if n <= 8:
        return _graph_enumeration_chromatic_number_search(adj, (1 << n) - 1, colors, 0)
    if n <= 22:
        count = _graph_enumeration_chromatic_number_solve_parts(adj, (1 << n) - 1, colors, 64)
        if count is not None:
            return count
        if colors is not None:
            colors[:] = [0] * n
    budget = 4096 if colors is None and n <= 22 else 0
    answer = 1
    for others, anchor in reversed(_graph_enumeration_chromatic_number_blocks(adj)):
        if not others & others - 1:
            answer = max(answer, 2)
            if colors is not None:
                colors[others.bit_length() - 1] = int(colors[anchor] == 0)
            continue
        vertices = others | 1 << anchor
        if colors is not None:
            wanted = colors[anchor]
            colors[anchor] = 0
        count = _graph_enumeration_chromatic_number_solve_parts(adj, vertices, colors, budget, True)
        if count is None:
            return _graph_enumeration_chromatic_number_subset_count(adj, exact)
        answer = max(answer, count)
        if colors is not None and colors[anchor] != wanted:
            local = colors[anchor]
            while vertices:
                bit = vertices & -vertices
                vertices ^= bit
                v = bit.bit_length() - 1
                if colors[v] == local:
                    colors[v] = wanted
                elif colors[v] == wanted:
                    colors[v] = local
    return answer

def chromatic_number(graph, exact=False):
    return _graph_enumeration_chromatic_number_solve(graph, exact, None)

def chromatic_number_from_edges(n, edges, exact=False):
    return chromatic_number(graph_from_edges(n, edges), exact)

def minimum_vertex_coloring(graph):
    colors = [0] * len(graph)
    _graph_enumeration_chromatic_number_solve(graph, True, colors)
    return colors

def _graph_enumeration_chromatic_number_subset_count(adj, exact):
    n = len(adj)
    size = 1 << n
    independent = [0] * size
    independent[0] = 1
    for mask in range(1, size):
        bit = mask & -mask
        v = bit.bit_length() - 1
        rest = mask ^ bit
        independent[mask] = independent[rest] + independent[rest & ~adj[v]]
    hist = {}
    parity = n & 1
    for mask, count in enumerate(independent):
        sign = -1 if mask.bit_count() & 1 ^ parity else 1
        hist[count] = hist.get(count, 0) + sign
    terms = [(count, coefficient) for count, coefficient in hist.items() if coefficient]
    if exact:
        powers = [coefficient for _, coefficient in terms]
        for colors in range(1, n + 1):
            total = 0
            for i, (count, _) in enumerate(terms):
                value = powers[i] * count
                powers[i] = value
                total += value
            if total:
                return colors
        return n
    mod0 = 1000000021
    mod1 = 1000000033
    power0 = [coefficient % mod0 for _, coefficient in terms]
    power1 = [coefficient % mod1 for _, coefficient in terms]
    for colors in range(1, n + 1):
        total0 = total1 = 0
        for i, (count, _) in enumerate(terms):
            value0 = power0[i] * count % mod0
            value1 = power1[i] * count % mod1
            power0[i] = value0
            power1[i] = value1
            total0 += value0
            total1 += value1
        if total0 % mod0 or total1 % mod1:
            return colors
    return n
import sys
data = iter(map(int, sys.stdin.buffer.read().split()))
n, m = (next(data), next(data))
graph = [[] for _ in range(n)]
for _ in range(m):
    u, v = (next(data), next(data))
    graph[u].append(v)
    graph[v].append(u)
print(chromatic_number(graph, exact=True))
