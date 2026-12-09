"""値、フロー、グラフの現在状態をHaru Deskの右側へ送る。"""

import ast
import hashlib
import json
import linecache
import math
import os
import re
import sys
import tempfile
import time


def _debug_enabled():
    return os.environ.get("HARU_DUMP_ENABLED", "1").strip().lower() not in {"0", "false", "off", "no"}


def _debug_call(frame, names):
    filename = frame.f_code.co_filename
    line = frame.f_lineno
    expression = None
    try:
        source = "".join(linecache.getlines(filename))
        tree = ast.parse(source, filename)
        candidates = []
        for node in ast.walk(tree):
            if not isinstance(node, ast.Call) or not node.args:
                continue
            function = node.func
            function_name = function.id if isinstance(function, ast.Name) else function.attr if isinstance(function, ast.Attribute) else ""
            if function_name not in names or not node.lineno <= line <= getattr(node, "end_lineno", node.lineno):
                continue
            candidates.append(node)
        if candidates:
            call = min(candidates, key=lambda node: (getattr(node, "end_lineno", node.lineno) - node.lineno, node.col_offset))
            expression = ast.get_source_segment(source, call.args[0])
    except (OSError, SyntaxError, TypeError, ValueError):
        pass
    display_file = filename
    display_line = line
    original = os.environ.get("HARU_DUMP_SOURCE")
    try:
        start = int(os.environ.get("HARU_DUMP_SOURCE_START", "1"))
    except ValueError:
        start = 1
    if original and line >= start:
        display_file = original
        display_line = line - start + 1
    if expression:
        expression = re.sub(r"\s+", " ", expression).strip()[:200]
    return expression, {"file": os.path.abspath(display_file), "line": max(1, display_line)}


def _debug_symbols(frame):
    result = []
    seen = set()
    for scope in (frame.f_globals, frame.f_locals):
        for name, value in scope.items():
            upper = name.upper()
            if "INF" not in upper or not isinstance(value, (int, float)) or isinstance(value, bool):
                continue
            key = (type(value), value)
            if key in seen:
                continue
            seen.add(key)
            result.append((name, value))
    result.sort(key=lambda item: (item[0].upper() != "INF", len(item[0]), item[0]))
    return result


def _debug_symbol(value, symbols):
    if not isinstance(value, (int, float)) or isinstance(value, bool):
        return None
    for name, marker in symbols:
        if type(value) is type(marker) and value == marker:
            return name
    for name, marker in symbols:
        if marker > 0 and abs(value) * 2 >= marker:
            return "-" + name if value < 0 else name
    if isinstance(value, float):
        if math.isinf(value):
            return "INF" if value > 0 else "-INF"
        if math.isnan(value):
            return "NaN"
    return None


def _debug_segments(value, frame):
    symbols = _debug_symbols(frame)
    segments = []
    seen = set()
    count = 0

    def add(text, kind=None, raw=None):
        text = str(text)
        if len(segments) >= 20000:
            raise ValueError("dump supports at most 20000 display segments")
        if len(text) > 20000:
            raise ValueError("dump values must be at most 20000 characters")
        segment = {"text": text}
        if kind:
            segment["kind"] = kind
        if raw is not None:
            segment["raw"] = str(raw)[:20000]
        segments.append(segment)

    stack = [(0, value, 0)]
    while stack:
        action, item, depth = stack.pop()
        if action == 1:
            add(item)
            continue
        if action == 2:
            seen.remove(item)
            continue
        count += 1
        if count > 10000:
            raise ValueError("dump supports at most 10000 values")
        symbol = _debug_symbol(item, symbols)
        if symbol is not None:
            add(symbol, "symbol", repr(item))
            continue
        if item is None or isinstance(item, bool):
            add(repr(item), "literal")
            continue
        if isinstance(item, (int, float)):
            add(repr(item), "number")
            continue
        if isinstance(item, (str, bytes)):
            add(repr(item), "string")
            continue
        if depth >= 10:
            add("…", "value")
            continue
        if hasattr(item, "tolist"):
            item = item.tolist()
        if isinstance(item, (list, tuple, dict, set, frozenset)):
            if len(item) > 10000:
                raise ValueError("dump supports at most 10000 values")
            identity = id(item)
            if identity in seen:
                add("<cycle>", "value")
                continue
            seen.add(identity)
            stack.append((2, identity, 0))
            if isinstance(item, dict):
                add("{")
                stack.append((1, "}", 0))
                for index, (key, mapped) in reversed(list(enumerate(item.items()))):
                    stack.append((0, mapped, depth + 1))
                    stack.append((1, ": ", 0))
                    stack.append((0, key, depth + 1))
                    if index:
                        stack.append((1, ", ", 0))
            else:
                values = sorted(item, key=repr) if isinstance(item, (set, frozenset)) else item
                left, right = ("{", "}") if isinstance(item, (set, frozenset)) else ("[", "]") if isinstance(item, list) else ("(", ")")
                add(left)
                stack.append((1, right, 0))
                if isinstance(item, tuple) and len(item) == 1:
                    stack.append((1, ",", 0))
                for index in range(len(values) - 1, -1, -1):
                    stack.append((0, values[index], depth + 1))
                    if index:
                        stack.append((1, ", ", 0))
            continue
        add(repr(item), "value")

    return segments


