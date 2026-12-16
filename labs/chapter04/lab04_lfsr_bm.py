"""Chapter 04 lab: LFSR over GF(2) and Berlekamp-Massey recovery."""

from __future__ import annotations


def lfsr_generate(taps: list[int], init_state: list[int], n: int) -> list[int]:
    """Generate n output bits from an LFSR over GF(2).

    taps: 1-indexed feedback tap positions c_1, ..., c_L where
          s_{t} = sum_{j in taps} s_{t - j} (mod 2).
    init_state: initial bits [s_0, s_1, ..., s_{L-1}] of length L.
    """
    L = len(init_state)
    if L == 0:
        raise ValueError("init_state must be non-empty")
    out = [b & 1 for b in init_state]
    while len(out) < n:
        nxt = 0
        for j in taps:
            nxt ^= out[-j]
        out.append(nxt)
    return out[:n]


def berlekamp_massey(bits: list[int]) -> tuple[int, list[int]]:
    """Berlekamp-Massey algorithm over GF(2).

    Returns (L, C) where L is the linear complexity and C = [1, c_1, ..., c_L]
    is the minimal connection polynomial C(D) = 1 + c_1 D + ... + c_L D^L
    such that s_t + sum_{j=1}^L c_j s_{t-j} = 0 (mod 2) for all t >= L.
    """
    s = [b & 1 for b in bits]
    n = len(s)
    C = [1] + [0] * n
    B = [1] + [0] * n
    L = 0
    m = -1
    for N in range(n):
        d = s[N]
        for i in range(1, L + 1):
            d ^= C[i] & s[N - i]
        if d == 1:
            T = C[:]
            shift = N - m
            for i in range(n - shift + 1):
                if B[i]:
                    C[i + shift] ^= 1
            if 2 * L <= N:
                L = N + 1 - L
                m = N
                B = T
    return L, C[: L + 1]


def predict_lfsr(observed: list[int], extra: int) -> list[int]:
    """Recover the minimal LFSR from observed bits and predict `extra` future bits."""
    L, C = berlekamp_massey(observed)
    taps = [j for j in range(1, L + 1) if C[j] == 1]
    full = lfsr_generate(taps, observed[:L], len(observed) + extra)
    return full[len(observed) :]


def lfsr_period(taps: list[int], init_state: list[int], limit: int = 100_000) -> int:
    """Return the period of an LFSR starting from init_state."""
    L = len(init_state)
    state = tuple(b & 1 for b in init_state)
    start = state
    for step in range(1, limit + 1):
        nxt = 0
        for j in taps:
            nxt ^= state[-j]
        state = state[1:] + (nxt,)
        if state == start:
            return step
    return -1
