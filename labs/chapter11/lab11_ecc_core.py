"""Chapter 11 Lab: Elliptic Curves over F_p, ECDH, and Montgomery Ladder."""
from typing import Optional, Tuple

Point = Optional[Tuple[int, int]]  # None represents the point at infinity O


def is_on_curve(P: Point, a: int, b: int, p: int) -> bool:
    if P is None:
        return True
    x, y = P
    return (y * y - (x * x * x + a * x + b)) % p == 0


def point_neg(P: Point, p: int) -> Point:
    if P is None:
        return None
    return (P[0], (-P[1]) % p)


def point_add(P: Point, Q: Point, a: int, p: int) -> Point:
    if P is None:
        return Q
    if Q is None:
        return P
    x1, y1 = P
    x2, y2 = Q
    if x1 == x2 and (y1 + y2) % p == 0:
        return None
    if P == Q:
        if y1 % p == 0:
            return None
        lam = ((3 * x1 * x1 + a) * pow(2 * y1, -1, p)) % p
    else:
        lam = ((y2 - y1) * pow((x2 - x1) % p, -1, p)) % p
    x3 = (lam * lam - x1 - x2) % p
    y3 = (lam * (x1 - x3) - y1) % p
    return (x3, y3)


def scalar_mult(k: int, P: Point, a: int, p: int) -> Point:
    if k == 0 or P is None:
        return None
    if k < 0:
        return scalar_mult(-k, point_neg(P, p), a, p)
    result: Point = None
    addend: Point = P
    while k > 0:
        if k & 1:
            result = point_add(result, addend, a, p)
        addend = point_add(addend, addend, a, p)
        k >>= 1
    return result


def montgomery_ladder_x(u: int, k: int, A: int, p: int) -> int:
    """Constant-time x-only Montgomery ladder for By^2 = x^3 + Ax^2 + x (mod p)."""
    a24 = ((A - 2) * pow(4, -1, p)) % p
    x_1 = u % p
    x_2, z_2 = 1, 0
    x_3, z_3 = u % p, 1
    swap = 0
    for t in range(k.bit_length() - 1, -1, -1):
        k_t = (k >> t) & 1
        swap ^= k_t
        if swap:
            x_2, x_3 = x_3, x_2
            z_2, z_3 = z_3, z_2
        swap = k_t

        A_val = (x_2 + z_2) % p
        AA = (A_val * A_val) % p
        B_val = (x_2 - z_2) % p
        BB = (B_val * B_val) % p
        E = (AA - BB) % p
        C = (x_3 + z_3) % p
        D = (x_3 - z_3) % p
        DA = (D * A_val) % p
        CB = (C * B_val) % p
        x_3 = pow(DA + CB, 2, p)
        z_3 = (x_1 * pow(DA - CB, 2, p)) % p
        x_2 = (AA * BB) % p
        z_2 = (E * (AA + a24 * E)) % p

    if swap:
        x_2, x_3 = x_3, x_2
        z_2, z_3 = z_3, z_2
    return (x_2 * pow(z_2, -1, p)) % p if z_2 != 0 else 0