def _debug_number(value):
    if not isinstance(value, (int, float)) or isinstance(value, bool):
        raise TypeError("edge values must be numbers")
    if isinstance(value, float) and not math.isfinite(value):
        raise ValueError("edge values must be finite")
    text = str(value)
    if len(text) > 1000:
        raise ValueError("edge numbers must be at most 1000 characters")
    return text


def _debug_vertices(n, labels, positions):
    if not isinstance(n, int) or not 0 <= n <= 500:
        raise ValueError("viewer supports 0 to 500 vertices")
    if labels is not None and len(labels) != n:
        raise ValueError("labels must contain one label per vertex")
    if positions is not None and len(positions) != n:
        raise ValueError("positions must contain one [x, y] per vertex")
    nodes = []
    for i in range(n):
        node = {"id": i, "label": str(i if labels is None else labels[i])}
        if len(node["label"]) > 20000:
            raise ValueError("labels must be at most 20000 characters")
        if positions is not None:
            x, y = positions[i]
            if not math.isfinite(x) or not math.isfinite(y):
                raise ValueError("positions must be finite")
            node["position"] = [float(x), float(y)]
        nodes.append(node)
    return nodes


def _debug_endpoint(v, n):
    if not isinstance(v, int) or not 0 <= v < n:
        raise ValueError("edge endpoint outside graph")


