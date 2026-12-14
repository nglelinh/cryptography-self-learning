"""Lab 01b: Vigenère, chỉ số trùng hợp và phương pháp Kasiski.

Chạy: python3 lab01_vigenere_kasiski.py
"""
from __future__ import annotations

from collections import Counter
from math import gcd

from english import ALPHABET, SAMPLE_TEXT, chi_squared, clean, index_of_coincidence


def vigenere_encrypt(text: str, key: str) -> str:
    return "".join(ALPHABET[(ALPHABET.index(ch) + ALPHABET.index(key[i % len(key)])) % 26] for i, ch in enumerate(text))


def vigenere_decrypt(text: str, key: str) -> str:
    return "".join(ALPHABET[(ALPHABET.index(ch) - ALPHABET.index(key[i % len(key)])) % 26] for i, ch in enumerate(text))


def kasiski_distances(ciphertext: str, n: int = 3) -> list[int]:
    """Khoảng cách giữa các lần xuất hiện của mỗi đoạn n chữ lặp lại."""
    pos: dict[str, list[int]] = {}
    for i in range(len(ciphertext) - n + 1):
        pos.setdefault(ciphertext[i:i + n], []).append(i)
    return [b - a for p in pos.values() if len(p) > 1 for a, b in zip(p, p[1:])]


def kasiski_candidates(ciphertext: str, max_len: int = 20) -> list[tuple[int, int]]:
    """Đếm xem mỗi độ dài L chia hết bao nhiêu khoảng cách; độ dài khoá thật (và bội của nó) đứng đầu."""
    d = kasiski_distances(ciphertext)
    return sorted(((sum(1 for x in d if x % L == 0), L) for L in range(2, max_len + 1)), reverse=True)


def columns(text: str, L: int) -> list[str]:
    return [text[i::L] for i in range(L)]


def mean_ic(text: str, L: int) -> float:
    return sum(index_of_coincidence(col) for col in columns(text, L)) / L


def guess_key_length(ciphertext: str, max_len: int = 20, threshold: float = 0.058) -> int:
    """Độ dài nhỏ nhất mà IC trung bình của các cột gần IC tiếng Anh (0,0655) thay vì 1/26."""
    for L in range(1, max_len + 1):
        if mean_ic(ciphertext, L) > threshold:
            return L
    return max(range(1, max_len + 1), key=lambda L: mean_ic(ciphertext, L))


def recover_key(ciphertext: str, L: int) -> str:
    """Mỗi cột là một mã dịch chuyển: chọn phép dịch có chi bình phương nhỏ nhất."""
    key = ""
    for col in columns(ciphertext, L):
        k = min(range(26), key=lambda s: chi_squared("".join(ALPHABET[(ALPHABET.index(ch) - s) % 26] for ch in col)))
        key += ALPHABET[k]
    return key


def main() -> None:
    plain = clean(SAMPLE_TEXT)
    key = "LEMON"
    c = vigenere_encrypt(plain, key)
    print("IC bản rõ", round(index_of_coincidence(plain), 4), "| IC bản mã", round(index_of_coincidence(c), 4))
    print("Kasiski (số khoảng cách chia hết, L):", kasiski_candidates(c)[:5])
    for L in range(1, 11):
        print(f"  L = {L:2d}: IC trung bình các cột = {mean_ic(c, L):.4f}")
    L = guess_key_length(c)
    k = recover_key(c, L)
    print("Độ dài khoá", L, "| khoá", k, "| giải mã đúng:", vigenere_decrypt(c, k) == plain)


if __name__ == "__main__":
    main()
