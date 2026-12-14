"""Thuỷ vân trải phổ (spread-spectrum watermarking) trên ảnh xám, kiểu Cox và cộng sự (1997), bản đơn giản.

Nhúng: y_i = x_i + alpha * w_i với w_i thuộc {-1, +1} sinh từ khoá.
Phát hiện: thống kê z = sum((y_i - mean(y)) * w_i) / (std(y) * sqrt(n)).
Không có thuỷ vân (hoặc sai khoá): z xấp xỉ phân phối chuẩn tắc. Có thuỷ vân: z xấp xỉ alpha * sqrt(n) / std(y).
"""
from __future__ import annotations

import math
import random

from lab01_stego_lsb import cover_image, psnr


def pattern(key: int, n: int) -> list[int]:
    rng = random.Random(key)
    return [rng.choice((-1, 1)) for _ in range(n)]


def embed(cover: list[int], key: int, alpha: float) -> list[int]:
    w = pattern(key, len(cover))
    return [min(255, max(0, round(x + alpha * wi))) for x, wi in zip(cover, w)]


def detect(img: list[float], key: int) -> float:
    n = len(img)
    w = pattern(key, n)
    m = sum(img) / n
    sd = math.sqrt(sum((v - m) ** 2 for v in img) / n)
    return sum((v - m) * wi for v, wi in zip(img, w)) / (sd * math.sqrt(n))


def highpass(img: list[float], width: int = 64) -> list[float]:
    """Trừ trung bình 4 điểm lân cận: bỏ phần nền trơn của ảnh, giữ phần dao động nhanh (gồm cả thuỷ vân)."""
    h = len(img) // width
    out = []
    for r in range(h):
        for c in range(width):
            nb = [img[rr * width + cc] for rr, cc in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1))
                  if 0 <= rr < h and 0 <= cc < width]
            out.append(img[r * width + c] - sum(nb) / len(nb))
    return out


def add_noise(img: list[int], sigma: float, seed: int = 0) -> list[int]:
    rng = random.Random(seed)
    return [min(255, max(0, round(v + rng.gauss(0, sigma)))) for v in img]


def quantize(img: list[int], step: int) -> list[int]:
    """Làm thô giá trị điểm ảnh (giống mất thông tin khi nén mạnh)."""
    return [min(255, step * round(v / step)) for v in img]


def lsb_reset(img: list[int]) -> list[int]:
    """Xoá mọi bit thấp nhất: đủ để huỷ một thông điệp giấu kiểu LSB."""
    return [v & ~1 for v in img]


if __name__ == "__main__":
    x = cover_image()
    y = embed(x, key=2026, alpha=3)
    print("PSNR", round(psnr(x, y), 1))
    print("z dung khoa", round(detect(y, 2026), 1), "| z sai khoa", round(detect(y, 7), 2), "| z anh goc", round(detect(x, 2026), 2))
    print("sau nhieu sigma=10", round(detect(add_noise(y, 10), 2026), 1))
    print("sau luong tu buoc 8", round(detect(quantize(y, 8), 2026), 1))
    y2 = embed(x, key=2026, alpha=2)
    print("alpha=2: z thuong", round(detect(y2, 2026), 1), "| z sau loc", round(detect(highpass(y2), 2026), 1),
          "| loc + nhieu", round(detect(highpass(add_noise(y2, 10)), 2026), 1))
