"""Chapter 05 lab: AES-128 implemented from scratch (FIPS 197)."""

from __future__ import annotations

from lab05_gf256 import aes_inv_sbox_table, aes_sbox_table, gf_mul, gf_xtime

SBOX = aes_sbox_table()
INV_SBOX = aes_inv_sbox_table()
RCON = [0x00, 0x01, 0x02, 0x04, 0x08, 0x10, 0x20, 0x40, 0x80, 0x1B, 0x36]


def _bytes_to_state(block: bytes) -> list[list[int]]:
    # Column-major 4x4 state matrix (FIPS 197 Section 3.4)
    return [[block[r + 4 * c] for c in range(4)] for r in range(4)]


def _state_to_bytes(state: list[list[int]]) -> bytes:
    return bytes(state[r][c] for c in range(4) for r in range(4))


def sub_bytes(state: list[list[int]]) -> None:
    for r in range(4):
        for c in range(4):
            state[r][c] = SBOX[state[r][c]]


def inv_sub_bytes(state: list[list[int]]) -> None:
    for r in range(4):
        for c in range(4):
            state[r][c] = INV_SBOX[state[r][c]]


def shift_rows(state: list[list[int]]) -> None:
    for r in range(1, 4):
        state[r] = state[r][r:] + state[r][:r]


def inv_shift_rows(state: list[list[int]]) -> None:
    for r in range(1, 4):
        state[r] = state[r][-r:] + state[r][:-r]


def mix_columns(state: list[list[int]]) -> None:
    for c in range(4):
        a0, a1, a2, a3 = state[0][c], state[1][c], state[2][c], state[3][c]
        t = a0 ^ a1 ^ a2 ^ a3
        state[0][c] = a0 ^ t ^ gf_xtime(a0 ^ a1)
        state[1][c] = a1 ^ t ^ gf_xtime(a1 ^ a2)
        state[2][c] = a2 ^ t ^ gf_xtime(a2 ^ a3)
        state[3][c] = a3 ^ t ^ gf_xtime(a3 ^ a0)


def inv_mix_columns(state: list[list[int]]) -> None:
    for c in range(4):
        a0, a1, a2, a3 = state[0][c], state[1][c], state[2][c], state[3][c]
        state[0][c] = gf_mul(a0, 14) ^ gf_mul(a1, 11) ^ gf_mul(a2, 13) ^ gf_mul(a3, 9)
        state[1][c] = gf_mul(a0, 9) ^ gf_mul(a1, 14) ^ gf_mul(a2, 11) ^ gf_mul(a3, 13)
        state[2][c] = gf_mul(a0, 13) ^ gf_mul(a1, 9) ^ gf_mul(a2, 14) ^ gf_mul(a3, 11)
        state[3][c] = gf_mul(a0, 11) ^ gf_mul(a1, 13) ^ gf_mul(a2, 9) ^ gf_mul(a3, 14)


def add_round_key(state: list[list[int]], rk: list[list[int]]) -> None:
    for r in range(4):
        for c in range(4):
            state[r][c] ^= rk[r][c]


def key_expansion(key: bytes) -> list[list[list[int]]]:
    """Expand a 16-byte AES-128 key into 11 round keys (4x4 matrices)."""
    if len(key) != 16:
        raise ValueError("AES-128 key must be 16 bytes")
    w = [list(key[4 * i : 4 * i + 4]) for i in range(4)]
    for i in range(4, 44):
        temp = w[i - 1][:]
        if i % 4 == 0:
            temp = temp[1:] + temp[:1]  # RotWord
            temp = [SBOX[b] for b in temp]  # SubWord
            temp[0] ^= RCON[i // 4]
        w.append([w[i - 4][j] ^ temp[j] for j in range(4)])
    round_keys = []
    for rd in range(11):
        cols = w[4 * rd : 4 * rd + 4]
        round_keys.append([[cols[c][r] for c in range(4)] for r in range(4)])
    return round_keys


def aes128_encrypt_block(key: bytes, block: bytes) -> bytes:
    if len(block) != 16:
        raise ValueError("AES block must be 16 bytes")
    rks = key_expansion(key)
    state = _bytes_to_state(block)
    add_round_key(state, rks[0])
    for rd in range(1, 10):
        sub_bytes(state)
        shift_rows(state)
        mix_columns(state)
        add_round_key(state, rks[rd])
    sub_bytes(state)
    shift_rows(state)
    add_round_key(state, rks[10])
    return _state_to_bytes(state)


def aes128_decrypt_block(key: bytes, block: bytes) -> bytes:
    if len(block) != 16:
        raise ValueError("AES block must be 16 bytes")
    rks = key_expansion(key)
    state = _bytes_to_state(block)
    add_round_key(state, rks[10])
    for rd in range(9, 0, -1):
        inv_shift_rows(state)
        inv_sub_bytes(state)
        add_round_key(state, rks[rd])
        inv_mix_columns(state)
    inv_shift_rows(state)
    inv_sub_bytes(state)
    add_round_key(state, rks[0])
    return _state_to_bytes(state)
