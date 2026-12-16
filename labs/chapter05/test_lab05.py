"""Unit tests for Chapter 05 block cipher labs."""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))

from lab05_aes_from_scratch import aes128_decrypt_block, aes128_encrypt_block
from lab05_diff_toy import difference_distribution_table, max_nontrivial_ddt, recover_last_round_key
from lab05_gf256 import aes_sbox_byte, gf_inv, gf_mul


def test_gf256_and_sbox():
    # FIPS 197 Section 4.2 examples
    assert gf_mul(0x57, 0x83) == 0xC1
    assert gf_mul(0x57, 0x13) == 0xFE
    # Multiplicative inverse for all nonzero elements
    for a in range(1, 256):
        assert gf_mul(a, gf_inv(a)) == 1
    assert gf_inv(0x53) == 0xCA
    # FIPS 197 S-box spot checks
    assert aes_sbox_byte(0x00) == 0x63
    assert aes_sbox_byte(0x53) == 0xED
    assert aes_sbox_byte(0xFF) == 0x16


def test_aes128_fips197_vectors():
    # FIPS 197 Appendix B
    key_b = bytes.fromhex("2b7e151628aed2a6abf7158809cf4f3c")
    pt_b = bytes.fromhex("3243f6a8885a308d313198a2e0370734")
    ct_b = bytes.fromhex("3925841d02dc09fbdc118597196a0b32")
    assert aes128_encrypt_block(key_b, pt_b) == ct_b
    assert aes128_decrypt_block(key_b, ct_b) == pt_b

    # FIPS 197 Appendix C.1
    key_c = bytes.fromhex("000102030405060708090a0b0c0d0e0f")
    pt_c = bytes.fromhex("00112233445566778899aabbccddeeff")
    ct_c = bytes.fromhex("69c4e0d86a7b0430d8cdb78070b4c55a")
    assert aes128_encrypt_block(key_c, pt_c) == ct_c
    assert aes128_decrypt_block(key_c, ct_c) == pt_c


def test_toy_differential_cryptanalysis():
    ddt = difference_distribution_table()
    assert ddt[0xB][0x2] == 8  # Probability 8/16 = 0.5
    assert ddt[0x4][0x6] == 6  # Probability 6/16 = 0.375
    max_cnt, _, _ = max_nontrivial_ddt()
    assert max_cnt == 8
    best_k2, counts = recover_last_round_key(k0=0x3, k1=0xA, k2=0xD)
    assert best_k2 == 0xD
    assert counts[0xD] == 14
    assert all(counts[k] < 14 for k in range(16) if k != 0xD)


if __name__ == "__main__":
    test_gf256_and_sbox()
    test_aes128_fips197_vectors()
    test_toy_differential_cryptanalysis()
    print("All Chapter 05 lab tests passed!")
