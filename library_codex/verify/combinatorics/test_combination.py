import inspect
import math
import random
import runpy
from pathlib import Path

from library_codex.combinatorics.Combination import Comb


ROOT = Path(__file__).resolve().parents[3]
MOD = 998244353
Original = runpy.run_path(str(ROOT / "library/number_theory/comb.py"), init_globals={"mod": MOD})["Comb"]


def test_existing_call_signatures_and_fields():
    for name in ("__init__", "C", "__call__", "P", "M", "H", "F", "Fi"):
        assert list(inspect.signature(getattr(Comb, name)).parameters) == list(
            inspect.signature(getattr(Original, name)).parameters
        )
    c = Comb(lim=30, mod=MOD)
    old = Original(lim=30, mod=MOD)
    assert c.fac == old.fac
    assert c.finv == old.finv
    assert c(a=5, b=2) == c.C(a=5, b=2) == 10
    assert c.P(a=5, b=2) == 20
    assert c.F(a=5) == 120
    assert c.Fi(a=5) == pow(120, -1, MOD)
    assert c.H(a=3, b=2) == 6
    assert not hasattr(c, "factorial")


def test_multinomial_random_and_extension():
    rng = random.Random(412)
    c = Comb()
    old = Original(300)
    for _ in range(1000):
        k = [rng.randrange(15) for _ in range(rng.randrange(9))]
        expected = math.factorial(sum(k))
        for ki in k:
            expected //= math.factorial(ki)
        assert c.M(*k) == old.M(*k) == expected % MOD
    assert c.M(-1, 5) == c.M(-5) == 0
    assert c.M() == c.M(0, 0) == 1
    assert c.H(0, 0) == 1
    assert c.inv(5) * 5 % MOD == 1
    assert c.catalan(3, 3) == 5


def test_basic_operations_against_original():
    for mod in (17, 101, MOD):
        old, new = Original(16, mod), Comb(16, mod)
        for a in range(-1, 17):
            for b in range(-1, 18):
                assert new.C(a, b) == old.C(a, b)
                assert new.P(a, b) == old.P(a, b)
        for a in range(1, 9):
            for b in range(8):
                assert new.H(a, b) == old.H(a, b)
