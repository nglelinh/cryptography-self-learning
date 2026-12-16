"""Unit tests for Chapter 04 stream cipher labs."""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))

from lab04_chacha20 import chacha20_block, chacha20_encrypt, crib_drag, quarter_round
from lab04_lfsr_bm import berlekamp_massey, lfsr_generate, lfsr_period, predict_lfsr
from lab04_rc4_bias import measure_second_byte_bias, rc4_encrypt, rc4_keystream


def test_lfsr_maximal_period_and_berlekamp_massey():
    # Primitive polynomial 1 + D^3 + D^4 over GF(2) => period 2^4 - 1 = 15
    taps = [3, 4]
    init = [1, 0, 0, 1]
    assert lfsr_period(taps, init) == 15
    bits = lfsr_generate(taps, init, 30)
    L, C = berlekamp_massey(bits[:8])
    assert L == 4
    assert C == [1, 0, 0, 1, 1]
    assert predict_lfsr(bits[:8], 22) == bits[8:]


def test_rc4_rfc6229_vector_and_bias():
    # RFC 6229 Section 2: 128-bit key 0102030405060708090a0b0c0d0e0f10
    key = bytes.fromhex("0102030405060708090a0b0c0d0e0f10")
    ks = rc4_keystream(key, 16)
    assert ks.hex() == "9ac7cc9a609d1ef7b2932899cde41b97"
    msg = b"Stream cipher lab!"
    ct = rc4_encrypt(key, msg)
    assert rc4_encrypt(key, ct) == msg

    # Mantin-Shamir second-byte bias: Pr[Z_2 = 0] ~ 2/256 = 0.0078125
    zeros, rate = measure_second_byte_bias(trials=12_000, seed=2026)
    assert rate > 0.0060, f"Expected bias near 0.0078, got {rate}"


def test_chacha20_rfc8439_vectors():
    # RFC 8439 Section 2.1.1 Quarter Round test vector
    assert quarter_round(0x11111111, 0x01020304, 0x9B8D6F43, 0x01234567) == (
        0xEA2A92F4,
        0xCB1CF8CE,
        0x4581472E,
        0x5881C4BB,
    )

    # RFC 8439 Section 2.3.2 Block function test vector
    key = bytes(range(32))
    nonce = bytes.fromhex("000000090000004a00000000")
    block = chacha20_block(key, 1, nonce)
    expected_block = bytes.fromhex(
        "10f1e7e4d13b5915500fdd1fa32071c4"
        "c7d1f4c733c068030422aa9ac3d46c4e"
        "d2826446079faa0914c2d705d98b02a2"
        "b5129cd1de164eb9cbd083e8a2503c4e"
    )
    assert block == expected_block

    # RFC 8439 Section 2.4.2 Encryption test vector
    nonce2 = bytes.fromhex("000000000000004a00000000")
    pt = (
        b"Ladies and Gentlemen of the class of '99: "
        b"If I could offer you only one tip for the future, sunscreen would be it."
    )
    ct = chacha20_encrypt(key, 1, nonce2, pt)
    expected_ct = bytes.fromhex(
        "6e2e359a2568f98041ba0728dd0d6981"
        "e97e7aec1d4360c20a27afccfd9fae0b"
        "f91b65c5524733ab8f593dabcd62b357"
        "1639d624e65152ab8f530c359f0861d8"
        "07ca0dbf500d6a6156a38e088a22b65e"
        "52bc514d16ccf806818ce91ab7793736"
        "5af90bbf74a35be6b40b8eedf2785e42"
        "874d"
    )
    assert ct == expected_ct
    assert chacha20_encrypt(key, 1, nonce2, ct) == pt


def test_two_time_pad_crib_drag():
    key = bytes(range(32))
    nonce = bytes.fromhex("000000000000004a00000000")
    m1 = b"Attack at dawn near the bridge!"
    m2 = b"Secret meeting at nine tonight."
    c1 = chacha20_encrypt(key, 1, nonce, m1)
    c2 = chacha20_encrypt(key, 1, nonce, m2)
    hits = dict(crib_drag(c1, c2, b"meeting"))
    assert hits[7] == b"at dawn"


if __name__ == "__main__":
    test_lfsr_maximal_period_and_berlekamp_massey()
    test_rc4_rfc6229_vector_and_bias()
    test_chacha20_rfc8439_vectors()
    test_two_time_pad_crib_drag()
    print("All Chapter 04 lab tests passed!")
