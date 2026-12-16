"""Chapter 06 Lab 2: CBC Padding Oracle Attack simulation."""
from lab06_modes_ecb_cbc_ctr import aes128_cbc_decrypt


def make_padding_oracle(key: bytes):
    """Return a 1-bit oracle telling whether (iv || ciphertext) has valid PKCS#7 padding."""
    def oracle(iv: bytes, ciphertext: bytes) -> bool:
        try:
            aes128_cbc_decrypt(key, iv, ciphertext)
            return True
        except ValueError:
            return False
    return oracle


def attack_cbc_block(oracle, prev_block: bytes, target_block: bytes) -> bytes:
    """Recover the 16-byte plaintext of target_block using only the padding oracle."""
    intermediate = bytearray(16)
    plaintext = bytearray(16)

    for pad_val in range(1, 17):
        idx = 16 - pad_val
        prefix = bytearray(prev_block[:idx])
        suffix = bytes(intermediate[j] ^ pad_val for j in range(idx + 1, 16))

        found = None
        for guess in range(256):
            # Avoid accidental false positive on pad_val == 1 when guessing the original byte
            crafted_iv = bytes(prefix) + bytes([guess]) + suffix
            if oracle(crafted_iv, target_block):
                if pad_val == 1:
                    # Flip byte idx-1 to confirm padding length is truly 1 (not 2, 3, ...)
                    test_iv = bytearray(crafted_iv)
                    test_iv[idx - 1] ^= 0x01
                    if not oracle(bytes(test_iv), target_block):
                        continue
                found = guess
                break
        if found is None:
            raise RuntimeError(f"Failed to find byte at index {idx}")

        intermediate[idx] = found ^ pad_val
        plaintext[idx] = intermediate[idx] ^ prev_block[idx]

    return bytes(plaintext)


def attack_cbc_ciphertext(oracle, iv: bytes, ciphertext: bytes) -> bytes:
    """Recover full padded plaintext for any multi-block CBC ciphertext."""
    blocks = [iv] + [ciphertext[i : i + 16] for i in range(0, len(ciphertext), 16)]
    recovered = [
        attack_cbc_block(oracle, blocks[i], blocks[i + 1])
        for i in range(len(blocks) - 1)
    ]
    return b"".join(recovered)
