"""空白区切りの符号付き整数を、入力全体を保持せずlistまたは整数arrayへ読む。"""

from array import array


def read_ints(stream, count=None, *, typecode=None, chunk_size=65536):
    """binary streamの現在位置からEOFまで読み、入力順の整数列を返す。"""
    if count is not None and count < 0:
        raise ValueError("count must be nonnegative")
    if chunk_size <= 0:
        raise ValueError("chunk_size must be positive")
    if typecode is not None and typecode not in ("b", "B", "h", "H", "i", "I", "l", "L", "q", "Q"):
        raise ValueError("typecode must describe an integer array")
    size = 0 if count is None else count
    result = [0] * size if typecode is None else array(typecode, [0]) * size
    used = 0
    value = 0
    sign = 1
    state = 0
    while True:
        chunk = stream.read(chunk_size)
        if not chunk:
            if state == 1:
                raise ValueError("sign without digits")
            if state == 2:
                if count is None:
                    result.append(value * sign)
                else:
                    if used >= count:
                        raise ValueError("unexpected number of integers")
                    result[used] = value * sign
                used += 1
            if count is not None and used != count:
                raise ValueError("unexpected number of integers")
            return result
        for digit in chunk:
            if 48 <= digit <= 57:
                value = value * 10 + digit - 48
                state = 2
            elif digit == 32 or 9 <= digit <= 13:
                if state == 1:
                    raise ValueError("sign without digits")
                if state == 2:
                    if count is None:
                        result.append(value * sign)
                    else:
                        if used >= count:
                            raise ValueError("unexpected number of integers")
                        result[used] = value * sign
                    used += 1
                    value = 0
                    sign = 1
                    state = 0
            elif (digit == 43 or digit == 45) and state == 0:
                sign = -1 if digit == 45 else 1
                state = 1
            else:
                raise ValueError("invalid integer token")
