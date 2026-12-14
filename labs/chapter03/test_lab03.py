import random

from lab03_lcg_predict import LCG, java_ints, java_next_int, java_recover_state, predict, recover_ac, recover_modulus
from lab03_prf import (birthday_bound, d_collision, d_xor, estimate, ggm_prf, random_function, random_permutation,
                       xor_prf)
from lab03_prg_distinguisher import (berlekamp_massey, d_linear_complexity, d_parity, estimate_advantage, g_lfsr,
                                     g_parity, monobit_pvalue, multi_sample_advantage, multi_sample_advantage_exact,
                                     uniform)


def test_parity_prg_broken():
    adv = estimate_advantage(lambda r: g_parity(uniform(16, r)), lambda r: uniform(17, r), d_parity)
    assert abs(adv - 0.5) < 0.05


def test_lfsr_passes_monobit_but_not_berlekamp_massey():
    rng = random.Random(1)
    s = g_lfsr(uniform(16, rng), 1000)
    assert monobit_pvalue(s) > 0.01
    assert berlekamp_massey(s) == 16
    assert 480 < berlekamp_massey(uniform(1000, rng)) < 520
    adv = estimate_advantage(lambda r: g_lfsr(uniform(16, r), 64), lambda r: uniform(64, r), d_linear_complexity,
                             trials=500)
    assert adv > 0.99


def test_hybrid_bound_holds():
    eps = 0.05
    for q in (1, 4, 16, 64):
        exact = multi_sample_advantage_exact(q, eps)
        assert exact <= q * eps + 1e-12
    assert abs(multi_sample_advantage_exact(1, eps) - eps) < 1e-12
    assert abs(multi_sample_advantage(16, eps, trials=6000) - multi_sample_advantage_exact(16, eps)) < 0.04


def test_lcg_recovery():
    g = LCG(m=2 ** 31, a=1_103_515_245, c=12_345, seed=7)
    xs = [g.next() for _ in range(8)]
    assert recover_ac(xs[0], xs[1], xs[2], 2 ** 31) == (1_103_515_245, 12_345)
    assert predict(xs, 3, m=2 ** 31) == [g.next() for _ in range(3)]
    h = LCG(m=2_147_483_647, a=48_271, c=0, seed=2026)
    assert recover_modulus([h.next() for _ in range(10)]) == 2_147_483_647


def test_java_random():
    v = java_ints(42, 4)
    assert v[0] == -1170105035          # new java.util.Random(42).nextInt()
    states = java_recover_state(v[0], v[1])
    assert len(states) >= 1
    st, _ = java_next_int(states[0])
    st, a = java_next_int(st)
    _, b = java_next_int(st)
    assert [a, b] == v[2:]


def test_prf_distinguishers():
    assert estimate(d_xor, lambda r: xor_prf(r.getrandbits(16)), lambda r: random_function(16, r), trials=500) > 0.99
    adv = estimate(lambda o: d_collision(o, 64), lambda r: random_function(16, r), lambda r: random_permutation(16, r),
                   trials=3000)
    assert adv < birthday_bound(64, 16) + 0.02


def test_ggm_deterministic_and_key_dependent():
    k1, k2 = bytes(16), bytes([1]) + bytes(15)
    assert ggm_prf(k1, "0101") == ggm_prf(k1, "0101")
    assert ggm_prf(k1, "0101") != ggm_prf(k1, "0100")
    assert ggm_prf(k1, "0101") != ggm_prf(k2, "0101")
