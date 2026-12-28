import sys
from library_codex.string.AhoCorasickLinks import aho_links


def main():
    data = sys.stdin.buffer
    data.readline()
    parent, failure, terminal = aho_links(data.read().split())
    write = sys.stdout.write
    write(str(len(parent)) + "\n")
    for start in range(1, len(parent), 16384):
        end = min(start + 16384, len(parent))
        write("".join(f"{parent[v]} {failure[v]}\n" for v in range(start, end)))
    for start in range(0, len(terminal), 16384):
        if start:
            write(" ")
        write(" ".join(map(str, terminal[start:start + 16384])))
    write("\n")


if __name__ == "__main__":
    main()
