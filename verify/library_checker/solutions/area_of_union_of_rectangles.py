"""軸に平行な長方形の和集合の面積と周長を求める。"""

def union_rectangle_area(rectangles):
    return _spatial_structure_union_rectangle_measure(rectangles, False)

def union_rectangle_perimeter(rectangles):
    return _spatial_structure_union_rectangle_measure(rectangles, True)

def _spatial_structure_union_rectangle_measure(rectangles, perimeter):
    valid = []
    xs = set()
    ys = set()
    for (left, right, bottom, top) in rectangles:
        if left < right and bottom < top:
            valid.append((left, right, bottom, top))
            xs.add(left)
            xs.add(right)
            ys.add(bottom)
            ys.add(top)
    if not valid:
        return 0
    xs = sorted(xs)
    ys = sorted(ys)
    if len(xs) == 2 or len(ys) == 2:
        if len(xs) == 2:
            return _spatial_structure_union_rectangle_strip(valid, ys, xs[1] - xs[0], 2, perimeter)
        return _spatial_structure_union_rectangle_strip(valid, xs, ys[1] - ys[0], 0, perimeter)
    if perimeter:
        return _spatial_structure_union_rectangle_sweep(valid, xs, ys, 0, True) + _spatial_structure_union_rectangle_sweep(valid, ys, xs, 2, True)
    if len(xs) < len(ys):
        return _spatial_structure_union_rectangle_sweep(valid, ys, xs, 2, False)
    return _spatial_structure_union_rectangle_sweep(valid, xs, ys, 0, False)

def _spatial_structure_union_rectangle_strip(rectangles, coords, width, axis, perimeter):
    delta = dict.fromkeys(coords, 0)
    for r in rectangles:
        delta[r[axis]] += 1
        delta[r[axis + 1]] -= 1
    count = length = cover = 0
    for x in coords:
        if not cover:
            start = x
            count += 1
        cover += delta[x]
        if not cover:
            length += x - start
    return 2 * (length + count * width) if perimeter else length * width

def _spatial_structure_union_rectangle_sweep(rectangles, xs, ys, sweep_axis, perimeter):
    interval_axis = 2 - sweep_axis
    x_index = {value: i for (i, value) in enumerate(xs)}
    y_index = {value: i for (i, value) in enumerate(ys)}
    heads = [-1] * (2 * len(xs) if perimeter else len(xs))
    links = [0] * (2 * len(rectangles))
    lowers = [0] * len(rectangles)
    uppers = [0] * len(rectangles)
    for (i, rectangle) in enumerate(rectangles):
        lowers[i] = y_index[rectangle[interval_axis]]
        uppers[i] = y_index[rectangle[interval_axis + 1]]
        left = x_index[rectangle[sweep_axis]]
        right = x_index[rectangle[sweep_axis + 1]]
        if perimeter:
            left *= 2
            right = 2 * right + 1
        event = i << 1
        links[event] = heads[left]
        heads[left] = event
        links[event | 1] = heads[right]
        heads[right] = event | 1
    del x_index, y_index
    size = len(ys) - 1
    cover = [0] * (size << 1)
    uncovered = [0] * size + [ys[i + 1] - ys[i] for i in range(size)]
    for node in range(size - 1, 0, -1):
        uncovered[node] = uncovered[node << 1] + uncovered[node << 1 | 1]
    total = ys[-1] - ys[0]
    result = previous = 0
    for position in range(len(heads) if perimeter else len(xs) - 1):
        event = heads[position]
        while event != -1:
            index = event >> 1
            delta = 1 - ((event & 1) << 1)
            left = lowers[index] + size
            right = uppers[index] + size
            if left + 1 == right:
                cover[left] += delta
                left_path = 0
                right_path = left >> 1
                left = right
            else:
                left_path = left // (left & -left) >> 1
                right_path = right // (right & -right) - 1 >> 1
            while left < right:
                if left & 1:
                    cover[left] += delta
                    left += 1
                if right & 1:
                    right -= 1
                    cover[right] += delta
                left >>= 1
                right >>= 1
            while left_path:
                child = left_path << 1
                uncovered[left_path] = (0 if cover[child] else uncovered[child]) + (0 if cover[child | 1] else uncovered[child | 1])
                left_path >>= 1
            while right_path:
                child = right_path << 1
                uncovered[right_path] = (0 if cover[child] else uncovered[child]) + (0 if cover[child | 1] else uncovered[child | 1])
                right_path >>= 1
            event = links[event]
        length = total - (0 if cover[1] else uncovered[1])
        if perimeter:
            result += abs(length - previous)
            previous = length
        else:
            result += length * (xs[position + 1] - xs[position])
    return result

class UnionRectangle:
    __slots__ = ('rectangles',)

    def __init__(self):
        self.rectangles = []

    def add(self, left, right, bottom, top):
        self.rectangles.append((left, right, bottom, top))

    def run(self):
        return union_rectangle_area(self.rectangles)

    def perimeter(self):
        return union_rectangle_perimeter(self.rectangles)

    def tolist(self):
        return self.rectangles[:]

    def __str__(self):
        return str(self.rectangles)

    def __repr__(self):
        return 'UnionRectangle(' + str(self.rectangles) + ')'
import sys
read = sys.stdin.buffer.readline
rectangles = []
for _ in range(int(read())):
    (left, bottom, right, top) = map(int, read().split())
    rectangles.append((left, right, bottom, top))
print(union_rectangle_area(rectangles))
