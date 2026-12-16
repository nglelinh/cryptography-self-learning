"""Chapter 07 Lab 1: Pure-Python SHA-256 compression & Length Extension Attack on naive H(k || m)."""
import hashlib
import struct

K256 = [
    0x428A2F98, 0x71374491, 0xB5C0FBCF, 0xE9B5DBA5, 0x3956C25B, 0x59F111F1, 0x923F82A4, 0xAB1C5ED5,
    0xD807AA98, 0x12835B01, 0x243185BE, 0x550C7DC3, 0x72BE5D74, 0x80DEB1FE, 0x9BDC06A7, 0xC19BF174,
    0xE49B69C1, 0xEFBE4786, 0x0FC19DC6, 0x240CA1CC, 0x2DE92C6F, 0x4A7484AA, 0x5CB0A9DC, 0x76F988DA,
    0x983E5152, 0xA831C66D, 0xB00327C8, 0xBF597FC7, 0xC6E00BF3, 0xD5A79147, 0x06CA6351, 0x14292967,
    0x27B70A85, 0x2E1B2138, 0x4D2C6DFC, 0x53380D13, 0x650A7354, 0x766A0ABB, 0x81C2C92E, 0x92722C85,
    0xA2BFE8A1, 0xA81A664B, 0xC24B8B70, 0xC76C51A3, 0xD192E819, 0xD6990624, 0xF40E3585, 0x106AA070,
    0x19A4C116, 0x1E376C08, 0x2748774C, 0x34B0BCB5, 0x391C0CB3, 0x4ED8AA4A, 0x5B9CCA4F, 0x682E6FF3,
    0x748F82EE, 0x78A5636F, 0x84C87814, 0x8CC70208, 0x90BEFFFA, 0xA4506CEB, 0xBEF9A3F7, 0xC67178F2,
]

IV256 = (
    0x6A09E667, 0xBB67AE85, 0x3C6EF372, 0xA54FF53A,
    0x510E527F, 0x9B05688C, 0x1F83D9AB, 0x5BE0CD19,
)


def _rotr(x: int, n: int) -> int:
    return ((x >> n) | (x << (32 - n))) & 0xFFFFFFFF


def sha256_pad(msg_len_bytes: int) -> bytes:
    """Return Merkle-Damgard padding bytes for a message of length msg_len_bytes."""
    bit_len = msg_len_bytes * 8
    pad = bytearray(b"\x80")
    while (msg_len_bytes + len(pad)) % 64 != 56:
        pad.append(0)
    pad.extend(struct.pack(">Q", bit_len))
    return bytes(pad)


def sha256_compress(state: tuple[int, ...], block64: bytes) -> tuple[int, ...]:
    w = list(struct.unpack(">16I", block64))
    for i in range(16, 64):
        s0 = _rotr(w[i - 15], 7) ^ _rotr(w[i - 15], 18) ^ (w[i - 15] >> 3)
        s1 = _rotr(w[i - 2], 17) ^ _rotr(w[i - 2], 19) ^ (w[i - 2] >> 10)
        w.append((w[i - 16] + s0 + w[i - 7] + s1) & 0xFFFFFFFF)

    a, b, c, d, e, f, g, h = state
    for i in range(64):
        S1 = _rotr(e, 6) ^ _rotr(e, 11) ^ _rotr(e, 25)
        ch = (e & f) ^ ((~e) & g)
        temp1 = (h + S1 + ch + K256[i] + w[i]) & 0xFFFFFFFF
        S0 = _rotr(a, 2) ^ _rotr(a, 13) ^ _rotr(a, 22)
        maj = (a & b) ^ (a & c) ^ (b & c)
        temp2 = (S0 + maj) & 0xFFFFFFFF
        h, g, f, e, d, c, b, a = (
            g, f, e, (d + temp1) & 0xFFFFFFFF, c, b, a, (temp1 + temp2) & 0xFFFFFFFF
        )
    return tuple((x + y) & 0xFFFFFFFF for x, y in zip(state, (a, b, c, d, e, f, g, h)))


def sha256_custom_iv(data: bytes, init_state: tuple[int, ...] = IV256, prior_len: int = 0) -> bytes:
    """Compute SHA-256 starting from a given 256-bit state after prior_len bytes (multiple of 64)."""
    assert prior_len % 64 == 0
    padded = data + sha256_pad(prior_len + len(data))
    st = init_state
    for i in range(0, len(padded), 64):
        st = sha256_compress(st, padded[i : i + 64])
    return struct.pack(">8I", *st)


def length_extension_sha256(orig_tag: bytes, orig_msg: bytes, key_len: int, append_data: bytes) -> tuple[bytes, bytes]:
    """Forge (forged_msg, forged_tag) for SHA-256(key || forged_msg) without knowing key."""
    glue = sha256_pad(key_len + len(orig_msg))
    forged_msg = orig_msg + glue + append_data
    state = struct.unpack(">8I", orig_tag)
    prior_len = key_len + len(orig_msg) + len(glue)
    forged_tag = sha256_custom_iv(append_data, init_state=state, prior_len=prior_len)
    return forged_msg, forged_tag


def naive_mac_verify(key: bytes, msg: bytes, tag: bytes) -> bool:
    return hashlib.sha256(key + msg).digest() == tag
