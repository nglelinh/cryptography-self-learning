"""Automated tests for Chapter 15 labs."""

from __future__ import annotations

import unittest

from lab15_lwe_lll import (
    lattice_det_2d,
    lll_2d,
    lwe_decrypt_bit,
    lwe_encrypt_bit,
    lwe_keygen,
    vec_norm_sq,
)
from lab15_pqc_bb84 import compress, decompress, poly_mul_negacyclic, simulate_bb84


class TestChapter15Labs(unittest.TestCase):
    def test_lwe_roundtrip_and_noise_bound(self) -> None:
        q = 97
        A = [
            [12, 34, 56],
            [78, 90, 11],
            [23, 45, 67],
            [89, 10, 22],
        ]
        s = [3, 1, 2]
        e = [1, -1, 2, 0]
        b = lwe_keygen(A, s, e, q)
        for bit in (0, 1):
            u, v = lwe_encrypt_bit(bit, A, b, r_indices=[0, 2], q=q)
            dec, diff = lwe_decrypt_bit(u, v, s, q)
            self.assertEqual(dec, bit)
            if bit == 0:
                self.assertEqual(diff, e[0] + e[2])

    def test_lll_2d_preserves_determinant_and_shortens(self) -> None:
        b1 = (1, 0)
        b2 = (100, 1)
        # Skewed basis of Z^2: det = 1
        r1, r2, _ = lll_2d(b1, b2)
        self.assertEqual(lattice_det_2d(r1, r2), lattice_det_2d(b1, b2))
        self.assertLessEqual(vec_norm_sq(r2), 2)

        b1b = (201, 37)
        b2b = (1648, 297)
        rb1, rb2, _ = lll_2d(b1b, b2b)
        self.assertEqual(lattice_det_2d(rb1, rb2), lattice_det_2d(b1b, b2b))
        self.assertLess(vec_norm_sq(rb1), vec_norm_sq(b1b))

    def test_poly_mul_negacyclic(self) -> None:
        # (1 + X) * (1 + X^3) in Z_17[X]/(X^4 + 1) = 1 + X + X^3 + X^4 = 0 + X + X^3 = [0, 1, 0, 1]
        res = poly_mul_negacyclic([1, 1, 0, 0], [1, 0, 0, 1], q=17)
        self.assertEqual(res, [0, 1, 0, 1])

    def test_compress_decompress_bound(self) -> None:
        q = 3329
        d = 10
        for x in (0, 123, 1000, 2500, 3328):
            y = compress(x, q, d)
            xr = decompress(y, q, d)
            err = min(abs(x - xr), q - abs(x - xr))
            self.assertLessEqual(err, (q // (1 << (d + 1))) + 1)

    def test_bb84_qber(self) -> None:
        n_clean, qber_clean = simulate_bb84(num_qubits=400, with_eve=False, seed=7)
        n_eve, qber_eve = simulate_bb84(num_qubits=400, with_eve=True, seed=7)
        self.assertGreater(n_clean, 150)
        self.assertEqual(qber_clean, 0.0)
        self.assertGreater(n_eve, 150)
        self.assertTrue(0.18 <= qber_eve <= 0.32)


if __name__ == "__main__":
    unittest.main()
