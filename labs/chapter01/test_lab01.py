import random

import sympy

from english import IC_ENGLISH, IC_RANDOM, SAMPLE_TEXT, clean, index_of_coincidence
from lab01_caesar_freq import (accuracy, break_shift, frequency_guess, hill_climb, random_key,
                               shift_decrypt, shift_encrypt, subst_decrypt, subst_encrypt)
from lab01_hill_kpa import det2, hill_decrypt, hill_encrypt, inv2_mod, recover_key as hill_recover
from lab01_vigenere_kasiski import (guess_key_length, kasiski_candidates, mean_ic, recover_key,
                                    vigenere_decrypt, vigenere_encrypt)

PLAIN = clean(SAMPLE_TEXT)


def test_shift_roundtrip_and_caesar():
    assert shift_encrypt("HELLO", 3) == "KHOOR"
    assert shift_decrypt("WKLVLVDVHFUHW", 3) == "THISISASECRET"


def test_break_shift_all_keys():
    for k in range(26):
        assert break_shift(shift_encrypt(PLAIN, k))[0] == k


def test_substitution_frequency_then_hill_climb():
    rng = random.Random(1)
    key = random_key(rng)
    c = subst_encrypt(PLAIN, key)
    assert subst_decrypt(c, key) == PLAIN
    g = frequency_guess(c)
    assert accuracy(subst_decrypt(c, g), PLAIN) < 0.5          # xếp hạng tần suất thôi là chưa đủ
    assert g[ord("E") - 65] == key[ord("E") - 65]              # nhưng E (chữ hay gặp nhất) đã đúng
    k = hill_climb(c, g, rng)
    assert accuracy(subst_decrypt(c, k), PLAIN) > 0.9


def test_index_of_coincidence_values():
    assert abs(IC_ENGLISH - 0.0655) < 0.0005
    assert abs(IC_RANDOM - 0.0385) < 0.0001
    assert index_of_coincidence(PLAIN) > 0.06


def test_vigenere_break():
    for key in ("LEMON", "CRYPTO", "KEY"):
        c = vigenere_encrypt(PLAIN, key)
        assert vigenere_decrypt(c, key) == PLAIN
        assert len(key) in [L for _, L in kasiski_candidates(c)[:3]]  # ước của độ dài khoá cũng được đếm nhiều
        assert mean_ic(c, len(key)) > 0.06 and mean_ic(c, 1) < 0.052
        L = guess_key_length(c)
        assert L == len(key)
        assert recover_key(c, L) == key


def test_hill_matches_sympy_and_kpa():
    K = [[3, 3], [2, 5]]
    assert det2(K) == 9
    assert inv2_mod(K) == [list(r) for r in sympy.Matrix(K).inv_mod(26).tolist()]
    assert hill_encrypt("HELP", K) == "HIAT"
    assert hill_decrypt("HIAT", K) == "HELP"
    known = "ATTACKATDAWN"
    assert hill_recover(known, hill_encrypt(known, K)) == K


def test_hill_rejects_singular():
    try:
        inv2_mod([[2, 4], [1, 3]])  # det = 2, không khả nghịch modulo 26
    except ValueError:
        return
    raise AssertionError("phải báo lỗi")
