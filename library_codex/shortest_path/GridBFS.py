"""壁を避けて、最寄りの始点からの移動回数と最短経路を求める。"""

from collections import deque


DIR4 = ((1, 0), (-1, 0), (0, 1), (0, -1))


def _four(grid, starts, blocked, gr, gc, h, w, dist):
    stride = w + 2
    free = bytearray(b'\0' + b'\1' * w + b'\0') * (h + 2)
    free[:stride] = free[-stride:] = bytes(stride)
    queue = deque()
    for r, c in starts:
        if not (0 <= r < h and 0 <= c < w):
            raise IndexError("start is outside the grid")
        pos = (r + 1) * stride + c + 1
        if free[pos]:
            free[pos] = 0
            queue.append(pos)
    end = (gr + 1) * stride + gc + 1
    if gr >= 0 and grid[gr][gc] == blocked:
        return -1
    steps = (stride, -stride, 1, -1)
    d = 0
    while queue:
        for _ in range(len(queue)):
            pos = queue.popleft()
            r, c = divmod(pos, stride)
            if grid[r - 1][c - 1] == blocked:
                continue
            if dist is not None:
                dist[r - 1][c - 1] = d
            if pos == end:
                return d
            for delta in steps:
                nxt = pos + delta
                if free[nxt]:
                    free[nxt] = 0
                    queue.append(nxt)
        d += 1
    return -1


def _distances(grid, start, moves, blocked, goal, scalar=False):
    h = len(grid)
    w = len(grid[0]) if h else 0
    if any(len(row) != w for row in grid):
        raise ValueError("grid must be rectangular")
    gr, gc = (-1, -1) if goal is None else goal
    if goal is not None and not (0 <= gr < h and 0 <= gc < w):
        raise IndexError("goal is outside the grid")
    if not isinstance(start, (tuple, list)):
        start = tuple(start)
    if start and isinstance(start[0], int):
        start = (start,)
    if moves is DIR4:
        dist = None if scalar else [[-1] * w for _ in range(h)]
        result = _four(grid, start, blocked, gr, gc, h, w, dist)
        return result if scalar else dist
    dist = [[-1] * w for _ in range(h)]
    queue = deque()
    for r, c in start:
        if not (0 <= r < h and 0 <= c < w):
            raise IndexError("start is outside the grid")
        if dist[r][c] < 0 and grid[r][c] != blocked:
            dist[r][c] = 0
            queue.append((r, c))
    if goal is not None and (dist[gr][gc] == 0 or grid[gr][gc] == blocked):
        return dist[gr][gc] if scalar else dist
    while queue:
        r, c = queue.popleft()
        if r == gr and c == gc:
            break
        d = dist[r][c] + 1
        for dr, dc in moves:
            i, j = r + dr, c + dc
            if 0 <= i < h and 0 <= j < w and dist[i][j] < 0 and grid[i][j] != blocked:
                dist[i][j] = d
                queue.append((i, j))
    return dist[gr][gc] if scalar else dist


def grid_bfs(grid, start, moves=DIR4, blocked="#"):
    return _distances(grid, start, tuple(moves), blocked, None)


def grid_shortest_path(grid, start, goal, moves=DIR4, blocked="#", *, restore=False):
    moves = tuple(moves)
    r, c = goal
    if not restore:
        return _distances(grid, start, moves, blocked, (r, c), True)
    dist = _distances(grid, start, moves, blocked, (r, c))
    return dist[r][c], grid_path(dist, (r, c), moves)


def grid_path(distance, goal, moves=DIR4):
    h = len(distance)
    w = len(distance[0]) if h else 0
    r, c = goal
    if not (0 <= r < h and 0 <= c < w):
        raise IndexError("goal is outside the grid")
    d = distance[r][c]
    if d < 0:
        return []
    moves = tuple(moves)
    path = [(r, c)]
    while d:
        d -= 1
        for dr, dc in moves:
            i, j = r - dr, c - dc
            if 0 <= i < h and 0 <= j < w and distance[i][j] == d:
                r, c = i, j
                path.append((r, c))
                break
        else:
            raise ValueError("no predecessor for the given distance and moves")
    path.reverse()
    return path
