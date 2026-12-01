"""末尾への追加に対応し、最小個数の回文への分割とその区間を求める。"""


class PalindromePartition:
    """各prefixの最小回文分割数をseries link付き回文木で保持する。"""

    __slots__ = ("_text", "_length", "_link", "_diff", "_series", "_edges", "_last", "_best", "_cut", "_dp", "_prev")

    def __init__(self, sequence=()):
        self._text = []
        self._length = [-1, 0]
        self._link = [0, 0]
        self._diff = [0, 0]
        self._series = [0, 0]
        self._edges = {}
        self._last = 1
        self._best = [0, 0]
        self._cut = [0, 0]
        self._dp = [0]
        self._prev = [0]
        for symbol in sequence:
            self.add(symbol)

    def add(self, symbol):
        """末尾へ1要素を追加し、追加後の全体を分割する最小個数を返す。"""
        hash(symbol)
        text = self._text
        length, link = self._length, self._link
        diff, series, edges = self._diff, self._series, self._edges
        pos = len(text)
        text.append(symbol)
        parent = self._last
        while pos - length[parent] - 1 < 0 or text[pos - length[parent] - 1] != symbol:
            parent = link[parent]
        key = (parent, symbol)
        node = edges.get(key, -1)
        if node < 0:
            node = len(length)
            size = length[parent] + 2
            length.append(size)
            edges[key] = node
            suffix = 1
            if size > 1:
                p = link[parent]
                while pos - length[p] - 1 < 0 or text[pos - length[p] - 1] != symbol:
                    p = link[p]
                suffix = edges[p, symbol]
            link.append(suffix)
            delta = size - length[suffix]
            diff.append(delta)
            series.append(series[suffix] if delta == diff[suffix] else suffix)
            self._best.append(0)
            self._cut.append(0)
        self._last = node
        end = pos + 1
        dp, best, cut = self._dp, self._best, self._cut
        answer = end
        previous = pos
        while length[node] > 0:
            start = end - length[series[node]] - diff[node]
            value = dp[start]
            suffix = link[node]
            if diff[node] == diff[suffix] and best[suffix] < value:
                value = best[suffix]
                start = cut[suffix]
            best[node] = value
            cut[node] = start
            if value + 1 < answer:
                answer = value + 1
                previous = start
            node = series[node]
        dp.append(answer)
        self._prev.append(previous)
        return answer

    def count(self, end=None):
        """先頭end要素を回文に分ける最小個数を返す。"""
        if end is None:
            end = len(self._text)
        if not 0 <= end <= len(self._text):
            raise IndexError("prefix end out of range")
        return self._dp[end]

    def ranges(self, end=None):
        """先頭end要素の最小回文分割を、左からの半開区間のlistで返す。"""
        if end is None:
            end = len(self._text)
        if not 0 <= end <= len(self._text):
            raise IndexError("prefix end out of range")
        result = []
        previous = self._prev
        while end:
            start = previous[end]
            result.append((start, end))
            end = start
        result.reverse()
        return result

    def tolist(self):
        """空prefixから全体までの最小分割数を新しいlistで返す。"""
        return self._dp.copy()

    def __len__(self):
        return len(self._text)

    def __str__(self):
        return str(self._dp)

    def __repr__(self):
        return "PalindromePartition(" + str(self._dp) + ")"
