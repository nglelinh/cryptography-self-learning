"""Chapter 09 Lab: Diffie-Hellman Key Exchange and ElGamal Encryption over Z_p*."""

import random
from typing import Tuple


def dh_keypair(p: int, g: int, seed: int | None = None) -> Tuple[int, int]:
    """Generate (secret_x, public_y = g^x mod p)."""
    rng = random.Random(seed)
    x = rng.randrange(2, p - 1)
    y = pow(g, x, p)
    return x, y


def dh_shared_secret(peer_pub: int, my_sec: int, p: int) -> int:
    """Compute shared secret peer_pub^my_sec mod p."""
    return pow(peer_pub, my_sec, p)


def elgamal_encrypt(p: int, g: int, pk: int, m: int, r: int | None = None) -> Tuple[int, int]:
    """Encrypt message m in Z_p* using ElGamal: returns (c1 = g^r mod p, c2 = m * pk^r mod p)."""
    if r is None:
        r = random.randrange(2, p - 1)
    c1 = pow(g, r, p)
    c2 = (m * pow(pk, r, p)) % p
    return c1, c2


def elgamal_decrypt(p: int, sk: int, ciphertext: Tuple[int, int]) -> int:
    """Decrypt ElGamal ciphertext (c1, c2): m = c2 * (c1^sk)^(-1) mod p."""
    c1, c2 = ciphertext
    s = pow(c1, sk, p)
    s_inv = pow(s, p - 2, p)  # Fermat inverse since p is prime
    return (c2 * s_inv) % p