def _debug_write(payload, name, directory):
    name = str(name)
    if len(name) > 200:
        raise ValueError("name must be at most 200 characters")
    payload.update(schemaVersion=1, name=name, pid=os.getpid(), capturedAt=time.time_ns() // 1000000)
    text = json.dumps(payload, ensure_ascii=True, allow_nan=False, separators=(",", ":"))
    if len(text) > 2 * 1024 * 1024:
        raise ValueError("snapshot exceeds 2 MiB; select a smaller graph or array")
    directory = os.path.abspath(directory or os.environ.get("HARU_DUMP_DIR") or ".haru-dump")
    os.makedirs(directory, exist_ok=True)
    key = hashlib.sha256(name.encode()).hexdigest()[:16]
    destination = os.path.join(directory, str(os.getpid()) + "-" + key + ".json")
    fd, temporary = tempfile.mkstemp(prefix=".snapshot-", suffix=".tmp", dir=directory)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as stream:
            stream.write(text)
        os.replace(temporary, destination)
    finally:
        if os.path.exists(temporary):
            os.unlink(temporary)
    return destination


def dump_flow(graph, source=None, sink=None, *, name="flow", labels=None, positions=None, directory=None):
    """現在の辺の容量・流量・残余容量をJSONへ保存する。グラフは変更しない。"""
    if not _debug_enabled():
        return None
    n = graph.n
    nodes = _debug_vertices(n, labels, positions)
    for vertex in (source, sink):
        if vertex is not None:
            _debug_endpoint(vertex, n)
    if source is not None and source == sink:
        raise ValueError("source and sink must differ")
    edges = []
    adjacency = [[] for _ in range(n)]
    balance = [0] * n
    ordinary = True
    for i, row in enumerate(graph.edges()):
        if i >= 3000:
            raise ValueError("viewer supports at most 3000 edges")
        cost = None
        lower = 0
        if len(row) == 4:
            u, v, capacity, flow = row
        elif len(row) == 5:
            u, v, capacity, flow, cost = row
            ordinary = False
        elif len(row) == 6:
            u, v, lower, capacity, cost, flow = row
            ordinary = False
        else:
            raise TypeError("unsupported flow edge format")
        _debug_endpoint(u, n)
        _debug_endpoint(v, n)
        edge = {"id": i, "from": u, "to": v, "capacity": _debug_number(capacity),
                "flow": _debug_number(flow), "lower": _debug_number(lower),
                "forward": _debug_number(capacity - flow), "reverse": _debug_number(flow - lower)}
        if not lower <= flow <= capacity:
            raise ValueError("flow outside bounds; b-flow must have a feasible solution")
        if cost is not None:
            edge["cost"] = _debug_number(cost)
        edges.append(edge)
        if capacity > flow:
            adjacency[u].append(v)
        if flow > lower:
            adjacency[v].append(u)
        balance[u] += flow
        balance[v] -= flow
    reachable = [False] * n
    if source is not None:
        reachable[source] = True
        queue = [source]
        for u in queue:
            for v in adjacency[u]:
                if not reachable[v]:
                    reachable[v] = True
                    queue.append(v)
    feasible = source is not None and sink is not None and all(
        balance[i] == 0 for i in range(n) if i != source and i != sink
    ) and balance[source] >= 0 and balance[source] == -balance[sink]
    minimum = bool(ordinary and feasible and not reachable[sink])
    return _debug_write({"kind": "flow", "nodes": nodes, "edges": edges, "directed": True,
                   "source": source, "sink": sink, "reachable": reachable,
                   "minimumCut": minimum}, name, directory)


def dump_graph(n, edges, *, directed=False, name="graph", labels=None, positions=None, directory=None):
    """辺listのグラフや木をJSONへ保存する。辺は(u, v)または(u, v, weight)。"""
    if not _debug_enabled():
        return None
    nodes = _debug_vertices(n, labels, positions)
    result = []
    for i, row in enumerate(edges):
        if i >= 3000:
            raise ValueError("viewer supports at most 3000 edges")
        if len(row) not in (2, 3):
            raise ValueError("edges must be (u, v) or (u, v, weight)")
        u, v = row[:2]
        _debug_endpoint(u, n)
        _debug_endpoint(v, n)
        edge = {"id": i, "from": u, "to": v}
        if len(row) == 3:
            edge["weight"] = _debug_number(row[2])
        result.append(edge)
    return _debug_write({"kind": "graph", "nodes": nodes, "edges": result,
                   "directed": bool(directed)}, name, directory)


def _debug_dump(value, frame, names, name, directory):
    if not _debug_enabled():
        return None
    expression, source = _debug_call(frame, names)
    label = str(name if name is not None else expression or "dump")
    return _debug_write({"kind": "dump", "expression": expression or label,
                         "segments": _debug_segments(value, frame), "source": source}, label, directory)


def dump(value, *, name=None, directory=None):
    """値の式名、呼び出し位置、特殊値をHaru Deskへ保存する。"""
    return _debug_dump(value, sys._getframe(1), {"dump"}, name, directory)


def dump_array(values, *, name=None, directory=None):
    """列またはtolist()を持つ構造をdumpと同じテキスト形式で保存する。"""
    if not _debug_enabled():
        return None
    if not hasattr(values, "tolist") and not isinstance(values, (list, tuple, dict, set, frozenset, str, bytes)):
        result = []
        for value in values:
            if len(result) >= 10000:
                raise ValueError("dump supports at most 10000 values")
            result.append(value)
        values = result
    return _debug_dump(values, sys._getframe(1), {"dump_array"}, name, directory)
