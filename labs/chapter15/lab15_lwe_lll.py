"""Chapter 15 Lab 1: Toy Regev LWE encryption and 2D Gauss/LLL lattice reduction.

Educational implementations using only the Python standard library.
"""

from __future__ import annotations

from typing import List, Tuple


def _dot(a: List[int], b: List[int], q: int) -> int:
    return sum(x * y for x, y in zip(a, b)) % q


def _center(x: int, q: int) -> int:
    x %= q
    return x - q if x > q // 2 else x


def lwe_keygen(
    A: List[List[int]],
    s: List[int],
    e: List[int],
    q: int,
) -> List[int]:
    """Compute public vector b = A*s + e (mod q) for toy Regev LWE."""
    if len(A) != len(e):
        raise ValueError("len(A) must equal len(e)")
    return [(_dot(row, s, q) + err) % q for row, err in zip(A, e)]


def lwe_encrypt_bit(
    bit: int,
    A: List[List[int]],
    b: List[int],
    r_indices: List[int],
    q: int,
) -> Tuple[List[int], int]:
    """Encrypt bit in {0, 1} by summing subset of rows indexed by r_indices.

    Returns ciphertext (u, v) with u = sum A[i], v = sum b[i] + bit*(q//2) mod q.
    """
    if bit not in (0, 1):
        raise ValueError("bit must be 0 or 1")
    n = len(A[0])
    u = [0] * n
    v = 0
    for idx in r_indices:
        for j in range(n):
            u[j] = (u[j] + A[idx][j]) % q
        v = (v + b[idx]) % q
    if bit == 1:
        v = (v + q // 2) % q
    return u, v


def lwe_decrypt_bit(
    u: List[int],
    v: int,
    s: List[int],
    q: int,
) -> Tuple[int, int]:
    """Decrypt (u, v) using secret vector s. Returns (decoded_bit, centered_diff)."""
    diff = _center(v - _dot(u, s, q), q)
    bit = 1 if abs(diff) > q // 4 else 0
    return bit, diff


def vec_norm_sq(v: Tuple[int, int]) -> int:
    return v[0] * v[0] + v[1] * v[1]


def lattice_det_2d(v1: Tuple[int, int], v2: Tuple[int, int]) -> int:
    return abs(v1[0] * v2[1] - v1[1] * v2[0])


def lll_2d(
    b1: Tuple[int, int],
    b2: Tuple[int, int],
) -> Tuple[Tuple[int, int], Tuple[int, int], int]:
    """Gauss-Lagrange / 2D LLL lattice basis reduction.

    Returns (reduced_v1, reduced_v2, num_steps).
    Preserves the lattice determinant exactly.
    """
    v1, v2 = b1, b2
    steps = 0
    while True:
        if vec_norm_sq(v2) < vec_norm_sq(v1):
            v1, v2 = v2, v1
        n1 = vec_norm_sq(v1)
        if n1 == 0:
            break
        dot12 = v1[0] * v2[0] + v1[1] * v2[1]
        mu = round(dot12 / n1)
        if mu == 0:
            break
        v2 = (v2[0] - mu * v1[0], v2[1] - mu * v1[1])
        steps += 1
        if steps > 1000:
            break
    return v1, v2, steps
