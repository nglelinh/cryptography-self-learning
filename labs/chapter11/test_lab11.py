"""Automated tests for Chapter 11 ECC labs."""
import sys
import os

sys.path.insert(0, os.path.dirname(__file__))

from lab11_ecc_core import is_on_curve, point_add, scalar_mult, montgomery_ladder_x
from lab11_ecdsa_eddsa import (
    ecdsa_sign,
    ecdsa_verify,
    recover_key_from_reused_nonce,
    edwards_add,
    edwards_scalar_mult,
)


def test_weierstrass_and_ecdh():
    # Curve y^2 = x^3 + 2x + 2 (mod 17), order n = 19, generator G = (5, 1)
    p, a, b, n = 17, 2, 2, 19
    G = (5, 1)
    assert is_on_curve(G, a, b, p)
    assert scalar_mult(n, G, a, p) is None
    # ECDH
    dA, dB = 7, 11
    QA = scalar_mult(dA, G, a, p)
    QB = scalar_mult(dB, G, a, p)
    assert scalar_mult(dA, QB, a, p) == scalar_mult(dB, QA, a, p)
    assert point_add(G, (5, 16), a, p) is None


def test_montgomery_ladder():
    # Toy Montgomery curve: y^2 = x^3 + 6x^2 + x (mod 101)
    # Check point P = (2, 20): 20^2 = 400 = 97 mod 101; 8 + 24 + 2 = 34 (wait let's use valid point)
    # p = 101, A = 6: x = 3 -> 27 + 54 + 3 = 84; check quadratic residue or use A=486662 over F_p
    # Over p = 1009, A = 6: x = 2 -> 8 + 24 + 2 = 34; let's pick u=4: 64+96+4 = 164.
    # Actually let's verify consistency: [2]([3]P) == [6]P on ladder!
    p, A = 1009, 6
    u = 5
    u3 = montgomery_ladder_x(u, 3, A, p)
    u6_via_2_3 = montgomery_ladder_x(u3, 2, A, p)
    u6_direct = montgomery_ladder_x(u, 6, A, p)
    assert u6_via_2_3 == u6_direct


def test_ecdsa_and_ps3_attack():
    p, a, b, n = 17, 2, 2, 19
    G = (5, 1)
    d = 13
    Q = scalar_mult(d, G, a, p)
    k = 5
    m1 = b"transfer 100"
    m2 = b"transfer 999"
    sig1 = ecdsa_sign(m1, d, k, G, a, p, n)
    sig2 = ecdsa_sign(m2, d, k, G, a, p, n)
    assert ecdsa_verify(m1, sig1, Q, G, a, p, n)
    assert ecdsa_verify(m2, sig2, Q, G, a, p, n)
    assert not ecdsa_verify(b"tampered", sig1, Q, G, a, p, n)

    k_rec, d_rec = recover_key_from_reused_nonce(m1, sig1, m2, sig2, n)
    assert k_rec == k
    assert d_rec == d


def test_twisted_edwards():
    # Toy twisted Edwards curve: -x^2 + y^2 = 1 + 5 x^2 y^2 (mod 101), a = -1 mod 101 = 100, d = 5
    p, a, d = 101, 100, 5
    # Find a point on curve: x=0, y=1 is identity; check if P exists
    P = None
    for x in range(1, p):
        rhs = (1 + a * x * x) % p
        denom = (1 - d * x * x) % p
        if denom == 0:
            continue
        y2 = (rhs * pow(denom, -1, p)) % p
        for y in range(p):
            if (y * y) % p == y2:
                P = (x, y)
                break
        if P is not None:
            break
    assert P is not None
    P2 = edwards_add(P, P, a, d, p)
    assert P2 == edwards_scalar_mult(2, P, a, d, p)
    assert edwards_scalar_mult(0, P, a, d, p) == (0, 1)


if __name__ == "__main__":
    test_weierstrass_and_ecdh()
    test_montgomery_ladder()
    test_ecdsa_and_ps3_attack()
    test_twisted_edwards()
    print("All Chapter 11 lab tests passed!")
