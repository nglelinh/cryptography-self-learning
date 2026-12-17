"""Automated tests for Chapter 14 labs."""

from __future__ import annotations

import itertools
import unittest

from lab14_paillier_ot import (
    paillier_add_ciphertexts,
    paillier_decrypt,
    paillier_encrypt,
    paillier_keygen,
    paillier_mul_plaintext,
    simple_dh_ot_demo,
)
from lab14_shamir_pedersen import (
    pedersen_commit,
    pedersen_verify,
    reconstruct_secret,
    sigma_extract_witness,
    sigma_prove_dlog,
    sigma_verify_dlog,
    split_secret,
)


class TestChapter14Labs(unittest.TestCase):
    def test_shamir_secret_sharing_threshold(self) -> None:
        p = 97
        secret = 42
        shares = split_secret(secret, t=3, n=5, p=p, coeffs_tail=[19, 73])
        # Every 3-subset reconstructs secret 42
        for subset in itertools.combinations(shares, 3):
            self.assertEqual(reconstruct_secret(list(subset), p), secret)
        # Fewer than t shares do not uniquely match (degree 2 with nonzero coeff 73)
        two_shares = shares[:2]
        self.assertNotEqual(reconstruct_secret(two_shares, p), secret)

    def test_pedersen_commitment(self) -> None:
        p = 47
        g, h = 4, 25  # both in subgroup of order 23
        m, r = 13, 9
        c = pedersen_commit(m, r, g, h, p)
        self.assertTrue(pedersen_verify(c, m, r, g, h, p))
        self.assertFalse(pedersen_verify(c, m + 1, r, g, h, p))
        # Homomorphic property: Com(m1, r1) * Com(m2, r2) == Com(m1+m2, r1+r2)
        c2 = pedersen_commit(5, 7, g, h, p)
        self.assertEqual((c * c2) % p, pedersen_commit(m + 5, r + 7, g, h, p))

    def test_sigma_protocol_and_extraction(self) -> None:
        p, q, g = 23, 11, 4
        x = 7
        y = pow(g, x, p)
        a1, e1, z1 = sigma_prove_dlog(x, g, p, q, k=5, challenge=3)
        a2, e2, z2 = sigma_prove_dlog(x, g, p, q, k=5, challenge=8)
        self.assertEqual(a1, a2)
        self.assertTrue(sigma_verify_dlog(y, a1, e1, z1, g, p, q))
        self.assertTrue(sigma_verify_dlog(y, a2, e2, z2, g, p, q))
        self.assertEqual(sigma_extract_witness(e1, z1, e2, z2, q), x)

    def test_paillier_homomorphism(self) -> None:
        pub, priv = paillier_keygen(p=61, q=53)  # n = 3233
        n, _ = pub
        m1, m2 = 123, 456
        c1 = paillier_encrypt(m1, pub, r=17)
        c2 = paillier_encrypt(m2, pub, r=29)
        self.assertEqual(paillier_decrypt(c1, pub, priv), m1)
        self.assertEqual(paillier_decrypt(c2, pub, priv), m2)
        # Additive homomorphism
        c_sum = paillier_add_ciphertexts(c1, c2, pub)
        self.assertEqual(paillier_decrypt(c_sum, pub, priv), (m1 + m2) % n)
        # Scalar multiplication
        c_mul = paillier_mul_plaintext(c1, 7, pub)
        self.assertEqual(paillier_decrypt(c_mul, pub, priv), (7 * m1) % n)

    def test_oblivious_transfer_1_of_2(self) -> None:
        p, g = 467, 4
        m0, m1 = 111, 333
        self.assertEqual(simple_dh_ot_demo(m0, m1, 0, p, g, a=17, b=29), m0)
        self.assertEqual(simple_dh_ot_demo(m0, m1, 1, p, g, a=17, b=29), m1)


if __name__ == "__main__":
    unittest.main()
