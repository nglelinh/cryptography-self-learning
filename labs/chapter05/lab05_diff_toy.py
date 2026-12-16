"""Chapter 05 lab: Toy 4-bit SPN differential cryptanalysis and DDT."""

from __future__ import annotations

# Classic 4-bit S-box from Heys's tutorial on differential & linear cryptanalysis
TOY_SBOX = [0xE, 0x4, 0xD, 0x1, 0x2, 0xF, 0xB, 0x8, 0x3, 0xA, 0x6, 0xC, 0x5, 0x9, 0x0, 0x7]
TOY_INV_SBOX = [0] * 16
for _i, _v in enumerate(TOY_SBOX):
    TOY_INV_SBOX[_v] = _i


def difference_distribution_table(sbox: list[int] = TOY_SBOX) -> list[list[int]]:
    """Compute the 16x16 Difference Distribution Table (DDT) of a 4-bit S-box."""
    n = len(sbox)
    ddt = [[0] * n for _ in range(n)]
    for dx in range(n):
        for x in range(n):
            dy = sbox[x] ^ sbox[x ^ dx]
            ddt[dx][dy] += 1
    return ddt


def max_nontrivial_ddt(sbox: list[int] = TOY_SBOX) -> tuple[int, int, int]:
    """Return (max_count, best_dx, best_dy) for dx != 0."""
    ddt = difference_distribution_table(sbox)
    best = (0, 0, 0)
    for dx in range(1, len(sbox)):
        for dy in range(len(sbox)):
            if ddt[dx][dy] > best[0]:
                best = (ddt[dx][dy], dx, dy)
    return best


def toy_2round_encrypt(x: int, k0: int, k1: int, k2: int) -> int:
    """Two-round 4-bit toy cipher: y = S(S(x ^ k0) ^ k1) ^ k2."""
    u1 = x ^ k0
    v1 = TOY_SBOX[u1]
    u2 = v1 ^ k1
    v2 = TOY_SBOX[u2]
    return v2 ^ k2


def recover_last_round_key(
    k0: int,
    k1: int,
    k2: int,
    differentials: tuple[tuple[int, int], ...] = ((0xB, 0x2), (0x4, 0x6)),
) -> tuple[int, list[int]]:
    """Differential attack recovering k2 using high-probability differentials.

    In TOY_SBOX, (0xB -> 0x2) holds with 8/16 and (0x4 -> 0x6) holds with 6/16.
    Combining both breaks single-differential ties and uniquely identifies k2.
    """
    counts = [0] * 16
    for dx, expected_dy1 in differentials:
        for x in range(16):
            y1 = toy_2round_encrypt(x, k0, k1, k2)
            y2 = toy_2round_encrypt(x ^ dx, k0, k1, k2)
            for k2_guess in range(16):
                u2_a = TOY_INV_SBOX[y1 ^ k2_guess]
                u2_b = TOY_INV_SBOX[y2 ^ k2_guess]
                if (u2_a ^ u2_b) == expected_dy1:
                    counts[k2_guess] += 1
    best_k2 = max(range(16), key=lambda k: counts[k])
    return best_k2, counts
