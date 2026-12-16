"""Chapter 08 Lab: Miller-Rabin Primality Testing, Legendre/Jacobi Symbols, and Tonelli-Shanks."""

import random
from lab08_euclid_crt import modexp


def is_probable_prime(n: int, rounds: int = 40, seed: int | None = None) -> bool:
    """Miller-Rabin primality test. Returns False if definitely composite, True if probably prime."""
    if n < 2:
        return False
    small_primes = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
    for p in small_primes:
        if n == p:
            return True
        if n % p == 0:
            return False

    # Write n - 1 = 2^s * d with d odd
    d = n - 1
    s = 0
    while (d & 1) == 0:
        d >>= 1
        s += 1

    rng = random.Random(seed)
    for _ in range(rounds):
        a = rng.randrange(2, n - 1)
        x = modexp(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = (x * x) % n
            if x == n - 1:
                break
        else:
            return False
    return True


def legendre_symbol(a: int, p: int) -> int:
    """Compute Legendre symbol (a/p) for odd prime p: returns 0, 1, or -1."""
    if p < 3 or p % 2 == 0:
        raise ValueError("p must be an odd prime")
    ls = modexp(a % p, (p - 1) // 2, p)
    return -1 if ls == p - 1 else ls


def jacobi_symbol(a: int, n: int) -> int:
    """Compute Jacobi symbol (a/n) for odd positive n without factoring n."""
    if n <= 0 or n % 2 == 0:
        raise ValueError("n must be a positive odd integer")
    a %= n
    result = 1
    while a != 0:
        while (a & 1) == 0:
            a >>= 1
            if n % 8 in (3, 5):
                result = -result
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3:
            result = -result
        a %= n
    return result if n == 1 else 0


def tonelli_shanks(n: int, p: int) -> int:
    """Return r such that r^2 == n (mod p) for odd prime p, or raise ValueError if non-residue."""
    n %= p
    if n == 0:
        return 0
    if legendre_symbol(n, p) != 1:
        raise ValueError(f"{n} is not a quadratic residue modulo {p}")
    if p % 4 == 3:
        return modexp(n, (p + 1) // 4, p)

    # Factor p - 1 = Q * 2^S
    Q = p - 1
    S = 0
    while (Q & 1) == 0:
        Q >>= 1
        S += 1

    z = 2
    while legendre_symbol(z, p) != -1:
        z += 1

    M = S
    c = modexp(z, Q, p)
    t = modexp(n, Q, p)
    R = modexp(n, (Q + 1) // 2, p)

    while t != 1:
        i = 1
        temp = (t * t) % p
        while temp != 1:
            temp = (temp * temp) % p
            i += 1
        b = modexp(c, 1 << (M - i - 1), p)
        M = i
        c = (b * b) % p
        t = (t * c) % p
        R = (R * b) % p
    return R
