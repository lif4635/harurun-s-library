"""数値を追加・削除しながら、上位または下位k個の和とk番目の値を求める。kは途中で変更できる。"""

from library_codex.sequence_structure.ErasableHeap import ErasableHeap

class TopKSum:
    __slots__ = ("k", "largest", "selected", "rest", "total")

    def __init__(self, k, largest=True):
        if k < 0:
            raise ValueError("k must be nonnegative")
        self.k = k
        self.largest = largest
        self.selected = ErasableHeap(maximize=not largest)
        self.rest = ErasableHeap(maximize=largest)
        self.total = 0

    def add(self, value):
        selected = self.selected
        if len(selected) == self.k:
            if not self.k or not (value > selected.top() if self.largest else value < selected.top()):
                self.rest.push(value)
                return
            worst = selected.pop()
            self.rest.push(worst)
            self.total -= worst
        selected.push(value)
        self.total += value

    def discard(self, value):
        selected = self.selected
        if not self.k or (value < selected.top() if self.largest else value > selected.top()):
            self.rest.erase(value)
            return
        selected.erase(value)
        self.total -= value
        if self.rest:
            best = self.rest.pop()
            selected.push(best)
            self.total += best
        elif not selected:
            self.total = 0

    def set_k(self, k):
        if k < 0:
            raise ValueError("k must be nonnegative")
        self.k = k
        selected = self.selected
        while len(selected) > k:
            value = selected.pop()
            self.rest.push(value)
            self.total -= value
        while len(selected) < k and self.rest:
            value = self.rest.pop()
            selected.push(value)
            self.total += value
        if not k:
            self.total = 0

    def kth(self):
        if self.k and len(self.selected) == self.k:
            return self.selected.top()
        return None

    def sum(self):
        return self.total
