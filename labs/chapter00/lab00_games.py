"""Lab 00: trò chơi không phân biệt được (IND) và lợi thế của kẻ tấn công.

Mô phỏng trò chơi nghe lén (EAV) và trò chơi tấn công chọn bản rõ (CPA) cho vài hệ mã đồ chơi,
rồi ước lượng lợi thế của kẻ tấn công bằng Monte Carlo.

    Adv = | Pr[b' = 1 | b = 1] - Pr[b' = 1 | b = 0] | = | 2 Pr[b' = b] - 1 |

Chỉ dùng thư viện chuẩn. Mã chỉ để học, không dùng cho hệ thống thật.
"""
from __future__ import annotations

import random
import string
from dataclasses import dataclass
from typing import Callable, Optional

ALPHABET = string.ascii_uppercase


# ---------------------------------------------------------------------------
# Hệ mã đồ chơi: mỗi hệ có gen(rng) -> key, enc(key, m, rng) -> c, dec(key, c) -> m
# ---------------------------------------------------------------------------
@dataclass
class Scheme:
    name: str
    gen: Callable[[random.Random], object]
    enc: Callable[[object, str, random.Random], object]
    dec: Callable[[object, object], str]


def shift(text: str, k: int) -> str:
    return "".join(ALPHABET[(ALPHABET.index(ch) + k) % 26] for ch in text)


def caesar_scheme() -> Scheme:
    """Mã dịch chuyển: một khoá k trong Z_26 dùng cho mọi chữ cái."""
    return Scheme(
        "shift",
        gen=lambda rng: rng.randrange(26),
        enc=lambda k, m, rng: shift(m, k),
        dec=lambda k, c: shift(c, -k),
    )


def otp_letters_scheme(length: int) -> Scheme:
    """One-time pad trên chữ cái: mỗi vị trí một khoá dịch riêng, độc lập, đều."""

    def enc(key, m, rng):
        return "".join(ALPHABET[(ALPHABET.index(ch) + k) % 26] for ch, k in zip(m, key))

    def dec(key, c):
        return "".join(ALPHABET[(ALPHABET.index(ch) - k) % 26] for ch, k in zip(c, key))

    return Scheme("otp", gen=lambda rng: [rng.randrange(26) for _ in range(length)], enc=enc, dec=dec)


def leaky_first_letter_scheme(length: int) -> Scheme:
    """OTP nhưng để lộ nguyên chữ cái đầu: ví dụ về hệ 'gần đúng' vẫn hỏng."""
    base = otp_letters_scheme(length)

    def enc(key, m, rng):
        return m[0] + base.enc(key, m, rng)[1:]

    def dec(key, c):
        return c[0] + base.dec(key, c)[1:]

    return Scheme("leaky", gen=base.gen, enc=enc, dec=dec)


def randomized_shift_scheme() -> Scheme:
    """Mỗi lần mã hoá chọn r ngẫu nhiên, gửi (r, dịch m đi k + r). Vẫn hỏng: hiệu giữa các chữ cái không đổi."""

    def enc(k, m, rng):
        r = rng.randrange(26)
        return (r, shift(m, k + r))

    def dec(k, c):
        r, body = c
        return shift(body, -(k + r))

    return Scheme("rshift", gen=lambda rng: rng.randrange(26), enc=enc, dec=dec)


# ---------------------------------------------------------------------------
# Kẻ tấn công: chọn (m0, m1) rồi đoán b' từ bản mã (và có thể hỏi oracle mã hoá)
# ---------------------------------------------------------------------------
@dataclass
class Adversary:
    name: str
    choose: Callable[[Optional[Callable[[str], object]]], tuple[str, str]]
    guess: Callable[[object, Optional[Callable[[str], object]]], int]


def letter_pattern(text: str) -> tuple[int, ...]:
    """Hiệu giữa các chữ cái liên tiếp (mod 26): bất biến với mọi phép dịch."""
    return tuple((ALPHABET.index(b) - ALPHABET.index(a)) % 26 for a, b in zip(text, text[1:]))


def body(c) -> str:
    return c[1] if isinstance(c, tuple) else c


