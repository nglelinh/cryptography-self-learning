---
layout: post
title: "AES-GCM, GHASH, and ChaCha20-Poly1305"
chapter: '06'
order: 6
lang: en
categories:
- chapter06
excerpt: "Single-key AES-GCM over GF(2^128), Joux's Forbidden Attack under GCM nonce reuse, and the constant-time companion ChaCha20-Poly1305."
---

<div class="textbook-objectives" markdown="1">

**Learning Objectives.** After this lesson, you will be able to:

- trace the AES-GCM dataflow (AES-CTR + GHASH over $\mathrm{GF}(2^{128})$) and the role of hash subkey $H = E_K(0^{128})$;
- derive the **Forbidden Attack** (Joux 2006) recovering $H$ from two AES-GCM ciphertexts sharing a nonce;
- compare AES-GCM and ChaCha20-Poly1305 (RFC 8439) across hardware acceleration and constant-time software safety.

</div>

## Opening Problem

In TLS 1.3 and QUIC, just two AEAD algorithms carry over 99% of global Internet traffic: **AES-GCM** and **ChaCha20-Poly1305**. Both follow the Encrypt-then-MAC blueprint by pairing a fast stream cipher with a single-pass polynomial universal hash. That speed, however, comes with extreme sensitivity to nonce reuse.

**Question:** How does **GHASH** compute authentication tags over $\mathrm{GF}(2^{128})$, why does a single **nonce reuse** let an attacker recover $H$ and forge future packets (*Forbidden Attack*), and when should we choose ChaCha20-Poly1305 instead?

## Intuition and Exploration

Instead of running costly HMAC-SHA256 per block, AES-GCM uses **GHASH** via Horner's rule over $\mathrm{GF}(2^{128})$: treating AAD and ciphertext blocks as coefficients of a polynomial $P(H)$ evaluated at the secret subkey $H = E_K(0^{128})$, then XORing a one-time mask $S_0 = E_K(N \parallel 1)$. Each 16-byte block needs only **one finite-field multiply** (a single `PCLMULQDQ` instruction), matching AES-CTR throughput.

Because GHASH is a polynomial in $H$, reusing the same nonce $N$ for two different messages causes both tags $T_1, T_2$ to share the **exact same mask $S_0$**! Computing $T_1 \oplus T_2$ cancels $S_0$ completely, leaving a polynomial equation in $H$ over $\mathrm{GF}(2^{128})$ whose roots immediately expose $H$!

## Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">
**Definition 1 (AES-GCM — NIST SP 800-38D).** Given key $K$, 96-bit nonce $N$, associated data $A$, and plaintext $M$:
1. Compute hash subkey $H = E_K(0^{128})$ and initial counter block $J_0 = N \parallel \langle 1 \rangle_{32}$.
2. Encrypt $M$ with CTR starting at counter $2$: $C = \mathsf{CTR}_K(N, M, \text{ctr}_0 = 2)$.
3. Zero-pad $A$ and $C$ to 128-bit blocks $X_1, \dots, X_m$, append the 128-bit length block $X_{m+1} = \langle \lvert A \rvert_{\text{bits}} \rangle_{64} \parallel \langle \lvert C \rvert_{\text{bits}} \rangle_{64}$, and compute:

$$
\mathrm{GHASH}_H(A, C) = \sum_{i=1}^{m+1} X_i \cdot H^{m+2-i} \quad \text{in } \mathrm{GF}(2^{128})
$$

modulo the irreducible polynomial $f(x) = x^{128} + x^7 + x^2 + x + 1$.
4. Output the 128-bit tag $T = E_K(J_0) \oplus \mathrm{GHASH}_H(A, C)$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1 (The Forbidden Attack — Joux 2006).** If two valid AES-GCM ciphertexts $(C_1, T_1, A_1)$ and $(C_2, T_2, A_2)$ are produced under the **same $(K, N)$**, then $H$ is a root of the $\mathrm{GF}(2^{128})$ polynomial:

$$
\big(\mathrm{GHASH}_H(A_1, C_1) \oplus \mathrm{GHASH}_H(A_2, C_2)\big) \oplus (T_1 \oplus T_2) = 0 .
$$

Solving this degree-$m$ polynomial (via Cantor–Zassenhaus over $\mathrm{GF}(2^{128})$) recovers $H$ in milliseconds, enabling arbitrary tag forgeries under that $(K, N)$!
</div>

<div class="textbook-statement" markdown="1">
**ChaCha20-Poly1305 (RFC 8439).** Replaces `(AES-CTR, GHASH)` with `(ChaCha20, Poly1305)` over the prime field $p = 2^{130} - 5$, deriving a fresh one-time Poly1305 key from the first 32 bytes of ChaCha20 block $0$. Built solely from ARX operations and 64-bit integer multiplies, it runs fast and **naturally constant-time** on mobile/ARM devices lacking AES-NI.
</div>

## Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (Verifying NIST SP 800-38D in Python).**
In `labs/chapter06/lab06_gcm_ghash.py`, we implement $\mathrm{GF}(2^{128})$ multiplication, `ghash`, and `aes128_gcm_encrypt`:
- Key: `feffe9928665731c6d6a8f9467308308`
- IV (96-bit): `cafebabefacedbaddecaf888`
- AAD (20 bytes): `feedfacedeadbeeffeedfacedeadbeefabaddad2`
- Output tag matches NIST Test Case 4 bit-for-bit: `5bc94fbc3221a5db94fae95ae7121a47`.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (Why GCM Tags Should Not Be Heavily Truncated).** Although NIST allows shorter tags in legacy profiles, truncating a GCM tag from 128 bits down to 32 or 64 bits raises single-guess forgery odds to $2^{-32}$ and accelerates polynomial key-recovery attacks. Always retain the full **128-bit** (16-byte) tag in new designs.
</div>

