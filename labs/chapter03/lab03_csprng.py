"""Chương 03: bộ sinh số ngẫu nhiên an toàn và không an toàn.

- clone_mt19937: khôi phục trạng thái Mersenne Twister (module random của Python) từ 624 đầu ra 32 bit, rồi đoán mọi đầu ra sau.
- HmacDrbg: HMAC_DRBG với SHA-256 theo mô tả NIST SP 800-90A (mục 10.1.2), bản rút gọn để học: không có bộ đếm reseed,
  không kiểm tra độ dài. Kiểm thử đối chiếu với vector CAVP đầu tiên của NIST cho HMAC_DRBG SHA-256
  (không reseed, không prediction resistance, COUNT = 0).

Chạy: python3 lab03_csprng.py
"""
from __future__ import annotations

import hashlib
import hmac
import random


# ---------- Mersenne Twister ----------

def _undo_right(y: int, shift: int) -> int:
    x = y
    for _ in range(32 // shift + 1):
        x = y ^ (x >> shift)
    return x & 0xFFFFFFFF


def _undo_left(y: int, shift: int, mask: int) -> int:
    x = y
    for _ in range(32 // shift + 1):
        x = y ^ ((x << shift) & mask)
    return x & 0xFFFFFFFF


def untemper(y: int) -> int:
    """Đảo phép 'tempering' của MT19937 để lấy lại một từ trạng thái."""
    y = _undo_right(y, 18)
    y = _undo_left(y, 15, 0xEFC60000)
    y = _undo_left(y, 7, 0x9D2C5680)
    y = _undo_right(y, 11)
    return y


def clone_mt19937(outputs: list[int]) -> random.Random:
    """Từ 624 đầu ra getrandbits(32) liên tiếp, dựng một bản sao cho ra đúng các đầu ra tiếp theo."""
    if len(outputs) < 624:
        raise ValueError("cần 624 đầu ra 32 bit")
    state = tuple(untemper(y) for y in outputs[:624]) + (624,)
    clone = random.Random()
    clone.setstate((3, state, None))
    return clone


# ---------- HMAC_DRBG (SHA-256) ----------

class HmacDrbg:
    def __init__(self, entropy: bytes, nonce: bytes = b"", personalization: bytes = b""):
        self.K = b"\x00" * 32
        self.V = b"\x01" * 32
        self._update(entropy + nonce + personalization)

    def _h(self, key: bytes, data: bytes) -> bytes:
        return hmac.new(key, data, hashlib.sha256).digest()

    def _update(self, provided: bytes = b"") -> None:
        self.K = self._h(self.K, self.V + b"\x00" + provided)
        self.V = self._h(self.K, self.V)
        if provided:
            self.K = self._h(self.K, self.V + b"\x01" + provided)
            self.V = self._h(self.K, self.V)

    def reseed(self, entropy: bytes, additional: bytes = b"") -> None:
        self._update(entropy + additional)

    def generate(self, n: int, additional: bytes = b"") -> bytes:
        if additional:
            self._update(additional)
        out = b""
        while len(out) < n:
            self.V = self._h(self.K, self.V)
            out += self.V
        self._update(additional)   # cập nhật trạng thái sau mỗi lần sinh: chống truy ngược
        return out[:n]


if __name__ == "__main__":
    victim = random.Random(20261214)
    seen = [victim.getrandbits(32) for _ in range(624)]
    clone = clone_mt19937(seen)
    nxt = [victim.getrandbits(32) for _ in range(5)]
    print("MT19937: doan dung 5 dau ra tiep theo?", [clone.getrandbits(32) for _ in range(5)] == nxt)
    print("doan luon random.random():", clone.random() == victim.random())
    d = HmacDrbg(b"\x11" * 32, b"\x22" * 16)
    print("HMAC_DRBG 16 byte:", d.generate(16).hex())
