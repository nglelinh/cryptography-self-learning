"""Chapter 15 Lab 2: Negacyclic polynomial ring (ML-KEM style) and BB84 QKD simulation.

Educational implementations using only the Python standard library.
"""

from __future__ import annotations

import random
from typing import List, Tuple


def poly_mul_negacyclic(a: List[int], b: List[int], q: int) -> List[int]:
    """Multiply polynomials a(X), b(X) in Z_q[X] / (X^N + 1) where N = len(a) = len(b)."""
    n = len(a)
    if len(b) != n:
        raise ValueError("Polynomials must have the same length N")
    res = [0] * n
    for i in range(n):
        for j in range(n):
            idx = i + j
            if idx < n:
                res[idx] = (res[idx] + a[i] * b[j]) % q
            else:
                res[idx - n] = (res[idx - n] - a[i] * b[j]) % q
    return res


def compress(x: int, q: int, d: int) -> int:
    """ML-KEM-style Compress_q(x, d) = round((2^d / q) * x) mod 2^d."""
    scale = 1 << d
    return ((x % q) * scale + q // 2) // q % scale


def decompress(y: int, q: int, d: int) -> int:
    """ML-KEM-style Decompress_q(y, d) = round((q / 2^d) * y)."""
    scale = 1 << d
    return ((y % scale) * q + scale // 2) // scale % q


def simulate_bb84(
    num_qubits: int = 200,
    with_eve: bool = False,
    seed: int = 42,
) -> Tuple[int, float]:
    """Simulate BB84 QKD sifting and QBER with or without an intercept-resend Eve.

    Bases: 0 = rectilinear (+), 1 = diagonal (x).
    Returns (sifted_key_length, qber).
    """
    rng = random.Random(seed)
    alice_bits = [rng.randint(0, 1) for _ in range(num_qubits)]
    alice_bases = [rng.randint(0, 1) for _ in range(num_qubits)]
    bob_bases = [rng.randint(0, 1) for _ in range(num_qubits)]

    bob_bits: List[int] = []
    for a_bit, a_base, b_base in zip(alice_bits, alice_bases, bob_bases):
        if with_eve:
            e_base = rng.randint(0, 1)
            e_bit = a_bit if e_base == a_base else rng.randint(0, 1)
            b_bit = e_bit if b_base == e_base else rng.randint(0, 1)
        else:
            b_bit = a_bit if b_base == a_base else rng.randint(0, 1)
        bob_bits.append(b_bit)

    sifted = [
        (a_bit, b_bit)
        for a_bit, a_base, b_bit, b_base in zip(alice_bits, alice_bases, bob_bits, bob_bases)
        if a_base == b_base
    ]
    if not sifted:
        return 0, 0.0
    mismatches = sum(1 for a_bit, b_bit in sifted if a_bit != b_bit)
    return len(sifted), mismatches / len(sifted)
