"""Nguồn entropy: bộ trích von Neumann, ước lượng min-entropy kiểu "giá trị phổ biến nhất",
và hai phép kiểm tra sức khoẻ của NIST SP 800-90B (Repetition Count, Adaptive Proportion).

Chạy: python3 lab02_entropy_source.py
"""
from __future__ import annotations

import math
import random


def biased_bits(n: int, p_one: float, seed: int = 0) -> list[int]:
    rng = random.Random(seed)
    return [1 if rng.random() < p_one else 0 for _ in range(n)]


def von_neumann(bits: list[int]) -> list[int]:
    """Ghép từng cặp: 01 -> 0, 10 -> 1, bỏ 00 và 11. Ra bit đều nếu các bit vào độc lập cùng phân phối."""
    return [a for a, b in zip(bits[0::2], bits[1::2]) if a != b]


def mcv_min_entropy(samples: list[int]) -> float:
    """Ước lượng min-entropy mỗi mẫu theo giá trị phổ biến nhất, dùng cận trên tin cậy 99% (SP 800-90B, mục 6.3.1)."""
    n = len(samples)
    p_hat = max(samples.count(v) for v in set(samples)) / n
    p_u = min(1.0, p_hat + 2.576 * math.sqrt(p_hat * (1 - p_hat) / (n - 1)))
    return -math.log2(p_u)


def rct_cutoff(h: float, alpha_exp: int = 20) -> int:
    """Ngưỡng Repetition Count Test: C = 1 + ceil(alpha_exp / H), với xác suất báo nhầm alpha = 2^-alpha_exp."""
    return 1 + math.ceil(alpha_exp / h)


def repetition_count_test(samples: list[int], cutoff: int) -> bool:
    """True nếu đạt (không có chuỗi giá trị lặp liên tiếp dài tới cutoff)."""
    run = 1
    for a, b in zip(samples, samples[1:]):
        run = run + 1 if a == b else 1
        if run >= cutoff:
            return False
    return True


def apt_cutoff(h: float, window: int = 1024, alpha_exp: int = 20) -> int:
    """Ngưỡng Adaptive Proportion Test theo SP 800-90B: C = 1 + CRITBINOM(window - 1, 2^-H, 1 - 2^-alpha_exp)."""
    p = 2 ** -h
    n = window - 1
    tail = 0.0
    # tính đuôi từ trên xuống bằng log để tránh tràn số
    logs = [math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1) + k * math.log(p) + (n - k) * math.log1p(-p)
            if 0 < p < 1 else (0.0 if (p == 1 and k == n) else -math.inf) for k in range(n + 1)]
    for k in range(n, -1, -1):
        tail += math.exp(logs[k]) if logs[k] > -math.inf else 0.0
        if tail > 2 ** -alpha_exp:
            # k = CRITBINOM(window - 1, p, 1 - alpha); ngưỡng C = 1 + k (đếm cả mẫu tham chiếu)
            return k + 1
    return 1


def adaptive_proportion_test(samples: list[int], cutoff: int, window: int = 1024) -> bool:
    """True nếu đạt: trong mỗi cửa sổ, mẫu đầu tiên không xuất hiện tới cutoff lần."""
    for start in range(0, len(samples) - window + 1, window):
        w = samples[start:start + window]
        if w.count(w[0]) >= cutoff:
            return False
    return True


if __name__ == "__main__":
    raw = biased_bits(100_000, 0.7, seed=1)
    out = von_neumann(raw)
    print("bit vao", len(raw), "ty le 1:", round(sum(raw) / len(raw), 3), "H_min uoc luong:", round(mcv_min_entropy(raw), 3))
    print("bit ra ", len(out), "ty le 1:", round(sum(out) / len(out), 3), "H_min uoc luong:", round(mcv_min_entropy(out), 3))
    h = 0.5
    print("H = 0.5: RCT cutoff", rct_cutoff(h), "APT cutoff", apt_cutoff(h))
    print("nguon tot dat RCT/APT:", repetition_count_test(raw, rct_cutoff(h)), adaptive_proportion_test(raw, apt_cutoff(h)))
    stuck = raw[:5000] + [1] * 60 + raw[5000:20000]
    print("nguon ket 60 bit 1 dat RCT:", repetition_count_test(stuck, rct_cutoff(h)))
    drift = biased_bits(20_000, 0.95, seed=2)
    print("nguon troi ve p = 0.95 dat APT:", adaptive_proportion_test(drift, apt_cutoff(h)))
