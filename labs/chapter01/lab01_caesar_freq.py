"""Lab 01a: vét cạn mã dịch chuyển và phá mã thay thế đơn bảng bằng tần suất.

Chạy: python3 lab01_caesar_freq.py
Chỉ dùng thư viện chuẩn. Mã chỉ để học.
"""
from __future__ import annotations

import random

from english import ALPHABET, SAMPLE_TEXT, bigram_logprob, chi_squared, clean, counts, ENGLISH_FREQ


# ---------------------------------------------------------------- mã dịch chuyển
def shift_encrypt(text: str, k: int) -> str:
    return "".join(ALPHABET[(ALPHABET.index(ch) + k) % 26] for ch in text)


def shift_decrypt(text: str, k: int) -> str:
    return shift_encrypt(text, -k)


def break_shift(ciphertext: str) -> tuple[int, list[tuple[float, int]]]:
    """Thử cả 26 khoá, chọn khoá cho bản rõ có chi bình phương nhỏ nhất."""
    scores = sorted((chi_squared(shift_decrypt(ciphertext, k)), k) for k in range(26))
    return scores[0][1], scores


# ---------------------------------------------------------------- thay thế đơn bảng
def random_key(rng: random.Random) -> str:
    letters = list(ALPHABET)
    rng.shuffle(letters)
    return "".join(letters)  # key[i] = chữ mã của chữ rõ ALPHABET[i]


def subst_encrypt(text: str, key: str) -> str:
    return "".join(key[ALPHABET.index(ch)] for ch in text)


def subst_decrypt(text: str, key: str) -> str:
    inv = {c: p for p, c in zip(ALPHABET, key)}
    return "".join(inv[ch] for ch in text)


def frequency_guess(ciphertext: str) -> str:
    """Bước 1: ghép chữ mã hay gặp nhất với chữ rõ hay gặp nhất (xếp hạng tần suất)."""
    c = counts(ciphertext)
    cipher_rank = sorted(ALPHABET, key=lambda ch: -c[ALPHABET.index(ch)])
    plain_rank = sorted(ALPHABET, key=lambda ch: -ENGLISH_FREQ[ch])
    key = [""] * 26
    for p, ch in zip(plain_rank, cipher_rank):
        key[ALPHABET.index(p)] = ch
    return "".join(key)


def score(plain: str, table) -> float:
    return sum(table[ALPHABET.index(a)][ALPHABET.index(b)] for a, b in zip(plain, plain[1:]))


def _pair_counts(ciphertext: str) -> list[tuple[int, int, int]]:
    """Các cặp chữ mã liên tiếp (a, b) cùng số lần xuất hiện: tính điểm nhanh hơn giải mã cả đoạn."""
    from collections import Counter
    cnt = Counter(zip(ciphertext, ciphertext[1:]))
    return [(ALPHABET.index(a), ALPHABET.index(b), n) for (a, b), n in cnt.items()]


def _fast_score(pairs, inv: list[int], table) -> float:
    return sum(n * table[inv[a]][inv[b]] for a, b, n in pairs)


def hill_climb(ciphertext: str, start_key: str, rng: random.Random, iterations: int = 2500, restarts: int = 10):
    """Bước 2: đổi chỗ hai chữ trong khoá, giữ lại nếu bản rõ 'giống tiếng Anh' hơn (điểm bigram).

    Mỗi lần khởi động lại xuất phát từ khoá tốt nhất đã có, xáo nhẹ vài cặp để thoát cực đại địa phương.
    """
    table = bigram_logprob()
    pairs = _pair_counts(ciphertext)

    def inv_of(key):  # inv[chữ mã] = chữ rõ
        inv = [0] * 26
        for p, ch in enumerate(key):
            inv[ALPHABET.index(ch)] = p
        return inv

    best_key = list(start_key)
    best = _fast_score(pairs, inv_of(best_key), table)
    for r in range(restarts):
        # lần lẻ: xáo nhẹ khoá tốt nhất; lần chẵn: xuất phát lại từ khoá tần suất, xáo mạnh hơn
        key = best_key[:] if r % 2 else list(start_key)
        if r:
            for _ in range(3 if r % 2 else 8):
                i, j = rng.sample(range(26), 2)
                key[i], key[j] = key[j], key[i]
        inv = inv_of(key)
        cur = _fast_score(pairs, inv, table)
        for _ in range(iterations):
            i, j = rng.sample(range(26), 2)
            a, b = ALPHABET.index(key[i]), ALPHABET.index(key[j])
            inv[a], inv[b] = j, i
            s = _fast_score(pairs, inv, table)
            if s > cur:
                cur = s
                key[i], key[j] = key[j], key[i]
            else:
                inv[a], inv[b] = i, j
        if cur > best:
            best, best_key = cur, key[:]
    return "".join(best_key)


def accuracy(a: str, b: str) -> float:
    return sum(x == y for x, y in zip(a, b)) / len(a)


def main() -> None:
    plain = clean(SAMPLE_TEXT)
    c = shift_encrypt(plain, 11)
    k, scores = break_shift(c)
    print("Mã dịch chuyển: khoá tìm được", k, "| ba khoá tốt nhất", [(round(s, 1), kk) for s, kk in scores[:3]])

    rng = random.Random(1)
    key = random_key(rng)
    c = subst_encrypt(plain, key)
    g = frequency_guess(c)
    print(f"Thay thế: chỉ xếp hạng tần suất đúng {accuracy(subst_decrypt(c, g), plain):.0%} chữ của bản rõ")
    k2 = hill_climb(c, g, rng)
    print(f"Sau leo đồi bằng bigram: đúng {accuracy(subst_decrypt(c, k2), plain):.0%}")
    print(subst_decrypt(c, k2)[:120])


if __name__ == "__main__":
    main()
