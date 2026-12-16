import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from lab10_rsa_oaep import crt_rsa_decrypt, rsa_oaep_encrypt, rsa_oaep_decrypt
from lab10_rsa_attacks import pollard_rho_factor, hastad_broadcast_attack, wiener_attack


def test_crt_rsa_and_oaep():
    # Two 512-bit primes => 1024-bit modulus n (128 bytes >= 2*32 + 2 = 66 bytes for OAEP)
    p = (1 << 511) + 111  # prime? Let's verify using known primes:
    # Next primes above 2^511: 2^511 + 111 is divisible? Use verified primes:
    p = 2**511 + 291
    q = 2**511 + 315  # wait, let's check primality with sympy-free Miller-Rabin or exact primes:
    # Let's use deterministic Miller-Rabin right here to pick primes >= 2^511
    def is_prime(n):
        for a in (2, 3, 5, 7, 11, 13, 17):
            d = n - 1
            s = 0
            while d % 2 == 0:
                d //= 2
                s += 1
            x = pow(a, d, n)
            if x == 1 or x == n - 1:
                continue
            for _ in range(s - 1):
                x = (x * x) % n
                if x == n - 1:
                    break
            else:
                return False
        return True

    p = (1 << 511) + 1
    while not is_prime(p):
        p += 2
    q = p + 2
    while not is_prime(q):
        q += 2

    n = p * q
    phi = (p - 1) * (q - 1)
    e = 65537
    d = pow(e, -1, phi)

    msg_int = 1234567890123456789
    c_int = pow(msg_int, e, n)
    assert crt_rsa_decrypt(c_int, p, q, d) == msg_int

    ct = rsa_oaep_encrypt(n, e, b"Hello RSA-OAEP!")
    assert rsa_oaep_decrypt(n, d, ct) == b"Hello RSA-OAEP!"


def test_attacks():
    # Pollard Rho factoring
    f = pollard_rho_factor(1000000007 * 1000000009)
    assert f in (1000000007, 1000000009)

    # Hastad broadcast attack (e=3)
    moduli = [1000000007 * 1000000009, 1000000021 * 1000000033, 1000000087 * 1000000093]
    m = 123456789012345
    cts = [pow(m, 3, ni) for ni in moduli]
    assert hastad_broadcast_attack(cts, moduli) == m

    # Wiener small-d attack (example from Wiener 1990 / textbook: p=379, q=239 => n=90581, e=17993, d=5)
    p, q = 379, 239
    n = p * q
    phi = (p - 1) * (q - 1)
    d_true = 5
    e = pow(d_true, -1, phi)
    res = wiener_attack(n, e)
    assert res is not None and res[0] == d_true and res[1] * res[2] == n


if __name__ == "__main__":
    test_crt_rsa_and_oaep()
    test_attacks()
    print("All Chapter 10 lab tests passed!")
