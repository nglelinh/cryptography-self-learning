"""Chapter 14 Lab 1: Shamir Secret Sharing, Pedersen Commitments, and Sigma Protocol.

Educational implementations over prime fields Z/pZ using only the Python standard library.
"""

from __future__ import annotations

import hashlib
import secrets
from typing import List, Tuple


def _eval_poly(coeffs: List[int], x: int, p: int) -> int:
    """Evaluate polynomial sum(coeffs[i] * x^i) mod p using Horner's rule."""
    acc = 0
    for c in reversed(coeffs):
        acc = (acc * x + c) % p
    return acc


def split_secret(
    secret: int,
    t: int,
    n: int,
    p: int,
    coeffs_tail: List[int] | None = None,
) -> List[Tuple[int, int]]:
    """Split secret into n shares with reconstruction threshold t over GF(p).

    If coeffs_tail is provided (length t-1), it is used for deterministic testing;
    otherwise random coefficients in [0, p-1] are sampled.
    """
    if not (1 <= t <= n < p):
        raise ValueError("Require 1 <= t <= n < p")
    if not (0 <= secret < p):
        raise ValueError("Secret must lie in [0, p-1]")
    if coeffs_tail is None:
        coeffs_tail = [secrets.randbelow(p) for _ in range(t - 1)]
    elif len(coeffs_tail) != t - 1:
        raise ValueError("coeffs_tail must have length t - 1")
    coeffs = [secret % p] + [c % p for c in coeffs_tail]
    return [(i, _eval_poly(coeffs, i, p)) for i in range(1, n + 1)]


def lagrange_coeff(x_i: int, xs: List[int], p: int, target_x: int = 0) -> int:
    """Compute Lagrange basis weight L_i(target_x) mod p."""
    num = 1
    den = 1
    for x_j in xs:
        if x_j == x_i:
            continue
        num = (num * (target_x - x_j)) % p
        den = (den * (x_i - x_j)) % p
    return (num * pow(den, -1, p)) % p


def reconstruct_secret(shares: List[Tuple[int, int]], p: int, target_x: int = 0) -> int:
    """Reconstruct f(target_x) mod p from shares via Lagrange interpolation."""
    if not shares:
        raise ValueError("At least one share is required")
    xs = [x for x, _ in shares]
    if len(set(xs)) != len(xs):
        raise ValueError("Share x-coordinates must be distinct")
    acc = 0
    for x_i, y_i in shares:
        w = lagrange_coeff(x_i, xs, p, target_x)
        acc = (acc + y_i * w) % p
    return acc


def pedersen_commit(m: int, r: int, g: int, h: int, p: int) -> int:
    """Compute Pedersen commitment C = g^m * h^r mod p."""
    return (pow(g, m, p) * pow(h, r, p)) % p


def pedersen_verify(c: int, m: int, r: int, g: int, h: int, p: int) -> bool:
    """Verify opening (m, r) against Pedersen commitment c."""
    return c % p == pedersen_commit(m, r, g, h, p)


def sigma_prove_dlog(
    x: int,
    g: int,
    p: int,
    q: int,
    k: int | None = None,
    challenge: int | None = None,
) -> Tuple[int, int, int]:
    """Run a Schnorr Sigma protocol proof of knowledge of x with y = g^x mod p.

    Returns (commitment a, challenge e, response z).
    """
    if k is None:
        k = secrets.randbelow(q - 1) + 1
    a = pow(g, k, p)
    y = pow(g, x, p)
    if challenge is None:
        digest = hashlib.sha256(f"{p}|{q}|{g}|{y}|{a}".encode()).digest()
        challenge = int.from_bytes(digest, "big") % q
    z = (k + challenge * x) % q
    return a, challenge, z


def sigma_verify_dlog(
    y: int,
    a: int,
    e: int,
    z: int,
    g: int,
    p: int,
    q: int,
) -> bool:
    """Verify Schnorr Sigma transcript (a, e, z): g^z == a * y^e mod p."""
    if not (0 <= e < q and 0 <= z < q):
        return False
    lhs = pow(g, z, p)
    rhs = (a * pow(y, e, p)) % p
    return lhs == rhs


def sigma_extract_witness(e1: int, z1: int, e2: int, z2: int, q: int) -> int:
    """Extract secret witness x from two accepting transcripts sharing commitment a."""
    diff_e = (e1 - e2) % q
    if diff_e == 0:
        raise ValueError("Challenges must be distinct modulo q")
    return ((z1 - z2) * pow(diff_e, -1, q)) % q
