"""固定長のビット列を更新し、区間内の 1 の個数や前後の位置を求める。"""

class BitSet:
    __slots__ = ("n", "bits", "mask", "_rank")

    def __init__(self, size, value=0):
        if size < 0:
            raise ValueError("size must be nonnegative")
        mask = (1 << size) - 1
        self.n = size
        self.bits = int(value) & mask
        self.mask = mask
        self._rank = None

    def _check(self, index):
        if not 0 <= index < self.n:
            raise IndexError("bit index out of range")

    def set(self, index, value=True):
        self._check(index)
        self._rank = None
        if value:
            self.bits |= 1 << index
        else:
            self.bits &= ~(1 << index)

    def reset(self, index=None):
        if index is None:
            self.bits = 0
            self._rank = None
        else:
            self.set(index, False)

    def flip(self, index=None):
        if index is None:
            self.bits ^= self.mask
        else:
            self._check(index)
            self.bits ^= 1 << index
        self._rank = None

    def _range_mask(self, left, right):
        if not 0 <= left <= right <= self.n:
            raise IndexError("invalid bit range")
        return ((1 << (right - left)) - 1) << left

    def set_range(self, left, right, value=True):
        mask = self._range_mask(left, right)
        if mask:
            self.bits = self.bits | mask if value else self.bits & ~mask
            self._rank = None

    def flip_range(self, left, right):
        mask = self._range_mask(left, right)
        if mask:
            self.bits ^= mask
            self._rank = None

    def get(self, index):
        self._check(index)
        return self.bits >> index & 1

    def build_rank(self):
        from struct import iter_unpack

        size = (self.n >> 5) + 1
        data = self.bits.to_bytes(size * 4, "little")
        words = [w for w, in iter_unpack("<I", data)]
        prefix = [0] * size
        for i in range(1, size):
            prefix[i] = prefix[i - 1] + words[i - 1].bit_count()
        self._rank = self.bits, words, prefix

    def count(self, left=0, right=None):
        if right is None:
            if left == 0 and self._rank is None:
                return self.bits.bit_count()
            right = self.n
        if not 0 <= left <= right <= self.n:
            raise IndexError("invalid bit range")
        if left == right:
            return 0
        if self._rank is not None and self._rank[0] is self.bits:
            _, words, prefix = self._rank
            a = left >> 5
            b = right >> 5
            lo = (words[a] & ((1 << (left & 31)) - 1)).bit_count()
            hi = (words[b] & ((1 << (right & 31)) - 1)).bit_count()
            return prefix[b] - prefix[a] + hi - lo
        bits = self.bits >> left
        if right != self.n:
            bits &= (1 << (right - left)) - 1
        return bits.bit_count()

    def any(self):
        return bool(self.bits)

    def all(self):
        return self.bits == self.mask

    def find_next(self, index):
        shifted = self.bits >> max(0, index)
        if not shifted:
            return -1
        return max(0, index) + (shifted & -shifted).bit_length() - 1

    def find_prev(self, index):
        if index < 0:
            return -1
        value = self.bits & ((1 << (min(index, self.n - 1) + 1)) - 1)
        return value.bit_length() - 1

    def __getitem__(self, index):
        return self.get(index)

    def __len__(self):
        return self.n

    def __int__(self):
        return self.bits

    def __and__(self, other):
        return BitSet(max(self.n, other.n), self.bits & other.bits)

    def __or__(self, other):
        return BitSet(max(self.n, other.n), self.bits | other.bits)

    def __xor__(self, other):
        return BitSet(max(self.n, other.n), self.bits ^ other.bits)

    def __invert__(self):
        return BitSet(self.n, self.bits ^ self.mask)

    def __lshift__(self, shift):
        return BitSet(self.n, 0 if shift >= self.n else self.bits << shift)

    def __rshift__(self, shift):
        return BitSet(self.n, 0 if shift >= self.n else self.bits >> shift)

    def tolist(self):
        result = []
        data = self.bits.to_bytes((self.bits.bit_length() + 7) >> 3, "little")
        for i, byte in enumerate(data):
            while byte:
                result.append((i << 3) + (byte & -byte).bit_length() - 1)
                byte &= byte - 1
        return result

    def __str__(self):
        return str(self.tolist())

    def __repr__(self):
        return f"BitSet({self.tolist()})"
