"""Lab 01c: mã Hill 2x2 và tấn công khi biết bản rõ.

Quy ước: khối bản rõ là vector cột p = (p1, p2), bản mã c = K p (mod 26).
Biết hai cặp khối (p, c) với ma trận P = [p | p'] khả nghịch modulo 26 thì K = C P^{-1} (mod 26).
Chạy: python3 lab01_hill_kpa.py
"""
from __future__ import annotations

from math import gcd

from english import ALPHABET

Matrix = list[list[int]]


def det2(M: Matrix) -> int:
    return M[0][0] * M[1][1] - M[0][1] * M[1][0]


def inv2_mod(M: Matrix, n: int = 26) -> Matrix:
    """Nghịch đảo ma trận 2x2 modulo n: (det)^{-1} * adj(M). Báo lỗi nếu gcd(det, n) != 1."""
    d = det2(M) % n
    if gcd(d, n) != 1:
        raise ValueError(f"det = {d} không khả nghịch modulo {n}")
    di = pow(d, -1, n)
    a, b = M[0]
    c, e = M[1]
    return [[(di * e) % n, (-di * b) % n], [(-di * c) % n, (di * a) % n]]


def matmul(A: Matrix, B: Matrix, n: int = 26) -> Matrix:
    return [[sum(A[i][k] * B[k][j] for k in range(2)) % n for j in range(2)] for i in range(2)]


def to_nums(s: str) -> list[int]:
    return [ALPHABET.index(ch) for ch in s]


def to_text(v: list[int]) -> str:
    return "".join(ALPHABET[x % 26] for x in v)


def hill_encrypt(text: str, K: Matrix) -> str:
    if len(text) % 2:
        text += "X"
    out = []
    for i in range(0, len(text), 2):
        p = to_nums(text[i:i + 2])
        out += [(K[0][0] * p[0] + K[0][1] * p[1]) % 26, (K[1][0] * p[0] + K[1][1] * p[1]) % 26]
    return to_text(out)


def hill_decrypt(text: str, K: Matrix) -> str:
    return hill_encrypt(text, inv2_mod(K))


def columns_matrix(block1: str, block2: str) -> Matrix:
    """Ma trận 2x2 có hai cột là hai khối."""
    a, b = to_nums(block1), to_nums(block2)
    return [[a[0], b[0]], [a[1], b[1]]]


def recover_key(plain: str, cipher: str) -> Matrix:
    """Thử các cặp khối trong đoạn bản rõ đã biết cho đến khi gặp ma trận P khả nghịch."""
    blocks = [(plain[i:i + 2], cipher[i:i + 2]) for i in range(0, len(plain) - 1, 2)]
    for i in range(len(blocks)):
        for j in range(i + 1, len(blocks)):
            P = columns_matrix(blocks[i][0], blocks[j][0])
            if gcd(det2(P) % 26, 26) == 1:
                C = columns_matrix(blocks[i][1], blocks[j][1])
                return matmul(C, inv2_mod(P))
    raise ValueError("không có cặp khối nào cho ma trận khả nghịch")


def main() -> None:
    K = [[3, 3], [2, 5]]
    print("det K =", det2(K), "| K^-1 mod 26 =", inv2_mod(K))
    c = hill_encrypt("HELP", K)
    print("HELP ->", c, "->", hill_decrypt(c, K))
    known = "ATTACKATDAWN"
    print("Khoá khôi phục từ", known, "->", recover_key(known, hill_encrypt(known, K)))


if __name__ == "__main__":
    main()
