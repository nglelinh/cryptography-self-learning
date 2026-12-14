"""Chương 03: máy sinh giả ngẫu nhiên (PRG) yếu và bộ phân biệt.

- G_parity: n bit -> n + 1 bit, bit cuối là chẵn lẻ của n bit đầu.
- G_lfsr: thanh ghi dịch phản hồi tuyến tính 16 bit; vượt qua phép thử tần suất nhưng bị Berlekamp–Massey phá.
- G_noisy_parity(eps): mỗi mẫu có lợi thế đơn lẻ eps; dùng để minh hoạ lập luận lai với nhiều mẫu.

Chạy: python3 lab03_prg_distinguisher.py
"""
from __future__ import annotations

import math
import random
from typing import Callable

Bits = list[int]


def uniform(n: int, rng: random.Random) -> Bits:
    return [rng.getrandbits(1) for _ in range(n)]


# ---------- Các PRG yếu ----------

def g_parity(seed: Bits) -> Bits:
    return seed + [sum(seed) & 1]


def g_lfsr(seed: Bits, out_len: int, taps: tuple[int, ...] = (16, 14, 13, 11)) -> Bits:
    """LFSR Fibonacci 16 bit với đa thức x^16 + x^14 + x^13 + x^11 + 1 (chu kỳ cực đại 2^16 - 1)."""
    state = list(seed[:16])
    if not any(state):
        state[0] = 1
    out = []
    for _ in range(out_len):
        out.append(state[-1])
        fb = 0
        for t in taps:
            fb ^= state[t - 1]
        state = [fb] + state[:-1]
    return out


# ---------- Bộ phân biệt ----------

def d_parity(x: Bits) -> int:
    return int((sum(x[:-1]) & 1) == x[-1])


def monobit_pvalue(x: Bits) -> float:
    """Phép thử tần suất (NIST SP 800-22, mục 2.1): p-value; p < 0,01 coi là không ngẫu nhiên."""
    s = abs(sum(2 * b - 1 for b in x)) / math.sqrt(len(x))
    return math.erfc(s / math.sqrt(2))


def berlekamp_massey(x: Bits) -> int:
    """Độ phức tạp tuyến tính: độ dài LFSR ngắn nhất sinh ra x (trên GF(2))."""
    n = len(x)
    c = [0] * (n + 1)
    b = [0] * (n + 1)
    c[0] = b[0] = 1
    L, m = 0, -1
    for i in range(n):
        d = x[i]
        for j in range(1, L + 1):
            d ^= c[j] & x[i - j]
        if d:
            t = c[:]
            shift = i - m
            for j in range(n + 1 - shift):
                c[j + shift] ^= b[j]
            if 2 * L <= i:
                L, m, b = i + 1 - L, i, t
    return L


def d_linear_complexity(x: Bits, threshold: int = 20) -> int:
    """Trả 1 nếu độ phức tạp tuyến tính nhỏ (chuỗi ngẫu nhiên dài N có độ phức tạp khoảng N/2)."""
    return int(berlekamp_massey(x) <= threshold)


def estimate_advantage(sample_prg: Callable[[random.Random], Bits], sample_uniform: Callable[[random.Random], Bits],
                       d: Callable[[Bits], int], trials: int = 4000, seed: int = 0) -> float:
    rng = random.Random(seed)
    p_g = sum(d(sample_prg(rng)) for _ in range(trials)) / trials
    p_u = sum(d(sample_uniform(rng)) for _ in range(trials)) / trials
    return abs(p_g - p_u)


# ---------- Lập luận lai: nhiều mẫu ----------

def g_noisy_parity(n: int, eps: float, rng: random.Random) -> Bits:
    """Mẫu n bit: với xác suất 2*eps bit cuối là chẵn lẻ của phần đầu, ngược lại ngẫu nhiên. Lợi thế của d_parity đúng bằng eps."""
    x = uniform(n - 1, rng)
    last = (sum(x) & 1) if rng.random() < 2 * eps else rng.getrandbits(1)
    return x + [last]


def multi_sample_advantage(q: int, eps: float, n: int = 16, trials: int = 4000, seed: int = 0) -> float:
    """Lợi thế của bộ phân biệt 'đa số' khi thấy q mẫu: trả 1 nếu quá nửa số mẫu khớp chẵn lẻ."""
    rng = random.Random(seed)

    def d(samples: list[Bits]) -> int:
        hits = sum(d_parity(s) for s in samples)
        return 1 if 2 * hits > q else (rng.getrandbits(1) if 2 * hits == q else 0)

    p_g = sum(d([g_noisy_parity(n, eps, rng) for _ in range(q)]) for _ in range(trials)) / trials
    p_u = sum(d([uniform(n, rng) for _ in range(q)]) for _ in range(trials)) / trials
    return abs(p_g - p_u)


def multi_sample_advantage_exact(q: int, eps: float) -> float:
    """Lợi thế chính xác của bộ phân biệt đa số: so sánh Binomial(q, 1/2 + eps) với Binomial(q, 1/2)."""
    def p_accept(p: float) -> float:
        tot = 0.0
        for k in range(q + 1):
            w = math.comb(q, k) * p ** k * (1 - p) ** (q - k)
            tot += w if 2 * k > q else (w / 2 if 2 * k == q else 0.0)
        return tot
    return p_accept(0.5 + eps) - p_accept(0.5)


if __name__ == "__main__":
    n = 16
    adv = estimate_advantage(lambda r: g_parity(uniform(n, r)), lambda r: uniform(n + 1, r), d_parity)
    print("G_parity, D_parity: loi the", round(adv, 3))
    rng = random.Random(1)
    s = g_lfsr(uniform(16, rng), 1000)
    print("LFSR 1000 bit: monobit p =", round(monobit_pvalue(s), 3), "| do phuc tap tuyen tinh", berlekamp_massey(s))
    u = uniform(1000, rng)
    print("Ngau nhien 1000 bit: monobit p =", round(monobit_pvalue(u), 3), "| do phuc tap tuyen tinh", berlekamp_massey(u))
    adv = estimate_advantage(lambda r: g_lfsr(uniform(16, r), 64), lambda r: uniform(64, r), d_linear_complexity, trials=1000)
    print("LFSR 64 bit, D_BM: loi the", round(adv, 3))
    for q in (1, 4, 16, 64):
        print("q =", q, "loi the da so (mo phong / chinh xac):", round(multi_sample_advantage(q, 0.05, trials=20000), 3),
              round(multi_sample_advantage_exact(q, 0.05), 3), "| can lai q*eps =", round(q * 0.05, 2))
