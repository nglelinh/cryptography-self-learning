import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from lab09_dh_elgamal import dh_keypair, dh_shared_secret, elgamal_encrypt, elgamal_decrypt
from lab09_dlp_attacks import baby_step_giant_step, pollard_rho_dlog, pohlig_hellman_prime_powers


def test_dh_and_elgamal():
    p = 2000000011  # prime, p-1 = 2 * 1000000005
    g = 2
    a_sk, a_pk = dh_keypair(p, g, seed=1)
    b_sk, b_pk = dh_keypair(p, g, seed=2)
    assert dh_shared_secret(b_pk, a_sk, p) == dh_shared_secret(a_pk, b_sk, p)

    msg = 123456789
    ct = elgamal_encrypt(p, g, a_pk, msg, r=987654321)
    assert elgamal_decrypt(p, a_sk, ct) == msg


def test_bsgs_and_pollard_rho():
    # Safe prime p = 2*q + 1 where q = 1000003 is prime, p = 2000007? Wait: 2*1000003+1 = 2000007 (div by 3).
    # Let's use q = 10000019? 2*10000019+1 = 20000039 (let's check small safe prime p = 2039, q = 1019)
    p = 2039
    q = 1019
    g = 4  # 2^2 mod 2039 has order 1019
    assert pow(g, q, p) == 1
    secret = 731
    h = pow(g, secret, p)

    assert baby_step_giant_step(g, h, p, order=q) == secret
    assert pollard_rho_dlog(g, h, p, q) == secret


def test_pohlig_hellman():
    # Smooth p - 1: p = 2593, p - 1 = 2592 = 2^5 * 3^4
    p = 2593
    g = 7  # primitive root mod 2593
    secret = 1987
    h = pow(g, secret, p)
    factors = [(2, 5), (3, 4)]
    assert pohlig_hellman_prime_powers(g, h, p, factors) == secret


if __name__ == "__main__":
    test_dh_and_elgamal()
    test_bsgs_and_pollard_rho()
    test_pohlig_hellman()
    print("All Chapter 09 lab tests passed!")
