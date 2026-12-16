import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from lab08_euclid_crt import egcd, modinv, modexp, crt
from lab08_primality_qr import is_probable_prime, legendre_symbol, jacobi_symbol, tonelli_shanks


def test_euclid_and_modexp():
    g, x, y = egcd(240, 46)
    assert g == 2 and 240 * x + 46 * y == 2
    assert modinv(17, 3120) == 2753  # Classic RSA example: e=17, phi=3120 => d=2753
    assert modexp(4, 13, 497) == 445  # Applied Cryptography textbook example
    assert modexp(7, 256, 13) == pow(7, 256, 13)


def test_crt():
    x, M = crt([2, 3, 2], [3, 5, 7])
    assert M == 105 and x == 23
    # RSA-CRT test: p=61, q=53, n=3233, e=17, d=2753
    p, q, d = 61, 53, 2753
    m = 65
    c = modexp(m, 17, p * q)
    dp, dq = d % (p - 1), d % (q - 1)
    mp = modexp(c, dp, p)
    mq = modexp(c, dq, q)
    recovered, n = crt([mp, mq], [p, q])
    assert n == 3233 and recovered == m


def test_miller_rabin_and_carmichael():
    # Carmichael numbers must be caught as composite
    for carmichael in [561, 1105, 1729, 2465, 2821, 6601, 8911]:
        assert not is_probable_prime(carmichael, rounds=20, seed=42)
    # Mersenne primes M61 and M89
    assert is_probable_prime((1 << 61) - 1, rounds=20, seed=42)
    assert is_probable_prime((1 << 89) - 1, rounds=20, seed=42)
    assert not is_probable_prime(((1 << 61) - 1) * 3, rounds=20, seed=42)


def test_qr_and_tonelli_shanks():
    p = 1000000007  # p = 3 mod 4
    assert legendre_symbol(2, 7) == 1
    assert legendre_symbol(3, 7) == -1
    assert jacobi_symbol(1001, 9907) == -1
    for p_test in [17, 41, 97, p]:
        for a in [2, 3, 5, 10, 123]:
            if legendre_symbol(a, p_test) == 1:
                r = tonelli_shanks(a, p_test)
                assert (r * r) % p_test == a % p_test


if __name__ == "__main__":
    test_euclid_and_modexp()
    test_crt()
    test_miller_rabin_and_carmichael()
    test_qr_and_tonelli_shanks()
    print("All Chapter 08 lab tests passed!")
