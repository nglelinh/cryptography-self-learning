"""Kiểm tra môi trường cho các Python lab (Phase 0).

Mỗi lab thật sẽ có test riêng (labs/chapterCC/test_labCC_*.py); tệp này chỉ bảo đảm
pytest chạy được trong CI và SymPy sẵn sàng làm bộ đối chiếu.
"""
import sympy


def egcd(a, b):
    if b == 0:
        return a, 1, 0
    g, x, y = egcd(b, a % b)
    return g, y, x - (a // b) * y


def test_extended_euclid_matches_sympy():
    for a, b in [(240, 46), (17, 3120), (1234567, 7654321)]:
        g, x, y = egcd(a, b)
        assert g == sympy.gcd(a, b)
        assert a * x + b * y == g


def test_modular_inverse_and_fast_power():
    assert pow(17, -1, 3120) == 2753  # ví dụ RSA kinh điển: e = 17, phi = 3120
    assert pow(3, 200, 1000007) == int(sympy.Integer(3) ** 200 % 1000007)


def test_mersenne_prime():
    assert sympy.isprime(2**31 - 1)
    assert not sympy.isprime(2**31 + 1)
