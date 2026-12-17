"""Automated tests for Chapter 13 Secure Protocols labs."""
import sys
import os

sys.path.insert(0, os.path.dirname(__file__))

from lab13_tls13_kdf import tls13_key_schedule, hkdf_expand_label
from lab13_double_ratchet import kdf_rk, kdf_ck, toy_dh_pair, toy_dh_shared


def test_tls13_key_schedule():
    dhe = b"\x11" * 32
    hello = b"ClientHello||ServerHello"
    full = hello + b"||Certificate||CertificateVerify||Finished"
    ks1 = tls13_key_schedule(b"", dhe, hello, full)
    ks2 = tls13_key_schedule(b"", dhe, hello, full + b"!")
    assert len(ks1["c_ap_key"]) == 16
    assert len(ks1["c_ap_iv"]) == 12
    assert ks1["c_hs_traffic"] != ks1["s_hs_traffic"]
    # Transcript binding: changing transcript changes application traffic secrets
    assert ks1["c_ap_traffic"] != ks2["c_ap_traffic"]
    assert ks1["c_hs_traffic"] == ks2["c_hs_traffic"]


def test_double_ratchet_and_pcs():
    # Initial shared root key from X3DH
    rk0 = b"\x42" * 32
    a_priv, a_pub = toy_dh_pair(101)
    b_priv, b_pub = toy_dh_pair(202)
    dh1 = toy_dh_shared(a_priv, b_pub)
    assert dh1 == toy_dh_shared(b_priv, a_pub)

    rk_a1, ck_a = kdf_rk(rk0, dh1)
    rk_b1, ck_b = kdf_rk(rk0, dh1)
    assert rk_a1 == rk_b1 and ck_a == ck_b

    # Symmetric ratchet: 2 messages
    ck_a, mk_a1 = kdf_ck(ck_a)
    ck_a, mk_a2 = kdf_ck(ck_a)
    ck_b, mk_b1 = kdf_ck(ck_b)
    ck_b, mk_b2 = kdf_ck(ck_b)
    assert mk_a1 == mk_b1 and mk_a2 == mk_b2 and mk_a1 != mk_a2

    # DH ratchet step (new fresh Bob key heals compromise of rk_a1)
    b_priv2, b_pub2 = toy_dh_pair(303)
    dh2_b = toy_dh_shared(b_priv2, a_pub)
    dh2_a = toy_dh_shared(a_priv, b_pub2)
    assert dh2_a == dh2_b and dh2_a != dh1

    rk_a2, ck_a_new = kdf_rk(rk_a1, dh2_a)
    rk_b2, ck_b_new = kdf_rk(rk_b1, dh2_b)
    assert rk_a2 == rk_b2 and rk_a2 != rk_a1
    assert ck_a_new == ck_b_new


if __name__ == "__main__":
    test_tls13_key_schedule()
    test_double_ratchet_and_pcs()
    print("All Chapter 13 lab tests passed!")
