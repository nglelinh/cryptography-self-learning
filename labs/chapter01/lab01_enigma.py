"""Lab 01d: mô phỏng máy Enigma (3 rotor, gương phản xạ, bảng cắm) và hai điểm yếu cấu trúc.

Dây nối rotor I, II, III và gương B theo tài liệu lịch sử của Enigma I (Wehrmacht).
Vector thử quen thuộc: rotor I-II-III, gương B, vòng AAA, vị trí AAA, không cắm dây:
"AAAAA" -> "BDZGO".
Chạy: python3 lab01_enigma.py
"""
from __future__ import annotations

from math import factorial

A = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
ROTORS = {
    "I": ("EKMFLGDQVZNTOWYHXUSPAIBRCJ", "Q"),
    "II": ("AJDKSIRUXBLHWTMCQGZNPYFVOE", "E"),
    "III": ("BDFHJLCPRTXVZNYEIWGAKMUSQO", "V"),
}
REFLECTOR_B = "YRUHQSLDPXNGOKMIEBFZCWVJAT"


class Enigma:
    def __init__(self, rotors=("I", "II", "III"), positions="AAA", rings="AAA", plugs: str = ""):
        self.wiring = [ROTORS[r][0] for r in rotors]          # trái, giữa, phải
        self.notch = [ROTORS[r][1] for r in rotors]
        self.pos = [A.index(p) for p in positions]
        self.ring = [A.index(r) for r in rings]
        self.plug = list(range(26))
        for pair in plugs.split():
            a, b = A.index(pair[0]), A.index(pair[1])
            self.plug[a], self.plug[b] = b, a

    def _step(self) -> None:
        # bước kép: rotor giữa ở vị trí khấc thì nó và rotor trái cùng quay
        if A[self.pos[1]] == self.notch[1]:
            self.pos[1] = (self.pos[1] + 1) % 26
            self.pos[0] = (self.pos[0] + 1) % 26
        elif A[self.pos[2]] == self.notch[2]:
            self.pos[1] = (self.pos[1] + 1) % 26
        self.pos[2] = (self.pos[2] + 1) % 26

    def _through(self, c: int, i: int, backward: bool) -> int:
        shift = self.pos[i] - self.ring[i]
        c = (c + shift) % 26
        c = self.wiring[i].index(A[c]) if backward else A.index(self.wiring[i][c])
        return (c - shift) % 26

    def press(self, ch: str) -> str:
        self._step()
        c = self.plug[A.index(ch)]
        for i in (2, 1, 0):
            c = self._through(c, i, False)
        c = A.index(REFLECTOR_B[c])
        for i in (0, 1, 2):
            c = self._through(c, i, True)
        return A[self.plug[c]]

    def encrypt(self, text: str) -> str:
        return "".join(self.press(ch) for ch in text)


def plugboard_settings(cables: int = 10) -> int:
    """Số cách cắm 'cables' dây trên 26 chữ: 26! / ((26 - 2n)! n! 2^n)."""
    n = cables
    return factorial(26) // (factorial(26 - 2 * n) * factorial(n) * 2**n)


def crib_positions(ciphertext: str, crib: str) -> list[int]:
    """Các vị trí đặt crib không mâu thuẫn với điểm yếu 'không chữ nào mã thành chính nó'."""
    return [i for i in range(len(ciphertext) - len(crib) + 1)
            if all(c != p for c, p in zip(ciphertext[i:i + len(crib)], crib))]


def main() -> None:
    print("AAAAA ->", Enigma().encrypt("AAAAA"))
    m = Enigma(positions="KCH", plugs="AB CD EF").encrypt("WETTERBERICHT")
    print("WETTERBERICHT ->", m, "-> giải mã:", Enigma(positions="KCH", plugs="AB CD EF").encrypt(m))
    print("Số cách cắm 10 dây:", plugboard_settings(10))


if __name__ == "__main__":
    main()
