"""Chương 03: đoán đầu ra của bộ sinh đồng dư tuyến tính (LCG).

x_{i+1} = (a * x_i + c) mod m.

- recover_ac: biết m và ba đầu ra liên tiếp -> tìm a, c.
- recover_modulus: không biết m -> tìm m bằng ước chung lớn nhất của các "định thức".
- java_random: LCG 48 bit của java.util.Random, chỉ lộ 32 bit cao; khôi phục trạng thái từ hai lần nextInt() bằng vét 2^16.

Chạy: python3 lab03_lcg_predict.py
"""
from __future__ import annotations

from functools import reduce
from math import gcd


class LCG:
    def __init__(self, m: int, a: int, c: int, seed: int):
        self.m, self.a, self.c, self.x = m, a, c, seed % m

    def next(self) -> int:
        self.x = (self.a * self.x + self.c) % self.m
        return self.x


def recover_ac(x0: int, x1: int, x2: int, m: int) -> tuple[int, int]:
    """a = (x2 - x1) / (x1 - x0) mod m, c = x1 - a x0. Cần x1 - x0 khả nghịch modulo m."""
    a = (x2 - x1) * pow(x1 - x0, -1, m) % m
    c = (x1 - a * x0) % m
    return a, c


def recover_modulus(xs: list[int]) -> int:
    """t_i = x_{i+1} - x_i thoả t_{i+1} = a t_i (mod m), nên u_i = t_{i+2} t_i - t_{i+1}^2 chia hết cho m."""
    t = [y - x for x, y in zip(xs, xs[1:])]
    u = [abs(t[i + 2] * t[i] - t[i + 1] ** 2) for i in range(len(t) - 2)]
    return reduce(gcd, u)


def predict(xs: list[int], count: int, m: int | None = None) -> list[int]:
    """Từ các đầu ra quan sát được, đoán count đầu ra tiếp theo."""
    if m is None:
        m = recover_modulus(xs)
    a, c = recover_ac(xs[0], xs[1], xs[2], m)
    g = LCG(m, a, c, xs[-1])
    return [g.next() for _ in range(count)]


# ---------- java.util.Random ----------

JAVA_A = 0x5DEECE66D
JAVA_C = 0xB
JAVA_M = 1 << 48


def java_scramble(seed: int) -> int:
    return (seed ^ JAVA_A) % JAVA_M


def java_next_int(state: int) -> tuple[int, int]:
    """Trả về (trạng thái mới, giá trị nextInt() có dấu 32 bit)."""
    state = (JAVA_A * state + JAVA_C) % JAVA_M
    v = state >> 16
    if v >= 1 << 31:
        v -= 1 << 32
    return state, v


def java_ints(seed: int, k: int) -> list[int]:
    st = java_scramble(seed)
    out = []
    for _ in range(k):
        st, v = java_next_int(st)
        out.append(v)
    return out


def java_recover_state(v1: int, v2: int) -> list[int]:
    """Từ hai giá trị nextInt() liên tiếp, tìm các trạng thái 48 bit (sau v1) phù hợp: vét 16 bit thấp."""
    hi = (v1 & 0xFFFFFFFF) << 16
    target = v2 & 0xFFFFFFFF
    out = []
    for low in range(1 << 16):
        st = hi | low
        if ((JAVA_A * st + JAVA_C) % JAVA_M) >> 16 == target:
            out.append(st)
    return out


if __name__ == "__main__":
    g = LCG(m=2_147_483_647, a=48_271, c=0, seed=2026)   # MINSTD (Park–Miller), c = 0
    xs = [g.next() for _ in range(6)]
    print("MINSTD 6 dau ra:", xs)
    print("m tim duoc:", recover_modulus(xs + [g.next() for _ in range(4)]))
    g2 = LCG(m=2 ** 31, a=1_103_515_245, c=12_345, seed=7)
    ys = [g2.next() for _ in range(8)]
    print("doan 3 dau ra tiep:", predict(ys, 3, m=2 ** 31), "| that:", [g2.next() for _ in range(3)])
    v = java_ints(42, 4)
    print("java new Random(42).nextInt() x4:", v)
    states = java_recover_state(v[0], v[1])
    st = states[0]
    st, _ = java_next_int(st)
    st, a = java_next_int(st)
    st, b = java_next_int(st)
    print("so trang thai phu hop:", len(states), "| doan v3, v4:", a, b)
