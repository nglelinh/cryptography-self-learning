"""Chapter 12 Lab: Schnorr Signatures via Fiat-Shamir Transform."""
import hashlib
import secrets
from typing import List, Tuple


def _h_int(data: bytes, q: int) -> int:
    return int.from_bytes(hashlib.sha256(data).digest(), "big") % q


def schnorr_keygen(p: int, q: int, g: int) -> Tuple[int, int]:
    x = secrets.randbelow(q - 1) + 1
    y = pow(g, x, p)
    return x, y


def schnorr_sign(msg: bytes, x: int, y: int, p: int, q: int, g: int, k: int = None) -> Tuple[int, int]:
    if k is None:
        k = secrets.randbelow(q - 1) + 1
    r = pow(g, k, p)
    e = _h_int(r.to_bytes((p.bit_length() + 7) // 8, "big") + y.to_bytes((p.bit_length() + 7) // 8, "big") + msg, q)
    s = (k + e * x) % q
    return r, s


def schnorr_verify(msg: bytes, sig: Tuple[int, int], y: int, p: int, q: int, g: int) -> bool:
    r, s = sig
    if not (1 <= r < p and 0 <= s < q):
        return False
    e = _h_int(r.to_bytes((p.bit_length() + 7) // 8, "big") + y.to_bytes((p.bit_length() + 7) // 8, "big") + msg, q)
    lhs = pow(g, s, p)
    rhs = (r * pow(y, e, p)) % p
    return lhs == rhs


def schnorr_batch_verify(
    items: List[Tuple[bytes, Tuple[int, int], int]], p: int, q: int, g: int
) -> bool:
    """Randomized batch verification of multiple Schnorr signatures."""
    lhs_sum = 0
    rhs_prod = 1
    nbytes = (p.bit_length() + 7) // 8
    for msg, (r, s), y in items:
        if not (1 <= r < p and 0 <= s < q):
            return False
        a = secrets.randbelow(q - 1) + 1
        e = _h_int(r.to_bytes(nbytes, "big") + y.to_bytes(nbytes, "big") + msg, q)
        lhs_sum = (lhs_sum + a * s) % q
        rhs_prod = (rhs_prod * pow(r, a, p) * pow(y, (a * e) % q, p)) % p
    return pow(g, lhs_sum, p) == rhs_prod


def extract_key_from_reused_k(
    msg1: bytes, sig1: Tuple[int, int], msg2: bytes, sig2: Tuple[int, int], y: int, p: int, q: int
) -> int:
    """Special soundness extractor: recover secret x from two signatures with identical r."""
    r1, s1 = sig1
    r2, s2 = sig2
    if r1 != r2:
        raise ValueError("Commitments r1 and r2 differ")
    nbytes = (p.bit_length() + 7) // 8
    e1 = _h_int(r1.to_bytes(nbytes, "big") + y.to_bytes(nbytes, "big") + msg1, q)
    e2 = _h_int(r2.to_bytes(nbytes, "big") + y.to_bytes(nbytes, "big") + msg2, q)
    return ((s1 - s2) * pow((e1 - e2) % q, -1, q)) % q
