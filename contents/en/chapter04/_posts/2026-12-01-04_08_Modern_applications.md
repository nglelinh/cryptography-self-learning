---
layout: post
title: "Modern Applications: ChaCha20 in TLS and WireGuard"
chapter: '04'
order: 8
lang: en
categories:
- chapter04
excerpt: "How ChaCha20-Poly1305 operates in production inside TLS 1.3 and WireGuard: AEAD construction, collision-free nonce derivation, rekeying limits, and choosing safe developer libraries."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson, you will be able to:

- describe how ChaCha20 pairs with Poly1305 to form the AEAD scheme **ChaCha20-Poly1305** (RFC 8439);
- explain how **TLS 1.3** (`static_iv XOR seq_num`) and **WireGuard** (64-bit monotonic counter) construct 96-bit nonces to eliminate nonce reuse;
- state the packet and time rekeying limits enforced by WireGuard and TLS 1.3;
- select high-level AEAD APIs in standard cryptography libraries instead of calling raw stream ciphers directly.

</div>

## Opening Problem

Across the previous four lessons, two hard realities stood out: (1) synchronous stream ciphers are malleable and offer no integrity on their own, and (2) nonce reuse destroys both confidentiality and authentication. As billions of phones and servers run ChaCha20 every second on the Internet, how do protocol engineers package it to eliminate both hazards by design?

**Question:** How do TLS 1.3 and the WireGuard VPN use ChaCha20-Poly1305 so that every packet is confidential, authenticated, and protected against accidental nonce reuse?

## Intuition and Exploration

In production systems, ChaCha20 is almost **never used alone**; it is paired with the **Poly1305** authenticator in `AEAD_CHACHA20_POLY1305` (RFC 8439 Section 2.8):

1. The first ChaCha20 block (`counter = 0`) never encrypts plaintext; its first 32 bytes become a **one-time key** for Poly1305.
2. Starting at `counter = 1`, ChaCha20 encrypts plaintext $P$ into ciphertext $C$.
3. Poly1305 computes a **128-bit authentication tag** over both the **associated authenticated data** (AAD — such as packet headers and protocol versions) and ciphertext $C$ (Encrypt-then-MAC, Chapter 06).

On receipt, the verifier checks the Poly1305 tag **first** in constant time; if even one bit of the ciphertext or AAD was altered, the entire packet is rejected.

## Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">
**Definition 1 (TLS 1.3 Nonce Construction — RFC 8446 Section 5.3).** From the session traffic secret, HKDF derives a separate $(\text{key}, \text{iv})$ pair for each direction, with a 96-bit $\text{iv}$. For record sequence number $\text{seq}$ (a 64-bit counter starting at $0$), the 96-bit per-record nonce is:

$$N_{\text{seq}} = \text{iv} \oplus \mathrm{pad}_{96}(\text{seq}),$$

where $\mathrm{pad}_{96}(\text{seq})$ left-pads the big-endian 64-bit integer $\text{seq}$ with 32 zero bits.
</div>

<div class="textbook-definition" markdown="1">
**Definition 2 (WireGuard Nonce and Rekeying).** WireGuard fixes a single non-negotiable suite: Noise_IKpsk2 + Curve25519 + BLAKE2s + **ChaCha20-Poly1305**. Each transport packet carries a strictly increasing 64-bit counter $n$ (placed in the final 8 bytes of the 96-bit nonce, with 4 leading zero bytes). To block replays, the receiver tracks seen counters in a sliding window.
</div>

<div class="textbook-statement" markdown="1">
**Safe rekeying limits.**

- **WireGuard:** initiates a fresh handshake after $120$ seconds or $2^{60}$ messages, and **hard-refuses** encryption/decryption once the counter reaches $2^{64} - 2^{16} - 1$ or session age exceeds $180$ seconds.
- **TLS 1.3:** uses independent keys and `iv` values for each direction and enforces `KeyUpdate` before sequence-number wraparound or library data limits.
</div>

## Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (ChaCha20 block allocation in a ChaCha20-Poly1305 record).** Suppose a TLS 1.3 record carries $150$ bytes of plaintext:

| Block `counter` | Block size | Role in RFC 8439 |
|---|---|---|
| `0` | 64 bytes | First 32 bytes become the one-time Poly1305 key (remaining 32 bytes discarded) |
| `1` | 64 bytes | Encrypts plaintext bytes `0..63` |
| `2` | 64 bytes | Encrypts plaintext bytes `64..127` |
| `3` | 64 bytes | First 22 bytes encrypt plaintext bytes `128..149` |

Poly1305 then appends a 16-byte (128-bit) authentication tag, yielding $150 + 16 = 166$ bytes of encrypted record payload.
</div>

## Applications

