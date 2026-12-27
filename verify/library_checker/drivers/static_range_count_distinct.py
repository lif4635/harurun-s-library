import sys
from library_codex.range_query.OfflineRangeDistinct import range_distinct

read = sys.stdin.buffer.readline
n, q = map(int, read().split())
values = list(map(int, read().split()))
queries = (map(int, read().split()) for _ in range(q))
sys.stdout.write("\n".join(map(str, range_distinct(values, queries))) + "\n")
