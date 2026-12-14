import math
import random
from fractions import Fraction

from lab02_entropy_otp import (MESSAGES, ENGLISH_FREQ, all_letter_keys, conditional_entropy, crib_drag, entropy,
                               frequency_attack, key_accuracy, min_entropy, mutual_information, otp_encrypt,
                               redundancy, secrecy_gap, shift_break_success, shift_word, space_attack, unicity_distance, vigenere_otp)


def test_entropy_basics():
    assert entropy([0.5, 0.5]) == 1
    assert abs(entropy([1 / 26] * 26) - math.log2(26)) < 1e-12
    assert abs(entropy([0.5, 0.25, 0.25]) - 1.5) < 1e-12
    assert min_entropy([0.5, 0.25, 0.25]) == 1
    assert 4.1 < entropy(ENGLISH_FREQ.values()) < 4.25


def test_conditional_and_mutual_information():
    # X là một bit đều, Y = X XOR K với K đều và độc lập: I(X;Y) = 0
    joint = {(x, x ^ k): 0.25 for x in (0, 1) for k in (0, 1)}
    assert abs(mutual_information(joint)) < 1e-12
    assert abs(conditional_entropy(joint) - 1) < 1e-12
    # Y = X: I(X;Y) = H(X) = 1
    assert abs(mutual_information({(0, 0): 0.5, (1, 1): 0.5}) - 1) < 1e-12


def test_perfect_secrecy_otp_but_not_shift():
    prior = {"HI": Fraction(1, 2), "NO": Fraction(1, 4), "OK": Fraction(1, 4)}
    assert secrecy_gap(prior, all_letter_keys(2), vigenere_otp) == 0
    assert secrecy_gap(prior, list(range(26)), shift_word) == Fraction(3, 4)
    # một chữ cái: mã dịch chuyển là one-time pad, nên hoàn hảo
    prior1 = {"A": Fraction(1, 3), "E": Fraction(2, 3)}
    assert secrecy_gap(prior1, list(range(26)), shift_word) == 0


def test_otp_key_too_short_rejected():
    try:
        otp_encrypt(b"ab", b"abc")
    except ValueError:
        return
    raise AssertionError


def test_two_time_pad_attacks():
    rnd = random.Random(5)
    key = bytes(rnd.randrange(256) for _ in range(64))
    cts = [otp_encrypt(key, m) for m in MESSAGES]
    assert key_accuracy(frequency_attack(cts), key) > 0.9
    assert key_accuracy(space_attack(cts), key) > 0.6
    hits = crib_drag(cts[0], cts[1], b" the ")
    assert (15, b" book") in hits


def test_unicity_distance_substitution():
    n0 = unicity_distance(math.log2(math.factorial(26)), redundancy(1.5))
    assert 27 < n0 < 28


def test_shift_break_needs_more_than_unicity_distance():
    rates = [shift_break_success(n, trials=600) for n in (2, 10, 30)]
    assert rates[0] < 0.4 < rates[1] < rates[2]
    assert rates[2] > 0.95


def test_short_key_adversary_matches_bound():
    from lab02_entropy_otp import short_key_adversary_win
    # 1 - |K| / (2 |M|); khoá dài bằng thông điệp là one-time pad nên chỉ thắng 1/2
    assert short_key_adversary_win(4, 4) == Fraction(1, 2)
    assert short_key_adversary_win(4, 3) == Fraction(3, 4)
    assert short_key_adversary_win(4, 2) == Fraction(7, 8)
    assert short_key_adversary_win(4, 1) == Fraction(15, 16)
