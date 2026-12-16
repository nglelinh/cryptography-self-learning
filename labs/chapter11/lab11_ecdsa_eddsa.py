"""Chapter 11 Lab: ECDSA, PS3 Repeated-Nonce Attack, and Twisted Edwards."""
import hashlib
from typing import Tuple
from lab11_ecc_core import Point, scalar_mult, point_add


def hash_message(msg: bytes, n: int) -> int:
    digest = hashlib.sha256(msg).digest()
    return int.from_bytes(digest, "big") % n


def ecdsa_sign(msg: bytes, d: int, k: int, G: Point, a: int, p: int, n: int) -> Tuple[int, int]:
    R = scalar_mult(k, G, a, p)
    if R is None:
        raise ValueError("Invalid nonce k")
    r = R[0] % n
    if r == 0:
        raise ValueError("r == 0")
    z = hash_message(msg, n)
    s = (pow(k, -1, n) * (z + r * d)) % n
    if s == 0:
        raise ValueError("s == 0")
    return (r, s)


def ecdsa_verify(msg: bytes, sig: Tuple[int, int], Q: Point, G: Point, a: int, p: int, n: int) -> bool:
    r, s = sig
    if not (1 <= r < n and 1 <= s < n):
        return False
    z = hash_message(msg, n)
    w = pow(s, -1, n)
    u1 = (z * w) % n
    u2 = (r * w) % n
    X = point_add(scalar_mult(u1, G, a, p), scalar_mult(u2, Q, a, p), a, p)
    if X is None:
        return False
    return X[0] % n == r


def recover_key_from_reused_nonce(
    msg1: bytes, sig1: Tuple[int, int], msg2: bytes, sig2: Tuple[int, int], n: int
) -> Tuple[int, int]:
    """PS3 ECDSA attack: recover (nonce k, private key d) when r1 == r2."""
    r1, s1 = sig1
    r2, s2 = sig2
    if r1 != r2:
        raise ValueError("Nonces were not reused (r1 != r2)")
    z1 = hash_message(msg1, n)
    z2 = hash_message(msg2, n)
    k = ((z1 - z2) * pow((s1 - s2) % n, -1, n)) % n
    d = ((s1 * k - z1) * pow(r1, -1, n)) % n
    return k, d


def edwards_add(
    P: Tuple[int, int], Q: Tuple[int, int], a: int, d: int, p: int
) -> Tuple[int, int]:
    """Unified addition on twisted Edwards curve ax^2 + y^2 = 1 + dx^2y^2 (mod p)."""
    x1, y1 = P
    x2, y2 = Q
    x1x2 = (x1 * x2) % p
    y1y2 = (y1 * y2) % p
    dxxyy = (d * x1x2 * y1y2) % p
    x3 = ((x1 * y2 + y1 * x2) * pow((1 + dxxyy) % p, -1, p)) % p
    y3 = ((y1y2 - a * x1x2) * pow((1 - dxxyy) % p, -1, p)) % p
    return (x3, y3)


def edwards_scalar_mult(k: int, P: Tuple[int, int], a: int, d: int, p: int) -> Tuple[int, int]:
    res = (0, 1)  # Identity element on twisted Edwards curve
    addend = P
    while k > 0:
        if k & 1:
            res = edwards_add(res, addend, a, d, p)
        addend = edwards_add(addend, addend, a, d, p)
        k >>= 1
    return res