When implementing symmetric encryption in production software (see also Svetlin Nakov's *Practical Cryptography for Developers*):

- **Always use high-level AEAD APIs:** in Python use `cryptography.hazmat.primitives.ciphers.aead.ChaCha20Poly1305` (or `AESGCM`), in Rust use the `chacha20poly1305` crate, in Go use `golang.org/x/crypto/chacha20poly1305`, and in `libsodium` use `crypto_aead_xchacha20poly1305_ietf_encrypt` (192-bit nonce safe for random generation).
- **Never roll raw ChaCha20 or hand-wire a MAC:** vetted libraries provide SIMD acceleration (AVX2 / NEON), constant-time execution, and constant-time tag verification.
- **Minimize algorithm agility (the WireGuard principle):** avoiding legacy cipher negotiation eliminates downgrade attacks back to broken primitives like RC4 or DES.

## Exercises and Extensions

### Tier 1: Computational

**Exercise 1.** A ChaCha20-Poly1305 packet carries $1000$ bytes of plaintext. How many calls to `chacha20_block` are required in total (including `counter = 0` for the Poly1305 key)?

<details markdown="1">
<summary>Answer</summary>

$\lceil 1000 / 64 \rceil = 16$ blocks for plaintext encryption (`counter = 1..16`), plus $1$ block (`counter = 0`) for the one-time Poly1305 key: $17$ calls to `chacha20_block`.

</details>

### Tier 2: Conceptual

**Exercise 2.** Why does TLS 1.3's $N_{\text{seq}} = \text{iv} \oplus \mathrm{pad}_{96}(\text{seq})$ guarantee unique nonces per record without transmitting a 96-bit nonce on the wire?

<details markdown="1">
<summary>Answer</summary>

Because $\text{iv}$ is fixed for the session and $\text{seq}$ increments strictly $0, 1, 2, \dots$ on both ends of an ordered TCP stream, XORing with constant $\text{iv}$ is a bijection ($\text{seq}_1 \neq \text{seq}_2 \implies N_{\text{seq}_1} \neq N_{\text{seq}_2}$). Both peers derive $N_{\text{seq}}$ implicitly, saving 12 header bytes per record.

</details>

### Tier 3: Analytical & Proofs

**Exercise 3.** In TLS 1.3, why XOR `seq` with a secret per-session `iv` instead of simply using `pad_96(seq)` as the nonce? (Hint: consider multi-target precomputation attacks across millions of connections all starting at nonce `0`.)

<details markdown="1">
<summary>Answer</summary>

If millions of connections all encrypt their first record under the same nonce `0`, an attacker can run a multi-target attack to break *any one* of those connections much faster than targeting a single key. XORing with a fresh random `iv` randomizes the nonce space across sessions, defeating multi-target precomputation.

</details>

### Tier 4: Comparative & Critical Thinking

**Exercise 4.** Compare nonce handling in **TLS 1.3** (over ordered TCP) versus **WireGuard** (over unordered, lossy UDP). Why must WireGuard include the 64-bit counter explicitly in every packet header?

<details markdown="1">
<summary>Answer</summary>

TCP guarantees in-order, lossless delivery, so both TLS 1.3 endpoints stay implicitly synchronized on `seq`. UDP packets can be dropped or reordered, so WireGuard must transmit the 64-bit counter explicitly to reconstruct the right nonce and check a sliding replay window.

</details>

### Tier 5: Exploratory

**Exercise 5.** Look up how **Poly1305** evaluates a polynomial modulo the prime $2^{130} - 5$ and preview AEAD in Chapter 06 to explain why RFC 8439 restricts the `counter = 0` Poly1305 key to **strictly one use** per nonce.

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- Production ChaCha20 is always paired with Poly1305 (AEAD): `counter = 0` derives the one-time MAC key, and `counter >= 1` generates the encryption keystream.
- TLS 1.3 constructs nonces via $\text{iv} \oplus \mathrm{pad}_{96}(\text{seq})$ with directional keys; WireGuard transmits a 64-bit counter with a sliding replay window and strict rekeying limits.
- Always use vetted high-level AEAD libraries (ChaCha20-Poly1305 or XChaCha20-Poly1305) rather than raw stream ciphers.

</div>

## References

- Y. Nir, A. Langley. RFC 8439, *ChaCha20 and Poly1305 for IETF Protocols*, 2018.
- E. Rescorla. RFC 8446, *The Transport Layer Security (TLS) Protocol Version 1.3*, 2018.
- J. A. Donenfeld. "WireGuard: Next Generation Kernel Network Tunnel". *NDSS 2017*.
- S. Nakov. *Practical Cryptography for Developers*, SoftUni, 2018 (Symmetric Key Ciphers and ChaCha20-Poly1305).
