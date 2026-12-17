"""Automated tests for Chapter 12 Digital Signatures labs."""
import sys
import os

sys.path.insert(0, os.path.dirname(__file__))

from lab12_schnorr import (
    schnorr_keygen,
    schnorr_sign,
    schnorr_verify,
    schnorr_batch_verify,
    extract_key_from_reused_k,
)
from lab12_hash_sigs import (
    lamport_keygen,
    lamport_sign,
    lamport_verify,
    wots_keygen,
    wots_sign,
    wots_verify,
)


def test_schnorr():
    # Safe prime p = 2*q + 1: q = 1000000007? Let's check q = 1019, p = 2039 (both prime)
    q = 1019
    p = 2039
    g = pow(2, 2, p)  # order q = 1019 since 2 is primitive root or subgroup generator != 1
    assert pow(g, q, p) == 1 and g != 1
    x, y = schnorr_keygen(p, q, g)
    m1 = b"approve transfer 100"
    m2 = b"approve transfer 200"
    sig1 = schnorr_sign(m1, x, y, p, q, g, k=123)
    sig2 = schnorr_sign(m2, x, y, p, q, g, k=123)
    assert schnorr_verify(m1, sig1, y, p, q, g)
    assert schnorr_verify(m2, sig2, y, p, q, g)
    assert not schnorr_verify(b"tampered", sig1, y, p, q, g)
    assert schnorr_batch_verify([(m1, sig1, y), (m2, sig2, y)], p, q, g)

    x_rec = extract_key_from_reused_k(m1, sig1, m2, sig2, y, p, q)
    assert x_rec == x


def test_hash_based_signatures():
    sk_l, pk_l = lamport_keygen()
    msg = b"Post-quantum Lamport OTS test"
    sig_l = lamport_sign(msg, sk_l)
    assert lamport_verify(msg, sig_l, pk_l)
    assert not lamport_verify(b"tampered", sig_l, pk_l)

    sk_w, pk_w = wots_keygen()
    sig_w = wots_sign(msg, sk_w)
    assert wots_verify(msg, sig_w, pk_w)
    assert not wots_verify(b"tampered", sig_w, pk_w)


if __name__ == "__main__":
    test_schnorr()
    test_hash_based_signatures()
    print("All Chapter 12 lab tests passed!")
