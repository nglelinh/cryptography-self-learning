"""Chapter 06 Lab 3: GF(2^128) multiplication, GHASH, and AES-128-GCM."""
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "chapter05")))
from lab05_aes_from_scratch import aes128_encrypt_block
from lab06_modes_ecb_cbc_ctr import aes128_ctr_crypt, xor_bytes

# NIST SP 800-38D reduction polynomial: x^128 + x^7 + x^2 + x + 1
# In big-bit-first representation (bit 0 = x^0 = MSB), R = 0xE1 || 0^120
R_CONST = 0xE1 << 120


def gf128_mul(x: int, y: int) -> int:
    """Multiply two 128-bit elements in GF(2^128) per NIST SP 800-38D."""
    z = 0
    v = y
    for i in range(128):
        if (x >> (127 - i)) & 1:
            z ^= v
        lsb = v & 1
        v >>= 1
        if lsb:
            v ^= R_CONST
    return z


def ghash(h_bytes: bytes, aad: bytes, ciphertext: bytes) -> bytes:
    """Compute GHASH_H(aad, ciphertext) per NIST SP 800-38D."""
    h = int.from_bytes(h_bytes, "big")
    y = 0

    def process_padded(data: bytes):
        nonlocal y
        for i in range(0, len(data), 16):
            blk = data[i : i + 16]
            if len(blk) < 16:
                blk = blk + b"\x00" * (16 - len(blk))
            y = gf128_mul(y ^ int.from_bytes(blk, "big"), h)

    process_padded(aad)
    process_padded(ciphertext)
    len_block = (len(aad) * 8).to_bytes(8, "big") + (len(ciphertext) * 8).to_bytes(8, "big")
    y = gf128_mul(y ^ int.from_bytes(len_block, "big"), h)
    return y.to_bytes(16, "big")


def aes128_gcm_encrypt(key: bytes, iv12: bytes, plaintext: bytes, aad: bytes = b"") -> tuple[bytes, bytes]:
    if len(iv12) != 12:
        raise ValueError("96-bit IV required")
    h = aes128_encrypt_block(key, b"\x00" * 16)
    j0 = iv12 + b"\x00\x00\x00\x01"
    s0 = aes128_encrypt_block(key, j0)
    ciphertext = aes128_ctr_crypt(key, iv12, plaintext, init_counter=2)
    tag = xor_bytes(s0, ghash(h, aad, ciphertext))
    return ciphertext, tag


def aes128_gcm_decrypt(key: bytes, iv12: bytes, ciphertext: bytes, tag: bytes, aad: bytes = b"") -> bytes:
    if len(iv12) != 12 or len(tag) != 16:
        raise ValueError("Invalid IV or tag length")
    h = aes128_encrypt_block(key, b"\x00" * 16)
    j0 = iv12 + b"\x00\x00\x00\x01"
    s0 = aes128_encrypt_block(key, j0)
    expected_tag = xor_bytes(s0, ghash(h, aad, ciphertext))
    # Constant-time tag comparison
    diff = 0
    for a, b in zip(tag, expected_tag):
        diff |= a ^ b
    if diff != 0:
        raise ValueError("Authentication tag mismatch")
    return aes128_ctr_crypt(key, iv12, ciphertext, init_counter=2)
