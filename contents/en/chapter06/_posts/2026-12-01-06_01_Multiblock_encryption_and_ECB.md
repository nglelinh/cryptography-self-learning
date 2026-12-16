---
layout: post
title: "Multi-block Encryption and the ECB Trap"
chapter: '06'
order: 1
lang: en
categories:
- chapter06
excerpt: "Why a 128-bit PRP alone cannot encrypt arbitrary messages, how PKCS#7 padding works, and why ECB mode leaks image silhouettes and permits block cut-and-paste."
---

<div class="textbook-objectives" markdown="1">

**Learning Objectives.** After this lesson, you will be able to:

- explain why a raw block cipher (128-bit PRP) is not a full encryption scheme for arbitrary-length messages;
- implement PKCS#7 padding correctly, including the full-block padding edge case;
- prove that ECB mode fails IND-EAV and IND-CPA in a single two-block query;
- construct a cut-and-paste forgery against ECB-encrypted records.

</div>

## Opening Problem

In Chapter 05, AES-128 transforms a fixed 16-byte block into another 16-byte block indistinguishably from a random permutation. Real data—PNG images, database rows, JSON payloads—has arbitrary length from a few bytes to gigabytes. The most naive idea is slicing the plaintext into 16-byte chunks and running AES independently on each chunk (**Electronic Codebook — ECB mode**).

**Question:** If AES is a rock-solid pseudorandom permutation on 16-byte blocks, why does an AES-ECB encrypted bitmap image still clearly reveal the original silhouette, and how can an attacker splice ECB ciphertexts without knowing the key?

## Intuition and Exploration

Every block cipher is a **deterministic** map on fixed $n$-bit blocks. Under ECB, identical plaintext blocks $m_i = m_j$ always produce identical ciphertext blocks $c_i = c_j$. In a bitmap image, solid backgrounds and uniform regions contain thousands of repeated 16-byte blocks, so ECB ciphertext preserves every edge of the silhouette! Worse still, because every block stands completely independent, an attacker can reorder, drop, or splice blocks across different ciphertexts at will (cut-and-paste attacks).

<div class="textbook-statement" markdown="1">
**Golden Rule.** Never use ECB mode for multi-block data or any message requiring semantic security. A block cipher must be wrapped in a randomized **mode of operation** (such as CBC or CTR) combined with integrity protection (AEAD).
</div>

## Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">
**Definition 1 (PKCS#7 Padding).** For block size $B$ bytes ($1 \le B \le 255$; $B = 16$ for AES) and a plaintext $m$ of length $L$ bytes, let $p = B - (L \bmod B) \in \{1, \dots, B\}$. Padding appends $p$ copies of the byte value $p$:

$$
\mathsf{Pad}(m) = m \parallel \underbrace{p \parallel p \parallel \dots \parallel p}_{p \text{ times}} .
$$

When $L$ is already a multiple of $B$, a full $B$-byte block of value $B$ is still appended so unpadding is never ambiguous with messages naturally ending in `0x01`.
</div>

<div class="textbook-definition" markdown="1">
**Definition 2 (ECB Mode).** Let $E_k : \{0,1\}^n \to \{0,1\}^n$ be a block cipher. After padding into blocks $m_1, m_2, \dots, m_\ell \in \{0,1\}^n$, ECB encrypts and decrypts each block independently:

$$
c_i = E_k(m_i), \qquad m_i = D_k(c_i) \quad (i = 1, \dots, \ell).
$$
</div>

<div class="textbook-theorem" markdown="1">
**Proposition 1 (ECB fails multi-block IND-EAV and IND-CPA).** Even if $E_k$ is an ideal PRP, ECB mode is broken with advantage $1/2$ (winning probability $1$) in the single-message eavesdropping game (IND-EAV) on two blocks.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** In the two-block IND-EAV game, the adversary submits $m_0 = (0^n, 0^n)$ (two identical blocks) and $m_1 = (0^n, 1^n)$ (two distinct blocks). Given challenge ciphertext $(c_1, c_2)$:
- If $b = 0$, necessarily $c_1 = E_k(0^n) = c_2$.
- If $b = 1$, because $E_k$ is a bijection and $0^n \ne 1^n$, necessarily $c_1 \ne c_2$.

The adversary outputs $0$ if $c_1 = c_2$ and $1$ otherwise, winning with probability $1$ (advantage $1/2$).
</div>

## Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (PKCS#7 Padding and ECB Cut-and-Paste on a Token).**
1. For the 16-byte plaintext `"ADMIN=0;USER=bob"`, PKCS#7 appends **16 bytes of `0x10`** (decimal 16) to make 32 bytes, guaranteeing unambiguous unpadding.
2. Suppose a server issues session cookies encrypted with AES-ECB in 16-byte blocks:
   - Block 1: `"email=bob@ex.com"`
   - Block 2: `"&uid=1042&role="`
   - Block 3: `"user\x0c\x0c...\x0c"` (12 padding bytes `0x0c`).
   An attacker registers a dummy account whose email aligns `"admin\x0b...\x0b"` (5 chars + 11 bytes of `0x0b`) onto its own 16-byte boundary, copies that ciphertext block, and **overwrites** Block 3 of the original cookie. When the server decrypts, `bob` instantly becomes `admin` with zero knowledge of the key!
</div>

Verify in Python (using `labs/chapter06/lab06_modes_ecb_cbc_ctr.py`):

~~~python
from lab06_modes_ecb_cbc_ctr import pkcs7_pad, aes128_ecb_encrypt

key = bytes.fromhex("2b7e151628aed2a6abf7158809cf4f3c")
assert len(pkcs7_pad(b"A" * 16, 16)) == 32  # 16 payload bytes + 16 bytes of 0x10
ct = aes128_ecb_encrypt(key, b"A" * 32)
assert ct[:16] == ct[16:32]                 # Identical blocks leak identical ciphertext!
~~~

## Applications

- **Compliance Audits:** Security standards (OWASP ASVS, PCI-DSS) flag `AES/ECB` on multi-block payloads (cookies, configs, medical images) as a critical finding requiring migration to AEAD.
- **The Sole Exception:** Raw single-block AES calls are safe only when wrapping a single uniform random key without repetition or when used inside an authenticated mode like CTR/GCM/CMAC.

## Exercises and Extensions

### Tier 1: Computational

**Exercise 1.** Compute the PKCS#7 padding byte value (in hex) and total padded length for plaintexts of length: (a) 11 bytes; (b) 16 bytes; (c) 20 bytes with block size $B = 16$.

<details markdown="1">
<summary>Solution</summary>

(a) $16 - 11 = 5$ bytes of `0x05`, total 16 bytes. (b) Multiple of 16: append 16 bytes of `0x10`, total 32 bytes. (c) $20 \bmod 16 = 4$, append 12 bytes of `0x0c`, total 32 bytes.

</details>

### Tier 2: Conceptual

**Exercise 2.** Why must PKCS#7 append a full 16-byte block of `0x10` when the plaintext length is already a multiple of 16 instead of adding zero bytes?

<details markdown="1">
<summary>Solution</summary>

Without an explicit padding block when $16 \mid L$, a message that naturally ends in `0x01` (or `0x02 0x02`) would have real payload bytes stripped during unpadding. Always appending a full padding block removes all ambiguity.

</details>

### Tier 3: Analytical & Proofs

**Exercise 3.** A server encrypts 3-block records `(username | account_id | role)` with AES-ECB. Suppose an attacker can register two accounts with chosen usernames (block 1) and obtain both encrypted cookies. Show how to splice a valid cookie that keeps account B's `username` and `account_id` while inheriting account A's `role`.

<details markdown="1">
<summary>Solution</summary>

Because ECB encrypts blocks independently, A's ciphertext is $(C_{A,1}, C_{A,2}, C_{A,3})$ and B's is $(C_{B,1}, C_{B,2}, C_{B,3})$. Submitting $(C_{B,1}, C_{B,2}, C_{A,3})$ decrypts to B's `username` and `account_id` paired with A's `role`.

</details>

### Tier 4: Comparative & Critical Thinking

**Exercise 4.** A developer argues: *"I only encrypt 16-byte random API keys with AES-ECB—each payload is exactly one block, so ECB is fine."* Evaluate this claim if (a) every API key is distinct, versus (b) the same API key is re-encrypted and transmitted multiple times.

<details markdown="1">
<summary>Solution</summary>

(a) On strictly unique single-block values without padding, single-block AES acts as a PRP and reveals no inter-record repeats. (b) If the same API key is encrypted repeatedly under the same master key, ECB outputs identical ciphertexts, leaking equality (violating IND-CPA); standard practice is **AES Key Wrap (RFC 3394)** or an **AEAD** with a fresh nonce.

</details>

### Tier 5: Exploratory

**Exercise 5.** Investigate why full-disk encryption (where sectors are fixed at 512 bytes with no room for per-sector IV expansion) still forbids ECB and uses **XTS-AES** (tweakable block encryption keyed by sector index) instead—previewing Lesson 06.09.

**Additional Practice.**

**Exercise 6.** Run `aes128_ecb_encrypt` in `labs/chapter06/lab06_modes_ecb_cbc_ctr.py` on a repeated JSON string and inspect the matching 32-hex-character ciphertext blocks.

<details markdown="1">
<summary>Solution</summary>

Whenever identical 16-byte slices align on 16-byte block boundaries, the corresponding 32-hex-character blocks in the output repeat verbatim.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- A block cipher (PRP) operates only on fixed-size blocks; padding (like PKCS#7) and a **mode of operation** are required for arbitrary-length messages.
- ECB mode encrypts each block deterministically and independently, leaking repeated plaintext blocks (failing IND-CPA) and allowing cut-and-paste tampering.
- Never use ECB for multi-block data or any message requiring semantic security.

</div>

## References

- NIST SP 800-38A. *Recommendation for Block Cipher Modes of Operation: Methods and Techniques*, 2001.
- J. Katz, Y. Lindell. *Introduction to Modern Cryptography*, 3rd ed., CRC Press, 2020, Chapter 3.
- D. Boneh, V. Shoup. *A Graduate Course in Applied Cryptography*, draft v0.6, Chapter 5.
