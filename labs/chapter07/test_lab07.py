"""Verification tests for Chapter 07 labs (SHA-256, Length Extension, RFC 4231 HMAC, RFC 5869 HKDF, Merkle)."""
import hashlib
import hmac
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))

from lab07_sha256_length_ext import sha256_custom_iv, length_extension_sha256, naive_mac_verify
from lab07_hmac_hkdf import hmac_sha256, hkdf_sha256
from lab07_merkle_tree import MerkleTree, verify_merkle_proof


def test_sha256_and_length_extension():
    msg = b"abc"
    assert sha256_custom_iv(msg) == hashlib.sha256(msg).digest()

    secret_key = b"super_secret_key_16b"
    orig_msg = b"user=alice&role=user"
    orig_tag = hashlib.sha256(secret_key + orig_msg).digest()
    assert naive_mac_verify(secret_key, orig_msg, orig_tag)

    forged_msg, forged_tag = length_extension_sha256(
        orig_tag, orig_msg, len(secret_key), b"&role=admin"
    )
    assert forged_msg.endswith(b"&role=admin")
    assert naive_mac_verify(secret_key, forged_msg, forged_tag)


def test_hmac_and_hkdf_vectors():
    # RFC 4231 Test Case 1
    key = bytes.fromhex("0b" * 20)
    data = b"Hi There"
    expected_hmac = bytes.fromhex("b0344c61d8db38535ca8afceaf0bf12b881dc200c9833da726e9376c2e32cff7")
    assert hmac_sha256(key, data) == expected_hmac
    assert hmac.new(key, data, hashlib.sha256).digest() == expected_hmac

    # RFC 5869 Test Case 1
    ikm = bytes.fromhex("0b" * 22)
    salt = bytes.fromhex("000102030405060708090a0b0c")
    info = bytes.fromhex("f0f1f2f3f4f5f6f7f8f9")
    expected_okm = bytes.fromhex(
        "3cb25f25faacd57a90434f64d0362f2a"
        "2d2d0a90cf1a5a4c5db02d56ecc4c5bf"
        "34007208d5b887185865"
    )
    assert hkdf_sha256(salt, ikm, info, 42) == expected_okm


def test_merkle_tree():
    items = [f"tx_{i}".encode() for i in range(7)]
    tree = MerkleTree(items)
    for idx, item in enumerate(items):
        p = tree.proof(idx)
        assert verify_merkle_proof(item, p, tree.root)
    assert not verify_merkle_proof(b"tx_fake", tree.proof(0), tree.root)


if __name__ == "__main__":
    test_sha256_and_length_extension()
    test_hmac_and_hkdf_vectors()
    test_merkle_tree()
    print("All Chapter 07 lab tests passed!")
