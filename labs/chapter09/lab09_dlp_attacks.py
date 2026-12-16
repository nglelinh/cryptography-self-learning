"""Chapter 09 Lab: Baby-Step Giant-Step, Pollard's Rho (Floyd), and Pohlig-Hellman."""

import math
from typing import Dict, List, Optional, Tuple


def baby_step_giant_step(g: int, h: int, p: int, order: Optional[int] = None) -> Optional[int]:
    """Solve g^x == h (mod p) in O(sqrt(order)) time and space."""
    n = order if order is not None else (p - 1)
    m = math.isqrt(n) + 1

    # Baby steps: g^j mod p -> j
    table: Dict[int, int] = {}
    cur = 1
    for j in range(m):
        if cur not in table:
            table[cur] = j
        cur = (cur * g) % p

    # Giant steps: h * (g^-m)^i mod p
    g_inv_m = pow(g, -m, p)
    gamma = h % p
    for i in range(m + 1):
        if gamma in table:
            return i * m + table[gamma]
        gamma = (gamma * g_inv_m) % p
    return None


def pollard_rho_dlog(g: int, h: int, p: int, q: int) -> Optional[int]:
    """Solve g^x == h (mod p) in prime-order-q subgroup using Floyd's cycle-finding."""
    def step(x: int, a: int, b: int) -> Tuple[int, int, int]:
        branch = x % 3
        if branch == 0:
            return (x * x) % p, (2 * a) % q, (2 * b) % q
        elif branch == 1:
            return (x * g) % p, (a + 1) % q, b
        else:
            return (x * h) % p, a, (b + 1) % q

    for start_a in range(1, 5):
        x, a, b = pow(g, start_a, p), start_a % q, 0
        X, A, B = x, a, b
        for _ in range(10 * math.isqrt(q) + 100):
            x, a, b = step(x, a, b)
            X, A, B = step(*step(X, A, B))
            if x == X:
                db = (b - B) % q
                if db == 0:
                    break
                da = (A - a) % q
                return (da * pow(db, -1, q)) % q
    return None


def _crt_pair(r1: int, m1: int, r2: int, m2: int) -> Tuple[int, int]:
    M = m1 * m2
    y1 = pow(m2, -1, m1)
    y2 = pow(m1, -1, m2)
    return (r1 * m2 * y1 + r2 * m1 * y2) % M, M


def pohlig_hellman_prime_powers(g: int, h: int, p: int, factors: List[Tuple[int, int]]) -> int:
    """Solve g^x == h (mod p) given prime-power factorization of order(g) = prod q_i^e_i."""
    order = 1
    for q, e in factors:
        order *= q ** e

    congruences: List[Tuple[int, int]] = []
    for q, e in factors:
        q_e = q ** e
        g_i = pow(g, order // q, p)
        x_i = 0
        for k in range(e):
            # Compute h_k = (h * g^(-x_i))^(order / q^(k+1)) mod p
            exp = order // (q ** (k + 1))
            hk = pow((h * pow(g, -x_i, p)) % p, exp, p)
            d_k = baby_step_giant_step(g_i, hk, p, order=q)
            if d_k is None:
                raise ValueError("DLP has no solution")
            x_i += d_k * (q ** k)
        congruences.append((x_i, q_e))

    res, mod = congruences[0]
    for r_i, m_i in congruences[1:]:
        res, mod = _crt_pair(res, mod, r_i, m_i)
    return res
