"""順序・k番目・前後要素を対数時間で扱う乱択平衡二分探索木。"""
from operator import add

class TreapSet:
    __slots__ = ('root', 'key', 'priority', 'left', 'right', 'parent', 'size', 'state', '_free')

    def __init__(self, values=()):
        self.root = -1
        self.key = []
        self.priority = []
        self.left = []
        self.right = []
        self.parent = []
        self.size = []
        self.state = 11400714819323198485
        self._free = -1
        tail = -1
        descending = None
        it = iter(values)
        for value in it:
            if tail < 0:
                self.root = tail = self._new(value)
                continue
            previous = self.key[tail]
            if previous == value:
                continue
            if descending is None:
                descending = value < previous
                (outer, inner) = (self.left, self.right) if descending else (self.right, self.left)
            elif (value < previous) != descending:
                self._update_up(tail)
                self.add(value)
                for key in it:
                    self.add(key)
                return
            node = self._new(value)
            child = -1
            while tail >= 0 and self.priority[node] < self.priority[tail]:
                self._update(tail)
                child = tail
                tail = self.parent[tail]
            if child >= 0:
                inner[node] = child
                self.parent[child] = node
            if tail < 0:
                self.root = node
            else:
                outer[tail] = node
                self.parent[node] = tail
            tail = node
        if tail >= 0:
            self._update_up(tail)

    def _random(self):
        value = self.state
        value ^= value << 7 & (1 << 64) - 1
        value ^= value >> 9
        self.state = value
        return value

    def _new(self, key):
        node = self._free
        if node >= 0:
            self._free = self.parent[node]
            self.key[node] = key
            self.priority[node] = self._random()
            self.parent[node] = -1
            self.size[node] = 1
            return node
        node = len(self.key)
        self.key.append(key)
        self.priority.append(self._random())
        self.left.append(-1)
        self.right.append(-1)
        self.parent.append(-1)
        self.size.append(1)
        return node

    def _update(self, node):
        left = self.left[node]
        right = self.right[node]
        self.size[node] = 1 + (self.size[left] if left >= 0 else 0) + (self.size[right] if right >= 0 else 0)

    def _update_up(self, node):
        while node >= 0:
            self._update(node)
            node = self.parent[node]

    def _rotate(self, node):
        parent = self.parent[node]
        grandparent = self.parent[parent]
        if self.left[parent] == node:
            middle = self.right[node]
            self.right[node] = parent
            self.left[parent] = middle
        else:
            middle = self.left[node]
            self.left[node] = parent
            self.right[parent] = middle
        if middle >= 0:
            self.parent[middle] = parent
        self.parent[parent] = node
        self.parent[node] = grandparent
        if grandparent < 0:
            self.root = node
        elif self.left[grandparent] == parent:
            self.left[grandparent] = node
        else:
            self.right[grandparent] = node
        self._update(parent)
        self._update(node)

    def _find(self, key):
        node = self.root
        while node >= 0:
            current = self.key[node]
            if key == current:
                return node
            node = self.left[node] if key < current else self.right[node]
        return -1

    def add(self, key):
        if self.root < 0:
            self.root = self._new(key)
            return True
        node = self.root
        while True:
            current = self.key[node]
            if key == current:
                return False
            if key < current:
                child = self.left[node]
                if child < 0:
                    child = self._new(key)
                    self.left[node] = child
                    self.parent[child] = node
                    break
            else:
                child = self.right[node]
                if child < 0:
                    child = self._new(key)
                    self.right[node] = child
                    self.parent[child] = node
                    break
            node = child
        self._update_up(node)
        while self.parent[child] >= 0 and self.priority[child] < self.priority[self.parent[child]]:
            self._rotate(child)
        self._update_up(self.parent[child])
        return True
    insert = add

    def discard(self, key):
        node = self._find(key)
        if node < 0:
            return False
        while self.left[node] >= 0 and self.right[node] >= 0:
            left = self.left[node]
            right = self.right[node]
            if self.priority[left] < self.priority[right]:
                self._rotate(left)
            else:
                self._rotate(right)
        parent = self.parent[node]
        child = self.left[node] if self.left[node] >= 0 else self.right[node]
        if child >= 0:
            self.parent[child] = parent
        if parent < 0:
            self.root = child
        elif self.left[parent] == node:
            self.left[parent] = child
        else:
            self.right[parent] = child
        self._update_up(parent)
        self.left[node] = self.right[node] = -1
        self.key[node] = 0
        self.size[node] = 0
        self.parent[node] = self._free
        self._free = node
        return True
    erase = discard

    def compact(self):
        if self._free < 0:
            return
        n = len(self)
        nodes = [self.root] if n else []
        left = [-1] * n
        right = [-1] * n
        parent = [-1] * n
        for (i, node) in enumerate(nodes):
            child = self.left[node]
            if child >= 0:
                left[i] = len(nodes)
                parent[len(nodes)] = i
                nodes.append(child)
            child = self.right[node]
            if child >= 0:
                right[i] = len(nodes)
                parent[len(nodes)] = i
                nodes.append(child)
        key = [self.key[node] for node in nodes]
        priority = [self.priority[node] for node in nodes]
        size = [self.size[node] for node in nodes]
        (self.key, self.priority, self.size) = (key, priority, size)
        (self.left, self.right, self.parent) = (left, right, parent)
        self.root = 0 if n else -1
        self._free = -1

    def bisect_left(self, key):
        node = self.root
        result = 0
        while node >= 0:
            left = self.left[node]
            left_size = self.size[left] if left >= 0 else 0
            if self.key[node] < key:
                result += left_size + 1
                node = self.right[node]
            else:
                node = left
        return result
    lower_bound = bisect_left

    def bisect_right(self, key):
        node = self.root
        result = 0
        while node >= 0:
            left = self.left[node]
            left_size = self.size[left] if left >= 0 else 0
            if self.key[node] <= key:
                result += left_size + 1
                node = self.right[node]
            else:
                node = left
        return result
    upper_bound = bisect_right

    def kth(self, index):
        if index < 0 or index >= len(self):
            raise IndexError('kth index out of range')
        node = self.root
        while True:
            left = self.left[node]
            left_size = self.size[left] if left >= 0 else 0
            if index < left_size:
                node = left
            elif index == left_size:
                return self.key[node]
            else:
                index -= left_size + 1
                node = self.right[node]

    def ge(self, key, default=None):
        node = self.root
        while node >= 0:
            current = self.key[node]
            if current < key:
                node = self.right[node]
            else:
                default = current
                node = self.left[node]
        return default

    def gt(self, key, default=None):
        node = self.root
        while node >= 0:
            current = self.key[node]
            if current <= key:
                node = self.right[node]
            else:
                default = current
                node = self.left[node]
        return default

    def le(self, key, default=None):
        node = self.root
        while node >= 0:
            current = self.key[node]
            if current <= key:
                default = current
                node = self.right[node]
            else:
                node = self.left[node]
        return default

    def lt(self, key, default=None):
        node = self.root
        while node >= 0:
            current = self.key[node]
            if current < key:
                default = current
                node = self.right[node]
            else:
                node = self.left[node]
        return default

    def min(self):
        return self.kth(0)

    def max(self):
        return self.kth(len(self) - 1)

    def __contains__(self, key):
        return self._find(key) >= 0

    def __len__(self):
        root = self.root
        return self.size[root] if root >= 0 else 0

    def __iter__(self):
        stack = []
        node = self.root
        while stack or node >= 0:
            while node >= 0:
                stack.append(node)
                node = self.left[node]
            node = stack.pop()
            yield self.key[node]
            node = self.right[node]

    def tolist(self):
        """保持するkeyを昇順listで返す。O(N)。"""
        return list(self)

    def __str__(self):
        return str(self.tolist())

    def __repr__(self):
        return 'TreapSet(%r)' % self.tolist()
import sys

def main():
    read = sys.stdin.buffer.readline
    (n, q) = map(int, read().split())
    tree = TreapSet(map(int, read().split()))
    answer = []
    for _ in range(q):
        (kind, value) = map(int, read().split())
        if kind == 0:
            tree.add(value)
        elif kind == 1:
            tree.discard(value)
        elif kind == 2:
            answer.append(str(tree.kth(value - 1) if value <= len(tree) else -1))
        elif kind == 3:
            answer.append(str(tree.bisect_right(value)))
        elif kind == 4:
            answer.append(str(tree.le(value, -1)))
        else:
            answer.append(str(tree.ge(value, -1)))
    sys.stdout.write('\n'.join(answer))
if __name__ == '__main__':
    main()
