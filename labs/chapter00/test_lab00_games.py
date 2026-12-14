import random

from lab00_games import (
    brute_force_years,
    caesar_scheme,
    cpa_replay_adversary,
    estimate_advantage,
    first_letter_adversary,
    leaky_first_letter_scheme,
    letter_pattern,
    otp_letters_scheme,
    pattern_adversary,
    random_guess_adversary,
    randomized_shift_scheme,
    win_probability_to_advantage,
)


def test_schemes_are_correct():
    rng = random.Random(1)
    for scheme in (caesar_scheme(), otp_letters_scheme(5), leaky_first_letter_scheme(5), randomized_shift_scheme()):
        for _ in range(50):
            k = scheme.gen(rng)
            m = "".join(rng.choice("ABCDEFGHIJKLMNOPQRSTUVWXYZ") for _ in range(5))
            assert scheme.dec(k, scheme.enc(k, m, rng)) == m


def test_shift_pattern_is_invariant():
    assert letter_pattern("HELLO") == letter_pattern("KHOOR")  # Caesar k = 3


def test_shift_cipher_is_broken_with_advantage_one():
    assert estimate_advantage(caesar_scheme(), pattern_adversary(), trials=500)[2] == 1.0
    assert estimate_advantage(randomized_shift_scheme(), pattern_adversary(), trials=500)[2] == 1.0


def test_leaky_scheme_is_broken():
    assert estimate_advantage(leaky_first_letter_scheme(3), first_letter_adversary(), trials=500)[2] == 1.0


def test_otp_advantage_is_small():
    # với OTP, Pr[b'=1|b=0] = Pr[b'=1|b=1] = 1/26 chính xác; Monte Carlo chỉ lệch do nhiễu mẫu
    p0, p1, adv = estimate_advantage(otp_letters_scheme(2), pattern_adversary(), trials=20000, seed=3)
    assert abs(p0 - (1 - 1 / 26)) < 0.01 and abs(p1 - (1 - 1 / 26)) < 0.01
    assert adv < 0.02


def test_random_guessing_has_no_advantage():
    rng = random.Random(7)
    assert estimate_advantage(caesar_scheme(), random_guess_adversary(rng), trials=20000)[2] < 0.03


def test_deterministic_scheme_fails_cpa():
    # OTP dùng lại một khoá cho cả oracle lẫn bản mã thách đấu là hệ tất định
    assert estimate_advantage(otp_letters_scheme(5), cpa_replay_adversary(), trials=500, cpa=True)[2] == 1.0


def test_advantage_formula():
    assert win_probability_to_advantage(0.5) == 0
    assert win_probability_to_advantage(0.75) == 0.5
    assert win_probability_to_advantage(0.0) == 1


def test_brute_force_numbers():
    assert 19 < brute_force_years(56, 1e12) * 365.25 * 24 < 21
    assert 1.0e19 < brute_force_years(128, 1e12) < 1.1e19
