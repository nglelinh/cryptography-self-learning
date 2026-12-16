"""Chapter 05 lab: Finite field GF(2^8) arithmetic and AES S-box generation."""

from __future__ import annotations

AES_MOD = 0x11B  # x^8 + x^4 + x^3 + x + 1


def gf_add(a: int, b: int) -> int:
    return (a ^ b) & 0xFF


def gf_xtime(a: int) -> int:
    """Multiply by x (0x02) in GF(2^8) modulo x^8 + x^4 + x^3 + x + 1."""
    a &= 0xFF
    res = a << 1
    if res & 0x100:
        res ^= AES_MOD
    return res & 0xFF


def gf_mul(a: int, b: int) -> int:
    """Multiply two elements in GF(2^8) using Russian peasant multiplication."""
    a &= 0xFF
    b &= 0xFF
    res = 0
    for _ in range(8):
        if b & 1:
            res ^= a
        a = gf_xtime(a)
        b >>= 1
    return res


def gf_pow(a: int, exp: int) -> int:
    res = 1
    base = a & 0xFF
    while exp > 0:
        if exp & 1:
            res = gf_mul(res, base)
        base = gf_mul(base, base)
        exp >>= 1
    return res


def gf_inv(a: int) -> int:
    """Multiplicative inverse in GF(2^8) via Fermat's little theorem: a^254 (0 -> 0)."""
    a &= 0xFF
    if a == 0:
        return 0
    return gf_pow(a, 254)


def _rotl8(x: int, n: int) -> int:
    return ((x << n) | (x >> (8 - n))) & 0xFF


def aes_sbox_byte(x: int) -> int:
    """Compute AES S-box(x) = affine(gf_inv(x)) from first principles."""
    inv = gf_inv(x)
    return inv ^ _rotl8(inv, 1) ^ _rotl8(inv, 2) ^ _rotl8(inv, 3) ^ _rotl8(inv, 4) ^ 0x63


def aes_sbox_table() -> list[int]:
    return [aes_sbox_byte(i) for i in range(256)]


def aes_inv_sbox_table() -> list[int]:
    sbox = aes_sbox_table()
    inv = [0] * 256
    for i, v in enumerate(sbox):
        inv[v] = i
    return inv
