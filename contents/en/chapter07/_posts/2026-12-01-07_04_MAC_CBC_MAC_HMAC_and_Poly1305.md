---
layout: post
title: "Message Authentication Codes: CBC-MAC, HMAC, and Poly1305"
chapter: '07'
order: 4
lang: en
categories:
- chapter07
excerpt: "EUF-CMA security for MACs, the variable-length trap of raw CBC-MAC and the CMAC fix, HMAC's two-layer structure and Bellare's PRF proof, and one-time Poly1305."
---

<div class="textbook-objectives" markdown="1">

**Learning Objectives.** After this lesson, you will be able to:

- state the unforgeability games (**EUF-CMA** and **SUF-CMA**) for Message Authentication Codes;
- explain why raw CBC-MAC is secure only for fixed-length messages and demonstrate the block-splicing forgery on variable-length CBC-MAC;
- analyze **HMAC** (RFC 2104) and **Poly1305** (a one-time Carter–Wegman MAC).

</div>

## Opening Problem

In Lesson 07.02 we saw `SHA256(key || msg)` collapse under length extension. What if instead we compute an authentication tag using a block cipher like AES (**CBC-MAC**—running AES-CBC with $\mathrm{IV}=0$ and keeping only the final block), or wrap a hash inside **HMAC**? Does raw CBC-MAC harbor any hidden trap when messages vary in length?

**Question:** How do the three pillars of MACs—**CBC-MAC/CMAC**, **HMAC**, and **Poly1305**—achieve EUF-CMA unforgeability through distinct mathematical mechanisms?

## Intuition and Exploration

- **CBC-MAC and the block-splicing trap:** If a 1-block message $m_1$ has tag $t_1 = E_k(m_1)$, an attacker sending the 2-block message $(m_1 \parallel (m_1 \oplus t_1))$ feeds $(m_1 \oplus t_1) \oplus t_1 = m_1$ into the second $E_k$, yielding the exact same tag $t_1$! An extra subkey step at the end (**Encrypted CBC-MAC / CMAC**) is required for variable lengths.
- **HMAC (Bellare–Canetti–Krawczyk 1996):** Wraps two passes $H((k \oplus \mathrm{opad}) \parallel H((k \oplus \mathrm{ipad}) \parallel m))$. The outer pass seals the inner compression state, completely blocking length extension!
- **Poly1305 (Carter–Wegman):** Uses a one-time key $(r, s)$ to evaluate a polynomial modulo the prime $p = 2^{130} - 5$ and adds $s \pmod{2^{128}}$, achieving blazing speed and information-theoretic one-time security.

## Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">
**Definition 1 (EUF-CMA Security for MACs).** A MAC $(\mathsf{Gen}, \mathsf{Mac}, \mathsf{Vrfy})$ is **Existentially Unforgeable under Chosen-Message Attack (EUF-CMA)** if no PPT adversary $\mathcal{A}$ given oracle access to $\mathsf{Mac}_k(\cdot)$ on query set $\mathcal{Q}$ can output $(m^*, t^*)$ with $m^* \notin \mathcal{Q}$ and $\mathsf{Vrfy}_k(m^*, t^*) = 1$ except with negligible probability. (If $\mathcal{A}$ is also forbidden from forging a fresh tag $(m^*, t^*) \notin \{(m_i, t_i)\}$ even for $m^* \in \mathcal{Q}$, the MAC is **SUF-CMA**.)
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1 (HMAC Security — Bellare 2006).** If the Merkle–Damgård compression function $h$ is a PRF when keyed via its IV, then $\mathrm{HMAC}_k(m) = H((k \oplus \mathrm{opad}) \parallel H((k \oplus \mathrm{ipad}) \parallel m))$ (with `ipad = 0x36...36`, `opad = 0x5c...5c`) is a **secure PRF**, which implies both **EUF-CMA** and **SUF-CMA** without requiring $H$ to be collision-resistant!
</div>

<div class="textbook-statement" markdown="1">
**Constant-Time Tag Comparison.** When verifying $\mathsf{Vrfy}_k(m, t)$, **always use constant-time comparison** (`hmac.compare_digest` in Python). Naive `==` leaks tag bytes one by one via timing side channels!
</div>

## Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (Forging Variable-Length CBC-MAC in 2 Queries).**
The attacker queries tags for two 1-block messages $m_1, m_2$, receiving $t_1 = E_k(m_1)$ and $t_2 = E_k(m_2)$.
Now they construct the 2-block message $m^* = m_1 \parallel (m_2 \oplus t_1)$ with tag $t^* = t_2$:
- Block 1: $y_1 = E_k(m_1) = t_1$.
- Block 2: $y_2 = E_k\big((m_2 \oplus t_1) \oplus y_1\big) = E_k\big(m_2 \oplus t_1 \oplus t_1\big) = E_k(m_2) = t_2 = t^*$!
Thus $(m^*, t_2)$ is a $100\%$ valid forgery without ever querying any 2-block message!
</div>

