"""Lab 01e: giấu tin vào bit thấp nhất (LSB) của ảnh xám và phát hiện bằng tấn công khi bình phương.

Ảnh "bìa" là ảnh tổng hợp 64x64 (gradient trơn cộng nhiễu nhỏ), sinh tất định từ hạt giống,
để lab không cần tệp ảnh. Chỉ dùng thư viện chuẩn.
Chạy: python3 lab01_stego_lsb.py
"""
from __future__ import annotations

import math
import random


def cover_image(w: int = 64, h: int = 64, seed: int = 7) -> list[int]:
    """Ảnh xám 8 bit: gradient chéo trơn + nhiễu nhỏ, rồi kéo giãn độ tương phản (nhân 1,37).

    Phép kéo giãn làm histogram có dạng "răng lược" (một số giá trị không bao giờ xuất hiện),
    giống ảnh chụp đã qua chỉnh sửa; nhờ vậy các cặp giá trị (2k, 2k+1) có số lượng rất lệch nhau.
    """
    rng = random.Random(seed)
    px = []
    for y in range(h):
        for x in range(w):
            u = 40 + 1.1 * x + 0.7 * y + 14 * math.sin(x / 9) * math.cos(y / 11) + rng.gauss(0, 2.0)
            v = round(round(u) * 1.37)
            px.append(max(0, min(255, int(v))))
    return px


def bits_of(data: bytes) -> list[int]:
    return [(byte >> (7 - i)) & 1 for byte in data for i in range(8)]


def bytes_of(bits: list[int]) -> bytes:
    return bytes(sum(b << (7 - i) for i, b in enumerate(bits[k:k + 8])) for k in range(0, len(bits) - 7, 8))


def embed_lsb(pixels: list[int], message_bits: list[int]) -> list[int]:
    """Thay bit thấp nhất của các điểm ảnh đầu tiên bằng các bit tin."""
    if len(message_bits) > len(pixels):
        raise ValueError("tin dài hơn sức chứa (1 bit mỗi điểm ảnh)")
    out = pixels[:]
    for i, b in enumerate(message_bits):
        out[i] = (out[i] & ~1) | b
    return out


def extract_lsb(pixels: list[int], n_bits: int) -> list[int]:
    return [p & 1 for p in pixels[:n_bits]]


def psnr(a: list[int], b: list[int]) -> float:
    mse = sum((x - y) ** 2 for x, y in zip(a, b)) / len(a)
    return float("inf") if mse == 0 else 10 * math.log10(255**2 / mse)


def pair_chi_square(pixels: list[int]) -> tuple[float, int]:
    """Thống kê Westfeld–Pfitzmann: so số điểm ảnh có giá trị 2k và 2k+1 với trung bình của chúng.

    Ảnh đã giấu tin ngẫu nhiên vào mọi LSB có h[2k] gần bằng h[2k+1], nên thống kê nhỏ bất thường.
    Trả về (chi bình phương, số bậc tự do).
    """
    h = [0] * 256
    for p in pixels:
        h[p] += 1
    chi, dof = 0.0, 0
    for k in range(128):
        e = (h[2 * k] + h[2 * k + 1]) / 2
        if e >= 5:
            chi += (h[2 * k] - e) ** 2 / e
            dof += 1
    return chi, dof


def random_bits(n: int, seed: int) -> list[int]:
    rng = random.Random(seed)
    return [rng.randrange(2) for _ in range(n)]


def main() -> None:
    cover = cover_image()
    secret = b"Gap nhau o cong sau luc 7 gio."
    stego = embed_lsb(cover, bits_of(secret))
    print("Tin lấy ra:", bytes_of(extract_lsb(stego, 8 * len(secret))).decode())
    full = embed_lsb(cover, random_bits(len(cover), 1))  # giấu kín 100% (ví dụ tin đã mã hoá)
    print(f"PSNR khi giấu 100%: {psnr(cover, full):.1f} dB")
    for name, img in (("ảnh bìa", cover), ("giấu 100%", full)):
        chi, dof = pair_chi_square(img)
        print(f"{name:10}: chi^2 = {chi:7.1f} với {dof} bậc tự do (tỷ số {chi / dof:.2f})")


if __name__ == "__main__":
    main()
