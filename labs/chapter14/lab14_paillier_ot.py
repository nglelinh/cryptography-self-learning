"""Chapter 14 Lab 2: Paillier Additive Homomorphic Encryption and 1-out-of-2 OT.

Educational implementations using only the Python standard library.
"""

from __future__ import annotations

import math
import secrets
from typing import Tuple


def _L(u: int, n: int) -> int:
    return (u - 1) // n


def paillier_keygen(p: int, q: int) -> Tuple[Tuple[int, int], Tuple[int, int]]:
    """Generate Paillier public key (n, g) and private key (lam, mu) from primes p, q.

    Uses standard choice g = n + 1 so lambda = lcm(p-1, q-1) and mu = lambda^{-1} mod n.
    """
    if p == q or p < 3 or q < 3:
        raise ValueError("p and q must be distinct odd primes")
    if math.gcd(p * q, (p - 1) * (q - 1)) != 1:
        raise ValueError("Require gcd(pq, (p-1)(q-1)) = 1")
    n = p * q
    g = n + 1
    lam = math.lcm(p - 1, q - 1)
    n2 = n * n
    mu = pow(_L(pow(g, lam, n2), n), -1, n)
    return (n, g), (lam, mu)


def paillier_encrypt(m: int, pubkey: Tuple[int, int], r: int | None = None) -> int:
    """Encrypt m in [0, n-1] under Paillier public key (n, g)."""
    n, g = pubkey
    if not (0 <= m < n):
        raise ValueError("Plaintext m must lie in [0, n-1]")
    n2 = n * n
    if r is None:
        while True:
            r = secrets.randbelow(n - 1) + 1
            if math.gcd(r, n) == 1:
                break
    elif not (1 <= r < n and math.gcd(r, n) == 1):
        raise ValueError("Randomness r must satisfy 1 <= r < n and gcd(r, n) = 1")
    return (pow(g, m, n2) * pow(r, n, n2)) % n2


def paillier_decrypt(c: int, pubkey: Tuple[int, int], privkey: Tuple[int, int]) -> int:
    """Decrypt Paillier ciphertext c using private key (lam, mu)."""
    n, _ = pubkey
    lam, mu = privkey
    n2 = n * n
    return (_L(pow(c, lam, n2), n) * mu) % n


def paillier_add_ciphertexts(c1: int, c2: int, pubkey: Tuple[int, int]) -> int:
    """Homomorphically add two encrypted plaintexts: Enc(m1 + m2 mod n)."""
    n, _ = pubkey
    return (c1 * c2) % (n * n)


def paillier_mul_plaintext(c: int, k: int, pubkey: Tuple[int, int]) -> int:
    """Homomorphically multiply ciphertext by plaintext scalar k: Enc(k * m mod n)."""
    n, _ = pubkey
    return pow(c, k, n * n)


def simple_dh_ot_demo(
    m0: int,
    m1: int,
    choice_bit: int,
    p: int,
    g: int,
    a: int,
    b: int,
) -> int:
    """Simulate Chou-Orlandi-style 1-out-of-2 Oblivious Transfer in Z/pZ^*.

    Sender holds (m0, m1) with secret a (A = g^a mod p).
    Receiver holds choice_bit in {0, 1} with secret b:
      - if choice_bit == 0: B = g^b mod p
      - if choice_bit == 1: B = A * g^b mod p
    Sender derives keys k0 = B^a mod p and k1 = (B * A^{-1})^a mod p,
    masking m0 with k0 and m1 with k1 (additive mod p for simplicity).
    """
    if choice_bit not in (0, 1):
        raise ValueError("choice_bit must be 0 or 1")
    A = pow(g, a, p)
    B = pow(g, b, p) if choice_bit == 0 else (A * pow(g, b, p)) % p

    k0 = pow(B, a, p)
    k1 = pow((B * pow(A, -1, p)) % p, a, p)
    e0 = (m0 + k0) % p
    e1 = (m1 + k1) % p

    kr = pow(A, b, p)
    return (e0 - kr) % p if choice_bit == 0 else (e1 - kr) % p
