"""過去の版を残して末尾への追加と先頭の削除ができるキュー。"""
from operator import index as _sequence_structure_persistent_queue_index

class PersistentQueue:
    __slots__ = ('value', 'parent', 'jump', 'span', 'head', 'tail', 'length')

    def __init__(self):
        self.value = []
        self.parent = [0]
        self.jump = [0]
        self.span = [0]
        self.head = [0]
        self.tail = [0]
        self.length = [0]

    def append(self, value, version=-1):
        parent = self.tail[version]
        length = self.length[version] + 1
        target = self.jump[parent]
        span = self.span[parent]
        if span == self.span[target]:
            self.jump.append(self.jump[target])
            self.span.append(2 * span + 1)
        else:
            self.jump.append(parent)
            self.span.append(1)
        self.value.append(value)
        self.parent.append(parent)
        self.head.append(self.head[version] if parent else len(self.value))
        self.tail.append(len(self.value))
        self.length.append(length)
        return len(self.tail) - 1
    push = append

    def popleft(self, version=-1):
        length = self.length[version]
        if not length:
            raise IndexError('pop from empty PersistentQueue')
        self.tail.append(self.tail[version] if length > 1 else 0)
        self.head.append(0)
        self.length.append(length - 1)
        return len(self.tail) - 1
    pop = popleft

    def _ancestor(self, node, steps):
        while steps:
            span = self.span[node]
            if span <= steps:
                steps -= span
                node = self.jump[node]
            else:
                steps -= 1
                node = self.parent[node]
        return node

    def front(self, version=-1):
        node = self.head[version]
        if not node:
            length = self.length[version]
            if not length:
                raise IndexError('front from empty PersistentQueue')
            node = self._ancestor(self.tail[version], length - 1)
            self.head[version] = node
        return self.value[node - 1]

    def back(self, version=-1):
        node = self.tail[version]
        if not node:
            raise IndexError('back from empty PersistentQueue')
        return self.value[node - 1]

    def get(self, index, version=-1):
        length = self.length[version]
        index = _sequence_structure_persistent_queue_index(index)
        if not 0 <= index < length:
            raise IndexError('index out of range')
        return self.value[self._ancestor(self.tail[version], length - 1 - index) - 1]

    def size(self, version=-1):
        return self.length[version]

    def __len__(self):
        return self.length[-1]

    def tolist(self, version=-1):
        node = self.tail[version]
        values = []
        for _ in range(self.length[version]):
            values.append(self.value[node - 1])
            node = self.parent[node]
        values.reverse()
        return values

    def __str__(self):
        return str(self.tolist())

    def __repr__(self):
        return f'PersistentQueue({self.tolist()!r})'
import sys
read = sys.stdin.buffer.readline
queue = PersistentQueue()
answers = []
for _ in range(int(read())):
    query = list(map(int, read().split()))
    version = query[1] + 1
    if query[0] == 0:
        queue.append(query[2], version)
    else:
        answers.append(str(queue.front(version)))
        queue.popleft(version)
sys.stdout.write('\n'.join(answers) + '\n')
