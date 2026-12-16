"""Chapter 10 Lab: Pollard Rho Factoring, Hastad Broadcast Attack (e=3), and Wiener Small-d Attack."""

import math
from typing import List, Optional, Tuple


def pollard_rho_factor(n: int) -> Optional[int]:
    """Find a nontrivial factor of composite n using Pollard's Rho."""
    if n % 2 == 0:
        return 2
    for c in range(1, 20):
        x, y, d = 2, 2, 1
        while d == 1:
            x = (x * x + c) % n
            y = (y * y + c) % n
            y = (y * y + c) % n
            d = math.gcd(abs(x - y), n)
        if 1 < d < n:
            return d
    return None


def integer_cbrt(x: int) -> int:
    """Exact integer cube root floor(x^(1/3)) via binary search."""
    lo, hi = 0, 1 << ((x.bit_length() + 2) // 3 + 1)
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if mid * mid * mid <= x:
            lo = mid
        else:
            hi = mid - 1
    return lo


def hastad_broadcast_attack(ciphertexts: List[int], moduli: List[int]) -> int:
    """Recover m from 3 unpadded RSA ciphertexts c_i = m^3 mod n_i via CRT + cube root."""
    if len(ciphertexts) != 3 or len(moduli) != 3:
        raise ValueError("Need 3 (c_i, n_i) pairs for e=3")
    N = moduli[0] * moduli[1] * moduli[2]
    total = 0
    for c_i, n_i in zip(ciphertexts, moduli):
        N_i = N // n_i
        y_i = pow(N_i, -1, n_i)
        total = (total + c_i * N_i * y_i) % N
    return integer_cbrt(total)


def _continued_fraction(num: int, den: int) -> List[int]:
    cf = []
    while den != 0:
        q = num // den
        cf.append(q)
        num, den = den, num - q * den
    return cf


def _convergents(cf: List[int]) -> List[Tuple[int, int]]:
    convs = []
    h1, h2 = 1, 0
    k1, k2 = 0, 1
    for q in cf:
        h = q * h1 + h2
        k = q * k1 + k2
        convs.append((h, k))
        h2, h1 = h1, h
        k2, k1 = k1, k
    return convs


def wiener_attack(n: int, e: int) -> Optional[Tuple[int, int, int]]:
    """Recover (d, p, q) if d < (1/3) * n^(1/4) via continued fractions of e/n."""
    cf = _continued_fraction(e, n)
    for k, d in _convergents(cf):
        if k == 0 or d == 0:
            continue
        if (e * d - 1) % k != 0:
            continue
        phi = (e * d - 1) // k
        # Solve x^2 - (n - phi + 1) x + n = 0
        s = n - phi + 1
        disc = s * s - 4 * n
        if disc >= 0:
            sq = math.isqrt(disc)
            if sq * sq == disc and (s + sq) % 2 == 0:
                p = (s + sq) // 2
                q = (s - sq) // 2
                if p * q == n:
                    return d, p, q
    return None
