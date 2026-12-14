"""Chương 02: entropy, bí mật hoàn hảo, one-time pad và two-time pad, khoảng duy nhất.

Chạy: python3 lab02_entropy_otp.py
"""
from __future__ import annotations

import math
import os
import sys
from collections import Counter
from fractions import Fraction
from itertools import product
from typing import Callable, Hashable, Iterable

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "chapter01"))
from english import ENGLISH_FREQ, SAMPLE_TEXT, clean  # noqa: E402


# ---------- Entropy ----------

def entropy(probs: Iterable[float]) -> float:
    """H(X) = -sum p log2 p (bit), bỏ qua các p = 0. Tự chuẩn hoá nếu tổng khác 1 (ví dụ bảng phần trăm)."""
    ps = [float(p) for p in probs]
    s = sum(ps)
    return -sum(p / s * math.log2(p / s) for p in ps if p > 0)


def min_entropy(probs: Iterable[float]) -> float:
    return -math.log2(max(float(p) for p in probs))


def joint_to_marginals(joint: dict[tuple, float]) -> tuple[dict, dict]:
    px: dict = {}
    py: dict = {}
    for (x, y), p in joint.items():
        px[x] = px.get(x, 0) + p
        py[y] = py.get(y, 0) + p
    return px, py


def conditional_entropy(joint: dict[tuple, float]) -> float:
    """H(X | Y) = H(X, Y) - H(Y)."""
    _, py = joint_to_marginals(joint)
    return entropy(joint.values()) - entropy(py.values())


def mutual_information(joint: dict[tuple, float]) -> float:
    px, py = joint_to_marginals(joint)
    return entropy(px.values()) + entropy(py.values()) - entropy(joint.values())


def empirical_letter_entropy(text: str) -> float:
    c = Counter(clean(text))
    n = sum(c.values())
    return entropy(v / n for v in c.values())


# ---------- Bí mật hoàn hảo ----------

def joint_message_ciphertext(prior: dict[Hashable, Fraction], keys: list, enc: Callable) -> dict[tuple, Fraction]:
    """Phân phối đồng thời Pr[M = m, C = c] khi khoá đều trên keys."""
    joint: dict[tuple, Fraction] = {}
    pk = Fraction(1, len(keys))
    for m, pm in prior.items():
        for k in keys:
            c = enc(k, m)
            joint[(m, c)] = joint.get((m, c), Fraction(0)) + pm * pk
    return joint


def secrecy_gap(prior: dict[Hashable, Fraction], keys: list, enc: Callable) -> Fraction:
    """max over (m, c) của |Pr[M = m | C = c] - Pr[M = m]|. Bằng 0 khi và chỉ khi bí mật hoàn hảo."""
    joint = joint_message_ciphertext(prior, keys, enc)
    pc: dict = {}
    for (_, c), p in joint.items():
        pc[c] = pc.get(c, 0) + p
    return max(abs(joint.get((m, c), Fraction(0)) / pc[c] - prior[m]) for m in prior for c in pc)


def shift_word(k: int, m: str) -> str:
    """Mã dịch chuyển: một khoá cho mọi chữ."""
    return "".join(chr((ord(ch) - 65 + k) % 26 + 65) for ch in m)


def vigenere_otp(k: tuple, m: str) -> str:
    """One-time pad trên chữ cái: mỗi chữ một khoá dịch riêng."""
    return "".join(chr((ord(ch) - 65 + ki) % 26 + 65) for ch, ki in zip(m, k))


def all_letter_keys(n: int) -> list[tuple]:
    return list(product(range(26), repeat=n))


# ---------- One-time pad trên byte và two-time pad ----------

def xor(a: bytes, b: bytes) -> bytes:
    return bytes(x ^ y for x, y in zip(a, b))


def otp_encrypt(key: bytes, msg: bytes) -> bytes:
    if len(key) < len(msg):
        raise ValueError("khoá OTP phải dài ít nhất bằng thông điệp")
    return xor(key, msg)


MESSAGES = [
    b"we will meet at the north gate when the bell rings twice",
    b"the shipment of books arrives on friday morning by train",
    b"please bring the blue folder and the signed contract too",
    b"the password for the archive room was changed last week",
    b"our team finished the report and sent it to the manager",
    b"do not use the old radio channel after six in the evening",
    b"the weather report says heavy rain will reach the coast",
    b"keep a copy of every letter in the locked drawer at home",
    b"the meeting with the bank has been moved to next tuesday",
    b"remember to water the plants and feed the cat each night",
]


def space_attack(ciphertexts: list[bytes]) -> bytes:
    """Khôi phục khoá dùng lại bằng mẹo dấu cách.

    Với chữ thường a-z, (dấu cách XOR chữ) cho chữ hoa tương ứng, nằm trong A-Z; hai chữ thường XOR nhau
    cho giá trị nhỏ hơn 32. Tại mỗi vị trí, bản mã nào XOR với nhiều bản mã khác ra chữ cái nhất thì
    nhiều khả năng mang dấu cách ở đó; khoá tại vị trí đó là byte_mã XOR 0x20.
    """
    n = min(len(c) for c in ciphertexts)
    key = bytearray(n)
    for i in range(n):
        best, best_score = 0, -1
        for a in ciphertexts:
            score = sum(1 for b in ciphertexts if b is not a and chr(a[i] ^ b[i]).isalpha())
            if score > best_score:
                best, best_score = a[i] ^ 0x20, score
        key[i] = best
    return bytes(key)


def _char_logp() -> list[float]:
    """Log xác suất mỗi byte trong văn bản tiếng Anh viết thường: dấu cách khoảng 18%, chữ cái theo bảng tần suất."""
    total = sum(ENGLISH_FREQ.values())
    table = [math.log(1e-6)] * 256
    table[32] = math.log(0.18)
    for ch, f in ENGLISH_FREQ.items():
        table[ord(ch.lower())] = math.log(0.82 * f / total)
    return table


