"""正整数の和への分け方を、項数を指定して、または全通り列挙する。"""


def iter_partitions(number, parts=None):
    """和が number になる広義単調減少なタプルを辞書順の大きい方から一つずつ返す。"""
    if number < 0:
        raise ValueError("number must be nonnegative")
    if number == 0:
        if parts is None or parts == 0:
            yield ()
        return
    if parts is not None:
        if not 1 <= parts <= number:
            return
        a = [1] * parts
        a[0] += number - parts
        while True:
            yield tuple(a)
            i = parts - 2
            extra = a[-1]
            while i >= 0 and a[i] < a[-1] + 2:
                extra += a[i] - 1
                i -= 1
            if i < 0:
                return
            a[i] -= 1
            cap = a[i] - 1
            for j in range(i + 1, parts):
                take = min(extra, cap)
                a[j] = take + 1
                extra -= take
    a = [number]
    i = 0 if number > 1 else -1
    while True:
        yield tuple(a)
        if i < 0:
            return
        if a[i] == 2:
            a[i] = 1
            a.append(1)
            i -= 1
            continue
        remainder = len(a) - i
        a[i] -= 1
        cap = a[i]
        del a[i + 1:]
        while remainder > cap:
            a.append(cap)
            remainder -= cap
        a.append(remainder)
        i = len(a) - 1 - (remainder == 1)


def integer_partitions(number, parts=None):
    """整数分割を辞書順の大きい方から並べたリストを返す。"""
    if parts is not None:
        return list(iter_partitions(number, parts))
    if number < 0:
        raise ValueError("number must be nonnegative")
    if number == 0:
        return [()]
    result = []
    partition = [number]
    while True:
        result.append(tuple(partition))
        remainder = 0
        while partition and partition[-1] == 1:
            remainder += partition.pop()
        if not partition:
            break
        partition[-1] -= 1
        remainder += 1
        while remainder > partition[-1]:
            remainder -= partition[-1]
            partition.append(partition[-1])
        partition.append(remainder)
    return result


def integer_partitions_up_to(limit):
    """0 から limit までの各整数について、分割のリストを返す。"""
    if limit < 0:
        raise ValueError("limit must be nonnegative")
    return [integer_partitions(number) for number in range(limit + 1)]
