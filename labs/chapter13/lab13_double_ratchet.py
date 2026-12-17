"""Chapter 13 Lab: Signal Symmetric-Key & DH Ratchet Simulation."""
import hashlib
import hmac
from typing import Tuple


def kdf_rk(rk: bytes, dh_out: bytes) -> Tuple[bytes, bytes]:
    """Root key KDF: returns (new_root_key, new_chain_key)."""
    prk = hmac.new(rk, dh_out, hashlib.sha256).digest()
    out = hmac.new(prk, b"DoubleRatchetRoot\x01", hashlib.sha256).digest()
    out2 = hmac.new(prk, out + b"DoubleRatchetRoot\x02", hashlib.sha256).digest()
    return out, out2


def kdf_ck(ck: bytes) -> Tuple[bytes, bytes]:
    """Symmetric chain KDF: returns (next_chain_key, message_key)."""
    next_ck = hmac.new(ck, b"\x02", hashlib.sha256).digest()
    msg_key = hmac.new(ck, b"\x01", hashlib.sha256).digest()
    return next_ck, msg_key


def toy_dh_pair(priv: int, p: int = 2039, g: int = 4) -> Tuple[int, int]:
    return priv, pow(g, priv, p)


def toy_dh_shared(priv: int, pub: int, p: int = 2039) -> bytes:
    val = pow(pub, priv, p)
    return val.to_bytes(32, "big")


class RatchetParty:
    def __init__(self, name: str, root_key: bytes, send_ck: bytes, recv_ck: bytes, dh_priv: int):
        self.name = name
        self.rk = root_key
        self.send_ck = send_ck
        self.recv_ck = recv_ck
        self.dh_priv, self.dh_pub = toy_dh_pair(dh_priv)

    def send_message(self) -> Tuple[int, bytes]:
        self.send_ck, mk = kdf_ck(self.send_ck)
        return self.dh_pub, mk

    def recv_message(self, sender_dh_pub: int) -> bytes:
        self.recv_ck, mk = kdf_ck(self.recv_ck)
        return mk

    def dh_ratchet_step(self, new_peer_pub: int, new_priv: int):
        """Perform a DH ratchet step to restore post-compromise security."""
        dh_recv = toy_dh_shared(self.dh_priv, new_peer_pub)
        self.rk, self.recv_ck = kdf_rk(self.rk, dh_recv)
        self.dh_priv, self.dh_pub = toy_dh_pair(new_priv)
        dh_send = toy_dh_shared(self.dh_priv, new_peer_pub)
        self.rk, self.send_ck = kdf_rk(self.rk, dh_send)
