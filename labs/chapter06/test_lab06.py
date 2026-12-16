"""Verification tests for Chapter 06 labs (NIST SP 800-38A & SP 800-38D vectors)."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))

from lab06_modes_ecb_cbc_ctr import (
    pkcs7_pad,
    pkcs7_unpad,
    aes128_ecb_encrypt,
    aes128_ecb_decrypt,
    aes128_cbc_encrypt,
    aes128_cbc_decrypt,
    aes128_ctr_crypt,
)
from lab06_padding_oracle import make_padding_oracle, attack_cbc_ciphertext
from lab06_gcm_ghash import aes128_gcm_encrypt, aes128_gcm_decrypt


def test_pkcs7_and_modes():
    key = bytes.fromhex("2b7e151628aed2a6abf7158809cf4f3c")
    iv = bytes.fromhex("000102030405060708090a0b0c0d0e0f")
    msg = b"Block ciphers need safe modes + authentication!"

    # ECB repeats identical 16-byte blocks
    rep = b"A" * 32
    ct_rep = aes128_ecb_encrypt(key, rep)
    assert ct_rep[:16] == ct_rep[16:32]
    assert aes128_ecb_decrypt(key, ct_rep) == rep

    # CBC hides identical blocks and round-trips
    ct_cbc = aes128_cbc_encrypt(key, iv, rep)
    assert ct_cbc[:16] != ct_cbc[16:32]
    assert aes128_cbc_decrypt(key, iv, ct_cbc) == rep

    # CTR round-trips arbitrary length
    nonce = bytes.fromhex("f0f1f2f3f4f5f6f7f8f9fafb")
    ct_ctr = aes128_ctr_crypt(key, nonce, msg)
    assert len(ct_ctr) == len(msg)
    assert aes128_ctr_crypt(key, nonce, ct_ctr) == msg


def test_padding_oracle():
    key = bytes.fromhex("00112233445566778899aabbccddeeff")
    iv = bytes.fromhex("a0a1a2a3a4a5a6a7a8a9aaabacadaeaf")
    secret = b"Secret cookie=admin;role=superuser"
    ct = aes128_cbc_encrypt(key, iv, secret)

    oracle = make_padding_oracle(key)
    recovered_padded = attack_cbc_ciphertext(oracle, iv, ct)
    assert pkcs7_unpad(recovered_padded, 16) == secret


def test_aes_gcm_nist_vector():
    # NIST SP 800-38D Test Case 4 (AES-128, 60-byte PT, 20-byte AAD)
    key = bytes.fromhex("feffe9928665731c6d6a8f9467308308")
    iv = bytes.fromhex("cafebabefacedbaddecaf888")
    pt = bytes.fromhex(
        "d9313225f88406e5a55909c5aff5269a"
        "86a7a9531534f7da2e4c303d8a318a72"
        "1c3c0c95956809532fcf0e2449a6b525"
        "b16aedf5aa0de657ba637b39"
    )
    aad = bytes.fromhex("feedfacedeadbeeffeedfacedeadbeefabaddad2")
    expected_ct = bytes.fromhex(
        "42831ec2217774244b7221b784d0d49c"
        "e3aa212f2c02a4e035c17e2329aca12e"
        "21d514b25466931c7d8f6a5aac84aa05"
        "1ba30b396a0aac973d58e091"
    )
    expected_tag = bytes.fromhex("5bc94fbc3221a5db94fae95ae7121a47")

    ct, tag = aes128_gcm_encrypt(key, iv, pt, aad)
    assert ct == expected_ct
    assert tag == expected_tag
    assert aes128_gcm_decrypt(key, iv, ct, tag, aad) == pt

    # Tampered AAD or tag must fail
    try:
        aes128_gcm_decrypt(key, iv, ct, tag, b"tampered" + aad[8:])
        assert False, "Expected authentication failure"
    except ValueError:
        pass


if __name__ == "__main__":
    test_pkcs7_and_modes()
    test_padding_oracle()
    test_aes_gcm_nist_vector()
    print("All Chapter 06 lab tests passed!")
