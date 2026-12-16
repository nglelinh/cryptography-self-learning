"""Chapter 10 Lab: CRT-RSA, Textbook RSA, and RSA-OAEP (RFC 8017) with SHA-256."""

import hashlib
import math
import os
from typing import Tuple


def crt_rsa_decrypt(c: int, p: int, q: int, d: int) -> int:
    """Fast RSA decryption using Garner's CRT formula."""
    dp = d % (p - 1)
    dq = d % (q - 1)
    qinv = pow(q, -1, p)
    m1 = pow(c % p, dp, p)
    m2 = pow(c % q, dq, q)
    h = (qinv * (m1 - m2)) % p
    return m2 + h * q


def mgf1_sha256(seed: bytes, mask_len: int) -> bytes:
    """MGF1 mask generation function using SHA-256 (RFC 8017)."""
    out = bytearray()
    counter = 0
    while len(out) < mask_len:
        c_bytes = counter.to_bytes(4, "big")
        out.extend(hashlib.sha256(seed + c_bytes).digest())
        counter += 1
    return bytes(out[:mask_len])


def oaep_encode(message: bytes, k: int, label: bytes = b"", seed: bytes | None = None) -> bytes:
    """EME-OAEP encoding (SHA-256) for k-byte RSA modulus."""
    h_len = 32
    m_len = len(message)
    if m_len > k - 2 * h_len - 2:
        raise ValueError("Message too long for OAEP")
    l_hash = hashlib.sha256(label).digest()
    ps = b"\x00" * (k - m_len - 2 * h_len - 2)
    db = l_hash + ps + b"\x01" + message
    if seed is None:
        seed = os.urandom(h_len)
    if len(seed) != h_len:
        raise ValueError("Seed must be 32 bytes")
    db_mask = mgf1_sha256(seed, k - h_len - 1)
    masked_db = bytes(a ^ b for a, b in zip(db, db_mask))
    seed_mask = mgf1_sha256(masked_db, h_len)
    masked_seed = bytes(a ^ b for a, b in zip(seed, seed_mask))
    return b"\x00" + masked_seed + masked_db


def oaep_decode(em: bytes, k: int, label: bytes = b"") -> bytes:
    """EME-OAEP decoding (SHA-256) for k-byte RSA modulus."""
    h_len = 32
    if len(em) != k or k < 2 * h_len + 2 or em[0] != 0:
        raise ValueError("Decryption error")
    masked_seed = em[1 : 1 + h_len]
    masked_db = em[1 + h_len :]
    seed_mask = mgf1_sha256(masked_db, h_len)
    seed = bytes(a ^ b for a, b in zip(masked_seed, seed_mask))
    db_mask = mgf1_sha256(seed, k - h_len - 1)
    db = bytes(a ^ b for a, b in zip(masked_db, db_mask))
    l_hash = hashlib.sha256(label).digest()
    if db[:h_len] != l_hash:
        raise ValueError("Decryption error")
    idx = h_len
    while idx < len(db) and db[idx] == 0:
        idx += 1
    if idx >= len(db) or db[idx] != 1:
        raise ValueError("Decryption error")
    return db[idx + 1 :]


def rsa_oaep_encrypt(n: int, e: int, message: bytes, label: bytes = b"", seed: bytes | None = None) -> bytes:
    k = (n.bit_length() + 7) // 8
    em = oaep_encode(message, k, label=label, seed=seed)
    c_int = pow(int.from_bytes(em, "big"), e, n)
    return c_int.to_bytes(k, "big")


def rsa_oaep_decrypt(n: int, d: int, ciphertext: bytes, label: bytes = b"") -> bytes:
    k = (n.bit_length() + 7) // 8
    if len(ciphertext) != k:
        raise ValueError("Decryption error")
    m_int = pow(int.from_bytes(ciphertext, "big"), d, n)
    em = m_int.to_bytes(k, "big")
    return oaep_decode(em, k, label=label)
