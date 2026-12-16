"""Chapter 06 Lab 1: PKCS#7 padding and ECB, CBC, CTR modes built on Chapter 05 AES-128."""
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "chapter05")))
from lab05_aes_from_scratch import aes128_encrypt_block, aes128_decrypt_block


def pkcs7_pad(data: bytes, block_size: int = 16) -> bytes:
    if not (1 <= block_size <= 255):
        raise ValueError("Invalid block size")
    pad_len = block_size - (len(data) % block_size)
    return data + bytes([pad_len] * pad_len)


def pkcs7_unpad(padded: bytes, block_size: int = 16) -> bytes:
    if not padded or len(padded) % block_size != 0:
        raise ValueError("Invalid padded length")
    pad_len = padded[-1]
    if pad_len == 0 or pad_len > block_size:
        raise ValueError("Invalid PKCS#7 padding byte")
    if padded[-pad_len:] != bytes([pad_len] * pad_len):
        raise ValueError("Invalid PKCS#7 padding bytes")
    return padded[:-pad_len]


def xor_bytes(a: bytes, b: bytes) -> bytes:
    return bytes(x ^ y for x, y in zip(a, b))


def aes128_ecb_encrypt(key: bytes, plaintext: bytes) -> bytes:
    padded = pkcs7_pad(plaintext, 16)
    return b"".join(
        aes128_encrypt_block(key, padded[i : i + 16])
        for i in range(0, len(padded), 16)
    )


def aes128_ecb_decrypt(key: bytes, ciphertext: bytes) -> bytes:
    if len(ciphertext) == 0 or len(ciphertext) % 16 != 0:
        raise ValueError("Invalid ciphertext length")
    padded = b"".join(
        aes128_decrypt_block(key, ciphertext[i : i + 16])
        for i in range(0, len(ciphertext), 16)
    )
    return pkcs7_unpad(padded, 16)


def aes128_cbc_encrypt(key: bytes, iv: bytes, plaintext: bytes) -> bytes:
    if len(iv) != 16:
        raise ValueError("IV must be 16 bytes")
    padded = pkcs7_pad(plaintext, 16)
    out = []
    prev = iv
    for i in range(0, len(padded), 16):
        block = xor_bytes(padded[i : i + 16], prev)
        c = aes128_encrypt_block(key, block)
        out.append(c)
        prev = c
    return b"".join(out)


def aes128_cbc_decrypt(key: bytes, iv: bytes, ciphertext: bytes) -> bytes:
    if len(iv) != 16 or len(ciphertext) == 0 or len(ciphertext) % 16 != 0:
        raise ValueError("Invalid IV or ciphertext length")
    out = []
    prev = iv
    for i in range(0, len(ciphertext), 16):
        c = ciphertext[i : i + 16]
        p = xor_bytes(aes128_decrypt_block(key, c), prev)
        out.append(p)
        prev = c
    return pkcs7_unpad(b"".join(out), 16)


def aes128_ctr_crypt(key: bytes, nonce12: bytes, data: bytes, init_counter: int = 0) -> bytes:
    """CTR mode with 96-bit nonce + 32-bit big-endian block counter."""
    if len(nonce12) != 12:
        raise ValueError("Nonce must be 12 bytes")
    out = bytearray()
    counter = init_counter
    for i in range(0, len(data), 16):
        ctr_block = nonce12 + counter.to_bytes(4, "big")
        keystream = aes128_encrypt_block(key, ctr_block)
        chunk = data[i : i + 16]
        out.extend(xor_bytes(chunk, keystream[: len(chunk)]))
        counter = (counter + 1) & 0xFFFFFFFF
    return bytes(out)
