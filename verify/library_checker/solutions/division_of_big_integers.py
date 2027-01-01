"""10進・16進の整数を文字列で割り、切り下げまたは0方向に丸めた商と余りを返す。"""

def _number_theory_big_integer_division_parts(value, radix):
    negative = value.startswith('-')
    if value[:1] in ('+', '-'):
        value = value[1:]
    if not value or not value.isascii():
        raise ValueError('expected a signed integer string')
    if radix == 16:
        if value.strip('0123456789abcdefABCDEF'):
            raise ValueError('invalid hexadecimal digit')
    elif not value.isdecimal():
        raise ValueError('invalid decimal digit')
    return (negative, value.lstrip('0') or '0')

def _number_theory_big_integer_division_parse(value, powers):
    if len(value) <= 512:
        return int(value)
    chunks = [int(value[max(0, i - 512):i]) for i in range(len(value), 0, -512)]
    level = 0
    while len(chunks) > 1:
        if level == len(powers):
            powers.append(powers[-1] * powers[-1])
        base = powers[level]
        count = len(chunks)
        chunks = [chunks[i] + chunks[i + 1] * base for i in range(0, count - 1, 2)] + ([chunks[-1]] if count & 1 else [])
        level += 1
    return chunks[0]

def _number_theory_big_integer_division_decimal(value, powers):
    if value < powers[0]:
        return str(value)
    while powers[-1] <= value:
        powers.append(powers[-1] * powers[-1])
    level = len(powers) - 2
    while level >= 0 and powers[level] > value:
        level -= 1
    stack = [(value, level)]
    output = []
    while stack:
        (current, level) = stack.pop()
        if not current and (not output):
            continue
        if level < 0:
            output.append(str(current).zfill(512) if output else str(current))
        else:
            shift = 512 << level
            reduced = current >> shift
            (high, low) = divmod(reduced, powers[level] >> shift)
            low = (low << shift) + current - (reduced << shift)
            stack.append((low, level - 1))
            stack.append((high, level - 1))
    return ''.join(output)

def _number_theory_big_integer_division_divide_digits(first, second, round_up):
    if second == '0':
        raise ZeroDivisionError('integer division by zero')
    if first == second:
        return ('1', '0')
    if not round_up:
        if (len(first), first) < (len(second), second):
            return ('0', first)
        if second[0] == '1' and second.rstrip('0') == '1':
            split = len(first) - len(second) + 1
            return (first[:split], first[split:].lstrip('0') or '0')
    powers = [10 ** 512]
    divisor = _number_theory_big_integer_division_parse(second, powers)
    width = max(512, 1 << (len(second) - 1).bit_length())
    if len(first) <= width * 2:
        (q, r) = divmod(_number_theory_big_integer_division_parse(first, powers), divisor)
        if round_up and r:
            q += 1
            r = divisor - r
        return (_number_theory_big_integer_division_decimal(q, powers), _number_theory_big_integer_division_decimal(r, powers))
    if len(second) > 512:
        powers.append(powers[-1] * powers[-1])
    base = powers[-1]
    i = len(first) % width or width
    (q, r) = divmod(_number_theory_big_integer_division_parse(first[:i], powers), divisor)
    parts = [_number_theory_big_integer_division_decimal(q, powers)]
    for pos in range(i, len(first), width):
        block = _number_theory_big_integer_division_parse(first[pos:pos + width], powers)
        (q, r) = divmod(r * base + block, divisor)
        parts.append(_number_theory_big_integer_division_decimal(q, powers).zfill(width))
    result = ''.join(parts).lstrip('0') or '0'
    if round_up and r:
        prefix = result.rstrip('9')
        head = prefix[:-1] + str(int(prefix[-1]) + 1) if prefix else '1'
        result = head + '0' * (len(result) - len(prefix))
        r = divisor - r
    return (result, _number_theory_big_integer_division_decimal(r, powers))

def divide_decimal(first, second, *, trunc=False):
    """10進の商と余りを返す。trunc=True のときは商を0方向に丸める。"""
    (a, first) = _number_theory_big_integer_division_parts(first, 10)
    (b, second) = _number_theory_big_integer_division_parts(second, 10)
    (q, r) = _number_theory_big_integer_division_divide_digits(first, second, a != b and (not trunc))
    if a != b and q != '0':
        q = '-' + q
    if (a if trunc else b) and r != '0':
        r = '-' + r
    return (q, r)

def divide_hex(first, second, *, trunc=False):
    """大文字の16進で商と余りを返す。trunc=True のときは商を0方向に丸める。"""
    (a, first) = _number_theory_big_integer_division_parts(first, 16)
    (b, second) = _number_theory_big_integer_division_parts(second, 16)
    divisor = int(second, 16)
    (q, r) = divmod(int(first, 16), divisor)
    if a != b:
        if not trunc and r:
            q += 1
            r = divisor - r
        q = -q
    negative_remainder = a if trunc else b
    if negative_remainder:
        r = -r
    return (format(q, 'X'), format(r, 'X'))
import sys

def main():
    read = sys.stdin.readline
    answers = []
    for _ in range(int(read())):
        (first, second) = read().split()
        answers.append(' '.join(divide_decimal(first, second)))
    sys.stdout.write('\n'.join(answers) + '\n')
if __name__ == '__main__':
    main()