Verify HMAC-SHA256 against RFC 4231 in `labs/chapter07/lab07_hmac_hkdf.py`:

~~~python
from lab07_hmac_hkdf import hmac_sha256

tag = hmac_sha256(bytes.fromhex("0b" * 20), b"Hi There")
assert tag.hex() == "b0344c61d8db38535ca8afceaf0bf12b881dc200c9833da726e9376c2e32cff7"
~~~

## Applications

- **HMAC-SHA256:** Default MAC in JWT (`HS256`), TOTP/HOTP (authenticator apps), IPsec, SSH, and TLS 1.3's HKDF.
- **CMAC (AES-CMAC):** Used on embedded hardware that has AES acceleration but no SHA-256 (NFC tags, Bluetooth LE, smart-grid security).
- **Poly1305:** Paired with ChaCha20 in ChaCha20-Poly1305 AEAD across TLS 1.3, QUIC, and WireGuard.

## Exercises and Extensions

### Tier 1: Computational

**Exercise 1.** If the key passed to `HMAC-SHA256` is $100$ bytes long (exceeding SHA-256's $64$-byte block size), how many bytes does RFC 2104's first normalization step produce before zero-padding up to $64$ bytes?

<details markdown="1">
<summary>Solution</summary>

Per RFC 2104, when $\lvert k \rvert > 64$, the key is hashed down to `SHA-256(k)` (**32 bytes**), then padded with 32 zero bytes (`0x00`) to reach 64 bytes.

</details>

### Tier 2: Conceptual

**Exercise 2.** Why does Bellare's 2006 HMAC proof still hold even for **HMAC-MD5** despite MD5's severe collision breaks?

<details markdown="1">
<summary>Solution</summary>

HMAC's proof only assumes the compression function keyed at its secret IV behaves as a PRF—it does *not* require the unkeyed hash to be collision-resistant! (Modern practice still recommends HMAC-SHA256 to eliminate all residual risk.)

</details>

### Tier 3: Analytical & Proofs

**Exercise 3.** Given a 1-block message $m$ with raw CBC-MAC tag $t = E_k(m)$, use the technique from Example 1 to construct a 2-block message $m^* \ne m$ sharing the **exact same tag** $t$.

<details markdown="1">
<summary>Solution</summary>

Set $m^* = m \parallel (m \oplus t)$. Computing raw CBC-MAC on $m^*$: block 1 gives $y_1 = E_k(m) = t$; block 2 gives $y_2 = E_k((m \oplus t) \oplus t) = E_k(m) = t$. Thus $m^*$ validates under tag $t$!

</details>

### Tier 4: Comparative & Critical Thinking

**Exercise 4.** Compare **HMAC-SHA256** (reusable under a single fixed key) with **Poly1305** (a one-time Carter–Wegman MAC). What happens if a developer accidentally reuses the same Poly1305 key $(r, s)$ across two different messages?

<details markdown="1">
<summary>Solution</summary>

HMAC-SHA256 safely authenticates billions of messages under one fixed key. By contrast, Poly1305 is strictly **one-time**: reusing $(r, s)$ on two messages $m_1, m_2$ lets an attacker subtract the tags ($t_1 - t_2$) to cancel $s$ and solve a polynomial over $\mathbb{F}_{2^{130}-5}$ to recover the secret key $r$ (analogous to GCM's Forbidden Attack!). Hence Poly1305 must derive fresh $(r, s)$ from ChaCha20/AES per nonce.

</details>

### Tier 5: Exploratory

**Exercise 5.** Look up **AES-CMAC (NIST SP 800-38B)**, which XORs one of two subkeys $(K_1, K_2)$ into the final block, and explain how it handles both block-aligned and unaligned messages without adding an extra 16-byte padding block.

**Additional Practice.**

**Exercise 6.** Run `test_hmac_and_hkdf_vectors()` in `labs/chapter07/test_lab07.py` to verify that our pure-Python `hmac_sha256` matches Python's `hmac` module and the RFC 4231 test vector.

<details markdown="1">
<summary>Solution</summary>

`hmac_sha256` matches `b0344c61d8db38535ca8afceaf0bf12b881dc200c9833da726e9376c2e32cff7` exactly.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- A secure MAC must satisfy **EUF-CMA** (or **SUF-CMA** for AEAD) and always verify tags in **constant time**.
- Raw CBC-MAC is safe only on fixed-length inputs; variable-length inputs require **CMAC / Encrypted CBC-MAC**.
- **HMAC**'s two-pass wrapper blocks length extension, while **Poly1305** is an ultra-fast one-time polynomial MAC needing a fresh key per nonce.

</div>

## References

- M. Bellare, R. Canetti, H. Krawczyk. "Keying Hash Functions for Message Authentication", *CRYPTO 1996*.
- M. Bellare. "New Proofs for NMAC and HMAC: Security without Collision-Resistance", *CRYPTO 2006*.
- J. Katz, Y. Lindell. *Introduction to Modern Cryptography*, 3rd ed., CRC Press, 2020, Chapter 4.
