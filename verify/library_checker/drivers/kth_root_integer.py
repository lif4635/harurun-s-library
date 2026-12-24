import sys
from library_codex.algorithm.IntegerUtilities import integer_nth_root


def solve():
    read = sys.stdin.buffer.readline
    answers = bytearray()
    for _ in range(int(read())):
        number, degree = read().split()
        root = integer_nth_root(int(number), int(degree))
        if root < 10:
            answers.append(48 + root)
        else:
            answers.extend(str(root).encode())
        answers.append(10)
    sys.stdout.buffer.write(answers)


solve()
