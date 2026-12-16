"""Chapter 04 lab: RC4 keystream and second-byte Mantin-Shamir bias."""

from __future__ import annotations

import random


def rc4_ksa(key: bytes) -> list[int]:
    """RC4 Key-Scheduling Algorithm (KSA)."""
    if not key:
        raise ValueError("key must be non-empty")
    S = list(range(256))
    j = 0
    klen = len(key)
    for i in range(256):
        j = (j + S[i] + key[i % klen]) & 0xFF
        S[i], S[j] = S[j], S[i]
    return S


def rc4_prga(S: list[int], n: int) -> bytes:
    """RC4 Pseudo-Random Generation Algorithm (PRGA), returning n keystream bytes."""
    S = S[:]
    i = 0
    j = 0
    out = bytearray(n)
    for k in range(n):
        i = (i + 1) & 0xFF
        j = (j + S[i]) & 0xFF
        S[i], S[j] = S[j], S[i]
        out[k] = S[(S[i] + S[j]) & 0xFF]
    return bytes(out)


def rc4_keystream(key: bytes, n: int) -> bytes:
    return rc4_prga(rc4_ksa(key), n)


def rc4_encrypt(key: bytes, data: bytes) -> bytes:
    ks = rc4_keystream(key, len(data))
    return bytes(a ^ b for a, b in zip(data, ks))


def measure_second_byte_bias(
    trials: int = 20_000, key_len: int = 16, seed: int = 2026
) -> tuple[int, float]:
    """Count how often the second RC4 output byte Z_2 (index 1) equals 0.

    By Mantin-Shamir (2001), Pr[Z_2 = 0] ~ 2/256 = 0.0078125 instead of 1/256.
    """
    rng = random.Random(seed)
    zeros = 0
    for _ in range(trials):
        key = rng.randbytes(key_len)
        ks = rc4_keystream(key, 2)
        if ks[1] == 0:
            zeros += 1
    return zeros, zeros / trials
