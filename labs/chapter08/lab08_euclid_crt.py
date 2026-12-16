"""Chapter 08 Lab: Extended Euclidean Algorithm, Modular Inverse, Fast Exponentiation, and CRT."""

from typing import List, Tuple


def egcd(a: int, b: int) -> Tuple[int, int, int]:
    """Return (g, x, y) such that a*x + b*y = g = gcd(a, b)."""
    old_r, r = a, b
    old_s, s = 1, 0
    old_t, t = 0, 1
    while r != 0:
        q = old_r // r
        old_r, r = r, old_r - q * r
        old_s, s = s, old_s - q * s
        old_t, t = t, old_t - q * t
    if old_r < 0:
        return -old_r, -old_s, -old_t
    return old_r, old_s, old_t


def modinv(a: int, m: int) -> int:
    """Return a^(-1) mod m if gcd(a, m) == 1, else raise ValueError."""
    if m <= 0:
        raise ValueError("Modulus must be positive")
    g, x, _ = egcd(a % m, m)
    if g != 1:
        raise ValueError(f"{a} has no inverse modulo {m} (gcd={g})")
    return x % m


def modexp(base: int, exp: int, mod: int) -> int:
    """Square-and-multiply modular exponentiation: (base ** exp) % mod."""
    if mod <= 0:
        raise ValueError("Modulus must be positive")
    if exp < 0:
        base = modinv(base, mod)
        exp = -exp
    result = 1
    base %= mod
    while exp > 0:
        if exp & 1:
            result = (result * base) % mod
        base = (base * base) % mod
        exp >>= 1
    return result


def crt(remainders: List[int], moduli: List[int]) -> Tuple[int, int]:
    """Solve x == r_i (mod m_i) for pairwise coprime moduli. Returns (x mod M, M)."""
    if len(remainders) != len(moduli) or not moduli:
        raise ValueError("Need non-empty equal-length lists")
    M = 1
    for m in moduli:
        M *= m
    total = 0
    for r_i, m_i in zip(remainders, moduli):
        M_i = M // m_i
        y_i = modinv(M_i, m_i)
        total = (total + r_i * M_i * y_i) % M
    return total, M