## Applications

- **Choosing Between AES-GCM and ChaCha20-Poly1305:**
  - Use **AES-256-GCM** or **AES-128-GCM** on x86-64/ARMv8 servers with `AES-NI` + `PCLMULQDQ` hardware.
  - Use **ChaCha20-Poly1305** on IoT, embedded, and older mobile CPUs lacking AES instructions for 3–4x better software speed and natural cache-timing immunity.
- **Real-World Scanning:** In 2016, Böck et al. scanned the Internet and found dozens of production HTTPS servers reusing AES-GCM nonces (fixed zero nonces or broken counters), immediately exposing them to the Forbidden Attack.

## Exercises and Extensions

### Tier 1: Computational

**Exercise 1.** When encrypting $100$ bytes of plaintext with $20$ bytes of AAD under AES-128-GCM, what two 64-bit big-endian integers (in bits) occupy the final 16-byte length block $X_{m+1}$?

<details markdown="1">
<summary>Solution</summary>

The first 8 bytes encode AAD bit-length: $20 \times 8 = 160$ (`0x00000000000000a0`). The last 8 bytes encode ciphertext bit-length: $100 \times 8 = 800$ (`0x0000000000000320`).

</details>

### Tier 2: Conceptual

**Exercise 2.** Why does `aes128_gcm_encrypt` (with a 96-bit IV) reserve counter `1` for the tag mask $J_0$ and start plaintext encryption at counter `2`?

<details markdown="1">
<summary>Solution</summary>

To guarantee domain separation between the tag mask $S_0 = E_K(N \parallel 1)$ and every keystream block $E_K(N \parallel 2), E_K(N \parallel 3), \dots$ used to encrypt the plaintext. (Counter `0` is unused for 96-bit IVs in NIST SP 800-38D.)

</details>

### Tier 3: Analytical & Proofs

**Exercise 3.** Suppose an IoT device reuses a GCM nonce $N$ once across two 1-block ciphertexts with empty AAD: $(C_1, T_1)$ and $(C_2, T_2)$. Write the quadratic equation in $H$ over $\mathrm{GF}(2^{128})$ obtained from $T_1 \oplus T_2$ and solve for $H$ explicitly.

<details markdown="1">
<summary>Solution</summary>

With $A = \emptyset$ and 1 block ($m=1$), both messages share the identical length block $X_2$, so $(X_2 H) \oplus (X_2 H) = 0$. Thus $T_1 \oplus T_2 = (C_1 \oplus C_2) H^2$. In characteristic $2$, squaring is the Frobenius automorphism, so $H = \sqrt{(T_1 \oplus T_2)(C_1 \oplus C_2)^{-1}} = \big((T_1 \oplus T_2)(C_1 \oplus C_2)^{-1}\big)^{2^{127}}$ via a single inversion and square root!

</details>

### Tier 4: Comparative & Critical Thinking

**Exercise 4.** Contrast how **AES-GCM** derives $H = E_K(0^{128})$ (fixed across all nonces) with **ChaCha20-Poly1305** (deriving a fresh Poly1305 key per nonce from block $0$). After a single nonce reuse, which scheme keeps its authentication key secret for *future distinct nonces*?

<details markdown="1">
<summary>Solution</summary>

Both leak $M_1 \oplus M_2$ for the colliding pair. For **future forgeries**, however, AES-GCM leaks the global hash subkey $H = E_K(0^{128})$ shared across all packets under $K$, whereas ChaCha20-Poly1305's leaked $(r, s)$ key was one-time and bound solely to the colliding nonce $N$—leaving future nonces $N' \ne N$ uncompromised.

</details>

### Tier 5: Exploratory

**Exercise 5.** Explore why neither `AES-GCM` nor `ChaCha20-Poly1305` is **key-committing** (an attacker can craft $(C, T)$ decrypting cleanly under two distinct keys $K_1 \ne K_2$), and how modern protocols (such as AWS Encryption SDK) add key-commitment tags.

**Additional Practice.**

**Exercise 6.** Run `test_aes_gcm_nist_vector()` in `labs/chapter06/test_lab06.py` to confirm your $\mathrm{GF}(2^{128})$ multiplier and AES-128-GCM match NIST SP 800-38D Test Case 4.

<details markdown="1">
<summary>Solution</summary>

The 60-byte plaintext and 20-byte AAD produce the exact expected ciphertext and tag `5bc94fbc3221a5db94fae95ae7121a47`.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- AES-GCM pairs AES-CTR (starting at counter 2) with GHASH over $\mathrm{GF}(2^{128})$, achieving top speed via `AES-NI` + `PCLMULQDQ`.
- Reusing a nonce in AES-GCM triggers the **Forbidden Attack**, exposing the authentication subkey $H$.
- ChaCha20-Poly1305 provides a constant-time, high-speed alternative without AES hardware.

</div>

## References

- NIST SP 800-38D. *Recommendation for Block Cipher Modes of Operation: Galois/Counter Mode (GCM) and GMAC*, 2007.
- Y. Nir, A. Langley. RFC 8439, *ChaCha20 and Poly1305 for IETF Protocols*, 2018.
- A. Joux. "Authentication Failures in NIST version of GCM", NIST Comment, 2006.