_LOGP = _char_logp()


def frequency_attack(ciphertexts: list[bytes]) -> bytes:
    """Tại mỗi vị trí, thử cả 256 byte khoá, chọn byte làm cột giải mã giống tiếng Anh nhất."""
    n = min(len(c) for c in ciphertexts)
    key = bytearray(n)
    for i in range(n):
        col = [c[i] for c in ciphertexts]
        key[i] = max(range(256), key=lambda k: sum(_LOGP[b ^ k] for b in col))
    return bytes(key)


def key_accuracy(guess: bytes, key: bytes) -> float:
    return sum(a == b for a, b in zip(guess, key)) / len(guess)


def crib_drag(c1: bytes, c2: bytes, crib: bytes) -> list[tuple[int, bytes]]:
    """Trượt crib dọc c1 XOR c2; trả về các vị trí cho ra đoạn chỉ gồm chữ thường và dấu cách."""
    x = xor(c1, c2)
    out = []
    for i in range(len(x) - len(crib) + 1):
        frag = xor(x[i:i + len(crib)], crib)
        if all(ch == 32 or 97 <= ch <= 122 for ch in frag):
            out.append((i, frag))
    return out


# ---------- Khoảng duy nhất ----------

def shift_break_success(n: int, trials: int = 2000, seed: int = 1) -> float:
    """Tỷ lệ phá đúng khoá mã dịch chuyển bằng khi bình phương với bản mã dài n chữ (đoạn ngẫu nhiên của văn mẫu)."""
    from english import TRAIN_TEXT
    from lab01_caesar_freq import break_shift, shift_encrypt
    text = clean(SAMPLE_TEXT) + clean(TRAIN_TEXT)
    rnd = __import__("random").Random(seed)
    ok = 0
    for _ in range(trials):
        i = rnd.randrange(len(text) - n)
        k = rnd.randrange(26)
        ok += break_shift(shift_encrypt(text[i:i + n], k))[0] == k
    return ok / trials

def unicity_distance(key_entropy_bits: float, redundancy_bits_per_letter: float) -> float:
    """n_0 = H(K) / D."""
    return key_entropy_bits / redundancy_bits_per_letter


def redundancy(rate_bits_per_letter: float, alphabet: int = 26) -> float:
    return math.log2(alphabet) - rate_bits_per_letter


# ---------- Khoá ngắn hơn thông điệp ----------

def toy_mask(k: int, n_msg_bits: int, n_key_bits: int) -> int:
    """Mở rộng khoá n_key_bits thành mặt nạ n_msg_bits: dịch trái và thêm bit chẵn lẻ của k vào các bit thấp.

    Khi n_key_bits = n_msg_bits, mặt nạ chính là k (one-time pad).
    """
    if not 1 <= n_key_bits <= n_msg_bits:
        raise ValueError("cần 1 <= n_key_bits <= n_msg_bits")
    pad = n_msg_bits - n_key_bits
    parity = bin(k).count("1") & 1
    return (k << pad) | (((1 << pad) - 1) if parity else 0)


def toy_enc(k: int, m: int, n_msg_bits: int = 4, n_key_bits: int = 3) -> int:
    return m ^ toy_mask(k, n_msg_bits, n_key_bits)


def short_key_adversary_win(n_msg_bits: int = 4, n_key_bits: int = 3) -> Fraction:
    """Xác suất thắng chính xác của kẻ tấn công trong chứng minh Mệnh đề 1 (Bài 02.04), với hệ toy_enc.

    Kẻ tấn công chọn m0, m1 đều và độc lập; nhận c; trả 0 nếu m0 giải được từ c bằng một khoá nào đó, ngược lại trả 1.
    Với n_key_bits = n_msg_bits (one-time pad) kết quả là 1/2.
    """
    msgs = range(2 ** n_msg_bits)
    keys = range(2 ** n_key_bits)
    masks = {toy_mask(k, n_msg_bits, n_key_bits) for k in keys}
    win = Fraction(0)
    unit = Fraction(1, 2 * len(msgs) ** 2 * len(keys))
    for m0 in msgs:
        for m1 in msgs:
            for b, mb in ((0, m0), (1, m1)):
                for k in keys:
                    c = mb ^ toy_mask(k, n_msg_bits, n_key_bits)
                    guess = 0 if (c ^ m0) in masks else 1
                    win += unit * (guess == b)
    return win


if __name__ == "__main__":
    print("H(tieng Anh, don chu) theo bang tan suat:", round(entropy(ENGLISH_FREQ.values()), 3))
    print("H uoc luong tu SAMPLE_TEXT:", round(empirical_letter_entropy(SAMPLE_TEXT), 3))
    prior = {"HI": Fraction(1, 2), "NO": Fraction(1, 4), "OK": Fraction(1, 4)}
    print("gap shift 1 khoa:", secrecy_gap(prior, list(range(26)), shift_word))
    print("gap OTP chu cai:", secrecy_gap(prior, all_letter_keys(2), vigenere_otp))
    key = bytes((i * 151 + 7) % 256 for i in range(64))
    cts = [otp_encrypt(key, m) for m in MESSAGES]
    print("meo dau cach:", xor(space_attack(cts), cts[0]))
    print("tan suat    :", xor(frequency_attack(cts), cts[0]))
    print("n0 thay the don bang:", round(unicity_distance(math.log2(math.factorial(26)), redundancy(1.5)), 1))
    print("thang voi khoa 3 bit, thong diep 4 bit:", short_key_adversary_win())
