def _lex_order(graph, indegree, check_unique, offsets=None):
    n = len(indegree)
    result = []
    levels = []
    size = n
    while size > 32:
        size = (size + 31) >> 5
        levels.append([0] * size)
    levels.append([0])
    top = levels[-1]
    down = levels[::-1]
    pending = n
    cursor = 0
    unique = check_unique and indegree.count(0) <= 1
    while True:
        if pending < n:
            node = pending
            pending = n
        elif top[0]:
            node = 0
            for row in down:
                bits = row[node]
                node = (node << 5) + (bits & -bits).bit_length() - 1
            block = node
            for row in levels:
                block >>= 5
                bits = row[block]
                row[block] = bits & (bits - 1)
                if row[block]:
                    break
        else:
            while cursor < n and indegree[cursor]:
                cursor += 1
            if cursor == n:
                break
            node = cursor
            cursor += 1
        result.append(node)
        added = 0
        edges = graph[node] if offsets is None else range(offsets[node], offsets[node + 1])
        for entry in edges:
            if offsets is not None:
                other = graph[entry]
            else:
                other = entry if isinstance(entry, int) else entry[0]
            indegree[other] -= 1
            if indegree[other] == 0:
                added += 1
                if other < cursor:
                    if pending < n:
                        if other < pending:
                            pending, other = other, pending
                    elif not top[0]:
                        pending = other
                        continue
                    block = other
                    for row in levels:
                        bit = 1 << (block & 31)
                        block >>= 5
                        bits = row[block]
                        row[block] = bits | bit
                        if bits:
                            break
        if added > 1:
            unique = False
    return result, unique
