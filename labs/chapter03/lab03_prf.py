"""Chương 03: hàm và hoán vị giả ngẫu nhiên (PRF, PRP).

- xor_prf: F_k(x) = k XOR x, một "PRF" tồi; bộ phân biệt hai truy vấn thắng gần như chắc chắn.
- Phân biệt hoán vị ngẫu nhiên với hàm ngẫu nhiên bằng va chạm (bổ đề chuyển PRP/PRF).
- ggm_prf: dựng PRF từ PRG theo Goldreich–Goldwasser–Micali, với PRG minh hoạ dựng từ SHA-256.

Chạy: python3 lab03_prf.py
"""
from __future__ import annotations

import hashlib
import random
from typing import Callable

Oracle = Callable[[int], int]


# ---------- Trò chơi PRF ----------

def random_function(n: int, rng: random.Random) -> Oracle:
    table: dict[int, int] = {}

    def f(x: int) -> int:
        if x not in table:
            table[x] = rng.getrandbits(n)
        return table[x]
    return f


def random_permutation(n: int, rng: random.Random) -> Oracle:
    table: dict[int, int] = {}
    used: set[int] = set()

    def p(x: int) -> int:
        if x not in table:
            while True:
                y = rng.getrandbits(n)
                if y not in used:
                    break
            table[x] = y
            used.add(y)
        return table[x]
    return p


def xor_prf(k: int) -> Oracle:
    return lambda x: k ^ x


def d_xor(oracle: Oracle) -> int:
    """Hỏi x = 0 và x = 1: nếu F(0) XOR F(1) = 1 thì đoán 'PRF'."""
    return int(oracle(0) ^ oracle(1) == 1)


def d_collision(oracle: Oracle, q: int) -> int:
    """Hỏi q điểm khác nhau; thấy va chạm thì chắc chắn không phải hoán vị: trả 1 ('hàm ngẫu nhiên')."""
    ys = [oracle(x) for x in range(q)]
    return int(len(set(ys)) < q)


def estimate(d: Callable[[Oracle], int], make_a: Callable[[random.Random], Oracle],
             make_b: Callable[[random.Random], Oracle], trials: int = 4000, seed: int = 0) -> float:
    rng = random.Random(seed)
    pa = sum(d(make_a(rng)) for _ in range(trials)) / trials
    pb = sum(d(make_b(rng)) for _ in range(trials)) / trials
    return abs(pa - pb)


def birthday_bound(q: int, n: int) -> float:
    return q * (q - 1) / 2 ** (n + 1)


# ---------- GGM ----------

def prg_double(s: bytes) -> tuple[bytes, bytes]:
    """PRG minh hoạ 128 -> 256 bit: (SHA-256(s || 0) cắt 16 byte, SHA-256(s || 1) cắt 16 byte)."""
    return hashlib.sha256(s + b"\x00").digest()[:16], hashlib.sha256(s + b"\x01").digest()[:16]


def ggm_prf(key: bytes, x: str) -> bytes:
    """F_k(x) với x là chuỗi bit '0'/'1': đi xuống cây, bit 0 lấy nửa trái, bit 1 lấy nửa phải."""
    s = key
    for bit in x:
        left, right = prg_double(s)
        s = left if bit == "0" else right
    return s


if __name__ == "__main__":
    n = 16
    adv = estimate(d_xor, lambda r: xor_prf(r.getrandbits(n)), lambda r: random_function(n, r))
    print("F_k(x) = k xor x, loi the:", round(adv, 3))
    for q in (16, 64, 256, 362):
        adv = estimate(lambda o: d_collision(o, q), lambda r: random_function(n, r), lambda r: random_permutation(n, r), trials=2000)
        print("n = 16, q =", q, "| loi the va cham:", round(adv, 3), "| q(q-1)/2^(n+1):", round(birthday_bound(q, n), 3))
    k = bytes(16)
    print("GGM F_k(0101):", ggm_prf(k, "0101").hex())