def pattern_adversary() -> Adversary:
    """m0 = 'AA', m1 = 'AB'. Bản mã của m0 có hai chữ giống nhau, của m1 thì không."""
    return Adversary(
        "pattern",
        choose=lambda oracle: ("AA", "AB"),
        guess=lambda c, oracle: 0 if letter_pattern(body(c)) == letter_pattern("AA") else 1,
    )


def first_letter_adversary() -> Adversary:
    return Adversary(
        "first-letter",
        choose=lambda oracle: ("AZZ", "BZZ"),
        guess=lambda c, oracle: 0 if body(c)[0] == "A" else 1,
    )


def random_guess_adversary(rng: random.Random) -> Adversary:
    return Adversary("guess", choose=lambda oracle: ("AA", "AB"), guess=lambda c, oracle: rng.randrange(2))


def cpa_replay_adversary() -> Adversary:
    """Kẻ tấn công CPA cho hệ mã tất định: hỏi oracle Enc(m0) rồi so với bản mã thách đấu."""
    memo = {}

    def choose(oracle):
        memo["c0"] = oracle("HELLO")
        return ("HELLO", "WORLD")

    def guess(c, oracle):
        return 0 if c == memo["c0"] else 1

    return Adversary("cpa-replay", choose=choose, guess=guess)


# ---------------------------------------------------------------------------
# Trò chơi
# ---------------------------------------------------------------------------
def play_once(scheme: Scheme, adv: Adversary, b: int, rng: random.Random, cpa: bool = False) -> int:
    """Một ván: trả về b' của kẻ tấn công. Với cpa=True kẻ tấn công được hỏi oracle Enc_k."""
    key = scheme.gen(rng)
    oracle = (lambda m: scheme.enc(key, m, rng)) if cpa else None
    m0, m1 = adv.choose(oracle)
    if len(m0) != len(m1):
        raise ValueError("hai bản rõ phải cùng độ dài")
    c = scheme.enc(key, (m0, m1)[b], rng)
    return adv.guess(c, oracle)


def estimate_advantage(scheme: Scheme, adv: Adversary, trials: int = 4000, seed: int = 0, cpa: bool = False):
    """Trả về (Pr[b'=1 | b=0], Pr[b'=1 | b=1], lợi thế)."""
    rng = random.Random(seed)
    ones = [0, 0]
    for b in (0, 1):
        for _ in range(trials):
            ones[b] += play_once(scheme, adv, b, rng, cpa)
    p0, p1 = ones[0] / trials, ones[1] / trials
    return p0, p1, abs(p1 - p0)


def win_probability_to_advantage(p_win: float) -> float:
    """Khi b đều, |Pr[b'=1|b=1] - Pr[b'=1|b=0]| = |2 Pr[b'=b] - 1|."""
    return abs(2 * p_win - 1)


def brute_force_years(key_bits: int, keys_per_second: float) -> float:
    """Thời gian (năm) để thử hết 2^key_bits khoá."""
    return 2**key_bits / keys_per_second / (365.25 * 24 * 3600)


def main() -> None:
    rows = [
        (caesar_scheme(), pattern_adversary(), False),
        (randomized_shift_scheme(), pattern_adversary(), False),
        (otp_letters_scheme(2), pattern_adversary(), False),
        (leaky_first_letter_scheme(3), first_letter_adversary(), False),
        (otp_letters_scheme(5), cpa_replay_adversary(), True),
    ]
    for scheme, adv, cpa in rows:
        p0, p1, a = estimate_advantage(scheme, adv, cpa=cpa)
        mode = "CPA" if cpa else "EAV"
        print(f"{mode:3} {scheme.name:7} vs {adv.name:12}: Pr[1|b=0]={p0:.3f} Pr[1|b=1]={p1:.3f} Adv={a:.3f}")
    print(f"56 bit ở 1e12 khoá/giây: {brute_force_years(56, 1e12) * 365.25 * 24:.1f} giờ")
    print(f"128 bit ở 1e12 khoá/giây: {brute_force_years(128, 1e12):.2e} năm")


if __name__ == "__main__":
    main()
