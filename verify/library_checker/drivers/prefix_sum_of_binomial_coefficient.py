import sys

from library_codex.combinatorics.BinomialQueries import comb_prefix_sums


def main():
    data = iter(map(int, sys.stdin.buffer.read().split()))
    answers = comb_prefix_sums([(next(data), next(data)) for _ in range(next(data))])
    sys.stdout.write("\n".join(map(str, answers)) + "\n")


if __name__ == "__main__":
    main()
