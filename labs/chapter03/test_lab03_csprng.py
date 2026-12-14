import random

from lab03_csprng import HmacDrbg, clone_mt19937, untemper


def test_mt19937_clone_predicts_future():
    victim = random.Random(20261214)
    seen = [victim.getrandbits(32) for _ in range(624)]
    clone = clone_mt19937(seen)
    assert [clone.getrandbits(32) for _ in range(1000)] == [victim.getrandbits(32) for _ in range(1000)]


def test_untemper_inverts_tempering():
    def temper(y):
        y ^= y >> 11
        y ^= (y << 7) & 0x9D2C5680
        y ^= (y << 15) & 0xEFC60000
        y ^= y >> 18
        return y & 0xFFFFFFFF
    rng = random.Random(3)
    for _ in range(200):
        x = rng.getrandbits(32)
        assert untemper(temper(x)) == x


def test_hmac_drbg_cavp_vector():
    # NIST CAVP, HMAC_DRBG SHA-256, no reseed, no prediction resistance, COUNT = 0
    e = bytes.fromhex("ca851911349384bffe89de1cbdc46e6831e44d34a4fb935ee285dd14b71a7488")
    n = bytes.fromhex("659ba96c601dc69fc902940805ec0ca8")
    d = HmacDrbg(e, n)
    d.generate(128)
    assert d.generate(128).hex().startswith("e528e9abf2dece54d47c7e75e5fe302149f817ea9fb4bee6f4199697d04d5b89")


def test_hmac_drbg_reseed_changes_output():
    a, b = HmacDrbg(b"\x11" * 32), HmacDrbg(b"\x11" * 32)
    assert a.generate(32) == b.generate(32)
    b.reseed(b"\x22" * 32)
    assert a.generate(32) != b.generate(32)
