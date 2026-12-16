"""Chapter 04 lab: ChaCha20 (RFC 8439) and two-time pad crib dragging."""

from __future__ import annotations

import struct

MASK32 = 0xFFFFFFFF
CONSTANTS = (0x61707865, 0x3320646E, 0x79622D32, 0x6B206574)  # "expand 32-byte k"


def rotl32(x: int, n: int) -> int:
    return ((x << n) | (x >> (32 - n))) & MASK32


def quarter_round(a: int, b: int, c: int, d: int) -> tuple[int, int, int, int]:
    """RFC 8439 Section 2.1 ChaCha20 quarter round."""
    a = (a + b) & MASK32
    d ^= a
    d = rotl32(d, 16)

    c = (c + d) & MASK32
    b ^= c
    b = rotl32(b, 12)

    a = (a + b) & MASK32
    d ^= a
    d = rotl32(d, 8)

    c = (c + d) & MASK32
    b ^= c
    b = rotl32(b, 7)

    return a, b, c, d


def _qr_on_state(state: list[int], i: int, j: int, k: int, l: int) -> None:
    state[i], state[j], state[k], state[l] = quarter_round(
        state[i], state[j], state[k], state[l]
    )


def chacha20_block(key: bytes, counter: int, nonce: bytes) -> bytes:
    """RFC 8439 Section 2.3 ChaCha20 block function (returns 64 bytes)."""
    if len(key) != 32:
        raise ValueError("key must be 32 bytes")
    if len(nonce) != 12:
        raise ValueError("nonce must be 12 bytes")

    key_words = struct.unpack("<8I", key)
    nonce_words = struct.unpack("<3I", nonce)
    initial = list(CONSTANTS) + list(key_words) + [counter & MASK32] + list(nonce_words)
    working = initial[:]

    for _ in range(10):  # 20 rounds = 10 double rounds (column + diagonal)
        # Column rounds
        _qr_on_state(working, 0, 4, 8, 12)
        _qr_on_state(working, 1, 5, 9, 13)
        _qr_on_state(working, 2, 6, 10, 14)
        _qr_on_state(working, 3, 7, 11, 15)
        # Diagonal rounds
        _qr_on_state(working, 0, 5, 10, 15)
        _qr_on_state(working, 1, 6, 11, 12)
        _qr_on_state(working, 2, 7, 8, 13)
        _qr_on_state(working, 3, 4, 9, 14)

    out_words = [(w + init) & MASK32 for w, init in zip(working, initial)]
    return struct.pack("<16I", *out_words)


def chacha20_encrypt(key: bytes, counter: int, nonce: bytes, plaintext: bytes) -> bytes:
    """RFC 8439 Section 2.4 ChaCha20 stream encryption/decryption."""
    out = bytearray()
    for block_idx in range(0, len(plaintext), 64):
        ks = chacha20_block(key, counter + (block_idx // 64), nonce)
        chunk = plaintext[block_idx : block_idx + 64]
        out.extend(a ^ b for a, b in zip(chunk, ks))
    return bytes(out)


def crib_drag(c1: bytes, c2: bytes, crib: bytes) -> list[tuple[int, bytes]]:
    """Slide a known/guessed crib across c1 XOR c2 and return (offset, candidate_bytes)."""
    xor_buf = bytes(a ^ b for a, b in zip(c1, c2))
    results = []
    for pos in range(len(xor_buf) - len(crib) + 1):
        cand = bytes(xor_buf[pos + i] ^ crib[i] for i in range(len(crib)))
        results.append((pos, cand))
    return results
