class FastSet:
    __slots__ = ('n', 'level', 'size')

    def __init__(self, size, values=()):
        if size < 0:
            raise ValueError('size must be nonnegative')
        full = isinstance(values, range) and values == range(size)
        level = []
        length = size
        while True:
            words = [(1 << 64) - 1 if full else 0] * (length + 63 >> 6)
            if full and length & 63:
                words[-1] = (1 << (length & 63)) - 1
            level.append(words)
            if length <= 64:
                break
            length = length + 63 >> 6
        self.n = size
        self.level = level
        self.size = size if full else 0
        if full:
            return
        leaf = level[0]
        if type(values) not in (list, tuple, range) or len(values) <= len(leaf):
            for value in values:
                self.add(value)
            return
        for value in values:
            if not 0 <= value < size:
                raise IndexError('value is out of range')
            leaf[value >> 6] |= 1 << (value & 63)
        self.size = sum((word.bit_count() for word in leaf))
        self._build()

    @classmethod
    def from_bits(cls, bits):
        if isinstance(bits, bytes):
            (zero, one) = (48, 49)
        elif isinstance(bits, str):
            (zero, one) = ('0', '1')
        else:
            raise TypeError('bits must be str or bytes')
        count = bits.count(one)
        if count + bits.count(zero) != len(bits):
            raise ValueError('expected only 0 and 1')
        if count == len(bits):
            return cls(count, range(count))
        result = cls(len(bits))
        if not count:
            return result
        if count * 64 <= len(bits):
            i = bits.find(one)
            while i >= 0:
                result.add(i)
                i = bits.find(one, i + 1)
            return result
        leaf = result.level[0]
        for i in range(0, len(bits), 64):
            leaf[i >> 6] = int(bits[i:i + 64][::-1], 2)
        result.size = count
        result._build()
        return result

    def _build(self):
        child = self.level[0]
        for parent in self.level[1:]:
            for (i, word) in enumerate(child):
                if word:
                    parent[i >> 6] |= 1 << (i & 63)
            child = parent

    def add(self, value):
        if not 0 <= value < self.n:
            raise IndexError('value is out of range')
        level = self.level
        index = value
        word_index = index >> 6
        mask = 1 << (index & 63)
        if level[0][word_index] & mask:
            return False
        self.size += 1
        for words in level:
            word_index = index >> 6
            mask = 1 << (index & 63)
            old = words[word_index]
            words[word_index] = old | mask
            if old:
                break
            index = word_index
        return True
    insert = add

    def discard(self, value):
        if not 0 <= value < self.n:
            return False
        level = self.level
        index = value
        word_index = index >> 6
        mask = 1 << (index & 63)
        if not level[0][word_index] & mask:
            return False
        self.size -= 1
        for words in level:
            word_index = index >> 6
            words[word_index] &= ~(1 << (index & 63))
            if words[word_index]:
                break
            index = word_index
        return True
    erase = discard

    def next(self, value):
        if value < 0:
            value = 0
        if value >= self.n:
            return -1
        index = value
        found_level = -1
        for (height, words) in enumerate(self.level):
            word_index = index >> 6
            if word_index >= len(words):
                return -1
            shifted = words[word_index] >> (index & 63)
            if shifted:
                index += (shifted & -shifted).bit_length() - 1
                found_level = height
                break
            index = word_index + 1
        if found_level < 0:
            return -1
        for height in range(found_level - 1, -1, -1):
            index <<= 6
            word = self.level[height][index >> 6]
            index += (word & -word).bit_length() - 1
        return index if index < self.n else -1
    ge = next

    def prev(self, value):
        if value >= self.n:
            value = self.n - 1
        if value < 0:
            return -1
        index = value
        found_level = -1
        for (height, words) in enumerate(self.level):
            word_index = index >> 6
            mask = words[word_index] & (1 << (index & 63) + 1) - 1
            if mask:
                index = (word_index << 6) + mask.bit_length() - 1
                found_level = height
                break
            if word_index == 0:
                return -1
            index = word_index - 1
        if found_level < 0:
            return -1
        for height in range(found_level - 1, -1, -1):
            index = index << 6 | 63
            words = self.level[height]
            word_index = index >> 6
            if word_index >= len(words):
                word_index = len(words) - 1
            word = words[word_index]
            index = (word_index << 6) + word.bit_length() - 1
        return index
    le = prev

    def min(self):
        value = self.next(0)
        if value < 0:
            raise ValueError('min of empty FastSet')
        return value

    def max(self):
        value = self.prev(self.n - 1)
        if value < 0:
            raise ValueError('max of empty FastSet')
        return value

    def __contains__(self, value):
        return 0 <= value < self.n and bool(self.level[0][value >> 6] >> (value & 63) & 1)

    def __len__(self):
        return self.size

    def tolist(self):
        """保持する整数を昇順listで返す。O(K log_64 N)。"""
        result = []
        value = self.next(0)
        while value >= 0:
            result.append(value)
            value = self.next(value + 1)
        return result

    def __str__(self):
        return str(self.tolist())

    def __repr__(self):
        return 'FastSet(%r)' % self.tolist()
import sys

def solve():
    read = sys.stdin.buffer.readline
    (n, q) = map(int, read().split())
    initial = read().strip()
    tree = FastSet.from_bits(initial)
    answer = []
    for _ in range(q):
        (t, k) = map(int, read().split())
        if t == 0:
            tree.add(k)
        elif t == 1:
            tree.discard(k)
        elif t == 2:
            answer.append(int(k in tree))
        elif t == 3:
            answer.append(tree.next(k))
        else:
            answer.append(tree.prev(k))
    print('\n'.join(map(str, answer)))
solve()
