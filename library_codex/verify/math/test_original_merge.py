import random
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT.parent))

from library_codex.combinatorics.GrayCode import gray_code_path  # noqa: E402


def test_gray_code_hamilton_paths():
    for bit_count in range(1, 8):
        limit = 1 << bit_count
        rng = random.Random(bit_count)
        for _ in range(100):
            start = rng.randrange(limit)
            goal = rng.randrange(limit)
            if (start ^ goal).bit_count() & 1 == 0:
                goal ^= 1
            path = list(gray_code_path(bit_count, start, goal))
            assert path[0] == start and path[-1] == goal
            assert len(path) == limit and len(set(path)) == limit
            assert all((first ^ second).bit_count() == 1
                       for first, second in zip(path, path[1:]))
