"""Chapter 13 Lab: TLS 1.3 HKDF Key Schedule (RFC 8446)."""
import hashlib
import hmac
from typing import Tuple


def hkdf_extract(salt: bytes, ikm: bytes) -> bytes:
    """HKDF-Extract using SHA-256."""
    if not salt:
        salt = b"\x00" * 32
    return hmac.new(salt, ikm, hashlib.sha256).digest()


def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    """HKDF-Expand using SHA-256."""
    okm = b""
    t = b""
    counter = 1
    while len(okm) < length:
        t = hmac.new(prk, t + info + bytes([counter]), hashlib.sha256).digest()
        okm += t
        counter += 1
    return okm[:length]


def hkdf_expand_label(secret: bytes, label: str, context: bytes, length: int) -> bytes:
    """RFC 8446 HKDF-Expand-Label with 'tls13 ' prefix."""
    full_label = b"tls13 " + label.encode("ascii")
    hkdf_label = (
        length.to_bytes(2, "big")
        + bytes([len(full_label)])
        + full_label
        + bytes([len(context)])
        + context
    )
    return hkdf_expand(secret, hkdf_label, length)


def derive_secret(secret: bytes, label: str, transcript_bytes: bytes) -> bytes:
    """RFC 8446 Derive-Secret(Secret, Label, Messages)."""
    transcript_hash = hashlib.sha256(transcript_bytes).digest()
    return hkdf_expand_label(secret, label, transcript_hash, 32)


def tls13_key_schedule(
    psk: bytes,
    dhe_shared: bytes,
    hello_transcript: bytes,
    full_transcript: bytes,
) -> dict:
    """Compute TLS 1.3 Early, Handshake, and Application traffic secrets & keys."""
    zero32 = b"\x00" * 32
    early_secret = hkdf_extract(zero32, psk if psk else zero32)

    derived_hs = derive_secret(early_secret, "derived", b"")
    handshake_secret = hkdf_extract(derived_hs, dhe_shared)

    c_hs_traffic = derive_secret(handshake_secret, "c hs traffic", hello_transcript)
    s_hs_traffic = derive_secret(handshake_secret, "s hs traffic", hello_transcript)

    derived_master = derive_secret(handshake_secret, "derived", b"")
    master_secret = hkdf_extract(derived_master, zero32)

    c_ap_traffic = derive_secret(master_secret, "c ap traffic", full_transcript)
    s_ap_traffic = derive_secret(master_secret, "s ap traffic", full_transcript)

    return {
        "early_secret": early_secret,
        "handshake_secret": handshake_secret,
        "master_secret": master_secret,
        "c_hs_traffic": c_hs_traffic,
        "s_hs_traffic": s_hs_traffic,
        "c_ap_traffic": c_ap_traffic,
        "s_ap_traffic": s_ap_traffic,
        "c_ap_key": hkdf_expand_label(c_ap_traffic, "key", b"", 16),
        "c_ap_iv": hkdf_expand_label(c_ap_traffic, "iv", b"", 12),
        "s_ap_key": hkdf_expand_label(s_ap_traffic, "key", b"", 16),
        "s_ap_iv": hkdf_expand_label(s_ap_traffic, "iv", b"", 12),
    }
