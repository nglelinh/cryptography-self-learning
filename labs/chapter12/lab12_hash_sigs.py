"""Chapter 12 Lab: Hash-Based Signatures (Lamport OTS & Winternitz OTS)."""
import hashlib
import os
from typing import List, Tuple


def _sha256(data: bytes) -> bytes:
    return hashlib.sha256(data).digest()


def _chain(val: bytes, steps: int) -> bytes:
    cur = val
    for _ in range(steps):
        cur = _sha256(cur)
    return cur


# --- Lamport One-Time Signature (256-bit message digest) ---

def lamport_keygen() -> Tuple[List[Tuple[bytes, bytes]], List[Tuple[bytes, bytes]]]:
    sk = [(os.urandom(32), os.urandom(32)) for _ in range(256)]
    pk = [(_sha256(a), _sha256(b)) for a, b in sk]
    return sk, pk


def lamport_sign(msg: bytes, sk: List[Tuple[bytes, bytes]]) -> List[bytes]:
    digest = _sha256(msg)
    sig: List[bytes] = []
    for i in range(256):
        bit = (digest[i // 8] >> (7 - (i % 8))) & 1
        sig.append(sk[i][bit])
    return sig


def lamport_verify(msg: bytes, sig: List[bytes], pk: List[Tuple[bytes, bytes]]) -> bool:
    if len(sig) != 256:
        return False
    digest = _sha256(msg)
    for i in range(256):
        bit = (digest[i // 8] >> (7 - (i % 8))) & 1
        if _sha256(sig[i]) != pk[i][bit]:
            return False
    return True


# --- Winternitz OTS (w = 16, base-16 nibbles + checksum) ---

def _msg_to_wots_digits(msg: bytes) -> List[int]:
    digest = _sha256(msg)
    digits = []
    for b in digest:
        digits.append((b >> 4) & 0xF)
        digits.append(b & 0xF)
    # Checksum: sum(15 - d_i) in [0, 64*15 = 960], needs 3 base-16 digits
    csum = sum(15 - d for d in digits)
    c_digits = [(csum >> 8) & 0xF, (csum >> 4) & 0xF, csum & 0xF]
    return digits + c_digits  # 64 + 3 = 67 chains


def wots_keygen() -> Tuple[List[bytes], List[bytes]]:
    sk = [os.urandom(32) for _ in range(67)]
    pk = [_chain(s, 15) for s in sk]
    return sk, pk


def wots_sign(msg: bytes, sk: List[bytes]) -> List[bytes]:
    digits = _msg_to_wots_digits(msg)
    return [_chain(sk[i], digits[i]) for i in range(67)]


def wots_verify(msg: bytes, sig: List[bytes], pk: List[bytes]) -> bool:
    if len(sig) != 67:
        return False
    digits = _msg_to_wots_digits(msg)
    for i in range(67):
        if _chain(sig[i], 15 - digits[i]) != pk[i]:
            return False
    return True
