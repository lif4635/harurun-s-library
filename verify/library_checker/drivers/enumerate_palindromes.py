import sys

from library_codex.string.Manacher import enumerate_palindrome_lengths

lengths = enumerate_palindrome_lengths(sys.stdin.buffer.readline().strip())
write = sys.stdout.write
for i in range(0, len(lengths), 16384):
    if i:
        write(" ")
    write(" ".join(map(str, lengths[i:i + 16384])))
write("\n")
