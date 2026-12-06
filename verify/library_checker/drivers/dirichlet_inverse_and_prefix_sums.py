import sys
from io import BytesIO

from library_codex.algorithm.IntegerInput import read_ints
from library_codex.number_theory.MultiplicativeFunctions import DirichletQuotientSeries, dirichlet_divide


def main():
    read = sys.stdin.buffer.readline
    write = sys.stdout.write
    for _ in range(int(read())):
        n = int(read())
        a = DirichletQuotientSeries(n, mod=998244353)
        a.data[1:] = read_ints(BytesIO(read()), a.size - 1) if a.size >= 8192 else map(int, read().split())
        unit = DirichletQuotientSeries(n, [0] + [1] * (a.size - 1), 998244353)
        values = dirichlet_divide(unit, a).data
        for start in range(1, len(values), 8192):
            write((" " if start > 1 else "") + " ".join(map(str, values[start:start + 8192])))
        write("\n")


if __name__ == "__main__":
    main()
