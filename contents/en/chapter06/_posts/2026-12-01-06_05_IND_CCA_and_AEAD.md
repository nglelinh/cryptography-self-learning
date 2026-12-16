---
layout: post
title: "IND-CCA Security and Authenticated Encryption (AEAD)"
chapter: '06'
order: 5
lang: en
categories:
- chapter06
excerpt: "Comparing Encrypt-and-MAC, MAC-then-Encrypt, and Encrypt-then-MAC; the Bellare–Namprempre theorem proving EtM achieves IND-CCA; and Associated Data (AAD)."
---

<div class="textbook-objectives" markdown="1">

**Learning Objectives.** After this lesson, you will be able to:

- define Authenticated Encryption (AE) via IND-CPA plus Ciphertext Integrity (INT-CTXT) and explain why together they imply IND-CCA;
- compare the three generic compositions (Encrypt-and-MAC, MAC-then-Encrypt, Encrypt-then-MAC) with concrete counterexamples for the first two;
- explain the role of **Associated Data (AAD)** in AEAD and why encryption and MAC keys must be independent.

</div>

## Opening Problem

After stream bit-flipping, two-time pads, BEAST, and Padding Oracles, cryptography reached a firm consensus: **never deploy unauthenticated encryption**. The natural fix pairs an IND-CPA cipher (AES-CBC or AES-CTR) with a MAC (HMAC-SHA256). Yet three combinations exist: compute the MAC on plaintext or ciphertext, verify before or after decrypting?

**Question:** Among *Encrypt-and-MAC*, *MAC-then-Encrypt*, and *Encrypt-then-MAC*, why does only **Encrypt-then-MAC** guarantee general IND-CCA security for arbitrary IND-CPA ciphers and unforgeable MACs?

## Intuition and Exploration

If the MAC is computed on the **plaintext** $m$:
- In **Encrypt-and-MAC**, the tag $t = \mathsf{Mac}_{k_M}(m)$ can leak information about $m$ (MACs guarantee unforgeability, not secrecy—deterministic MACs immediately leak plaintext equality, breaking IND-CPA!).
- In **MAC-then-Encrypt** (used in TLS 1.2 CBC), the server *must decrypt first* before checking the MAC; any padding or timing leak prior to MAC verification keeps Padding Oracles alive!
- In **Encrypt-then-MAC**, by contrast, the tag $t = \mathsf{Mac}_{k_M}(c)$ authenticates the **ciphertext $c$** directly: the receiver verifies $t$ *before* calling $D_{k_E}$, rejecting every tampered packet at the door.

## Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">
**Definition 1 (Three Generic Compositions with Independent Keys $(k_E, k_M)$).**
1. **Encrypt-and-MAC (E&M):** $c = \mathsf{Enc}_{k_E}(m),\; t = \mathsf{Mac}_{k_M}(m)$, output $(c, t)$.
2. **MAC-then-Encrypt (MtE):** $t = \mathsf{Mac}_{k_M}(m),\; c = \mathsf{Enc}_{k_E}(m \parallel t)$, output $c$.
3. **Encrypt-then-MAC (EtM):** $c = \mathsf{Enc}_{k_E}(m),\; t = \mathsf{Mac}_{k_M}(c)$, output $(c, t)$. Decryption **checks $\mathsf{Vrfy}_{k_M}(c, t)$ first** and returns $\bot$ on failure without decrypting $c$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Bellare–Namprempre 2000).** If $\Pi_E$ is IND-CPA secure and $\Pi_M$ is strongly unforgeable (SUF-CMA) with independent keys $(k_E, k_M)$, then **Encrypt-then-MAC** achieves both:
1. **Ciphertext Integrity (INT-CTXT):** no PPT adversary can forge any fresh valid $(c^*, t^*)$.
2. **IND-CCA Security:** even with a decryption oracle, the adversary cannot distinguish challenge ciphertexts (every forged query returns $\bot$).
</div>

<div class="textbook-definition" markdown="1">
**Definition 2 (AEAD — Authenticated Encryption with Associated Data).** An **AEAD** scheme takes $(K, N, M, A)$, where $K$ is the key, $N$ is the nonce, $M$ is confidential plaintext, and $A$ (Associated Data / AAD) is transmitted **in the clear** yet **integrity-protected** under the tag:

$$
(C, T) = \mathsf{AEAD\_Enc}_K(N, M, A), \qquad M \text{ or } \bot = \mathsf{AEAD\_Dec}_K(N, C, T, A) .
$$
</div>

## Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (Counterexample Breaking Encrypt-and-MAC).** Using a standard deterministic MAC like HMAC-SHA256 in E&M outputs $(c, t) = (\mathsf{Enc}_{k_E}(m), \mathsf{HMAC}_{k_M}(m))$. In the IND-CPA game, the adversary queries $m_0$ to get $(c_0, t_0)$, then submits challenge $(m_0, m_1)$ to get $(c^*, t^*)$. Since HMAC is deterministic, $t^* = t_0 \iff b = 0$—winning with probability $1$ without touching $\mathsf{Enc}$!
</div>

<div class="textbook-example" markdown="1">
**Example 2 (Never Share One Key Between Enc and MAC).** Using the same AES key $k$ for both AES-CBC and CBC-MAC lets attackers splice blocks between encryption and tagging. Always derive independent keys $k_E \ne k_M$ via **HKDF**, or use an integrated AEAD such as AES-GCM.
</div>

## Applications

- **AAD in TLS 1.3 and IPsec:** Record headers (record type, length, sequence numbers) must remain unencrypted for routing/framing, so they are passed as $A$ into AES-GCM or ChaCha20-Poly1305 to prevent header tampering or cross-stream replay.
- **Modern Crypto APIs:** Libraries (`cryptography` AEAD, `libsodium`, Web Crypto) expose AEAD as the primary symmetric encryption interface.

## Exercises and Extensions

### Tier 1: Computational

**Exercise 1.** In an Encrypt-then-MAC system using AES-128-CTR and HMAC-SHA256 (32-byte tag, 12-byte nonce), what is the total byte length of $(N \parallel C \parallel T)$ for a $250$-byte plaintext?

<details markdown="1">
<summary>Solution</summary>

CTR needs no padding, so $C$ is $250$ bytes. Adding the 12-byte nonce and 32-byte HMAC-SHA256 tag gives $12 + 250 + 32 = 294$ bytes.

</details>

### Tier 2: Conceptual

**Exercise 2.** Why is Associated Data $A$ left unencrypted in AEAD yet still bound into the authentication tag $T$? Give a concrete example.

<details markdown="1">
<summary>Solution</summary>

Headers such as `source_ip`, `packet_seq`, or `protocol_version` must be readable by network layers before decryption. Binding $A$ into $T$ prevents an attacker from transplanting a valid ciphertext onto a different header or sequence number.

</details>

### Tier 3: Analytical & Proofs

**Exercise 3.** Explain why Theorem 1 requires the MAC to be **strongly unforgeable (SUF-CMA)** rather than merely unforgeable (UF-CMA) for Encrypt-then-MAC to achieve IND-CCA.

<details markdown="1">
<summary>Solution</summary>

UF-CMA only forbids forging a tag for a *new* ciphertext $c$; it does not forbid producing a distinct valid tag $t' \ne t^*$ for the **same** challenge ciphertext $c^*$. If $\mathsf{Vrfy}$ accepted $(c^*, t')$, an IND-CCA adversary could submit $(c^*, t') \ne (c^*, t^*)$ to the decryption oracle and read $m_b$ directly. SUF-CMA forbids even alternative tags for the same $c^*$.

</details>

### Tier 4: Comparative & Critical Thinking

**Exercise 4.** Compare `AES-CTR + HMAC-SHA256` (EtM) against single-pass `AES-GCM` in terms of speed, key management, and nonce-reuse impact.

<details markdown="1">
<summary>Solution</summary>

`AES-CTR + HMAC-SHA256` runs two distinct primitives and requires two keys $(k_E, k_M)$, making it slower without SHA hardware acceleration, though HMAC's integrity does not break on nonce reuse. `AES-GCM` needs only **one AES key** and flies on `AES-NI` + `PCLMULQDQ` hardware, but nonce reuse catastrophically leaks its GHASH authentication key (Lesson 06.06).

</details>

### Tier 5: Exploratory

**Exercise 5.** Look up **RFC 7366** (*Encrypt-then-MAC for TLS and DTLS*), standardized by the IETF to mitigate CBC padding-oracle flaws in TLS 1.2 prior to TLS 1.3.

**Additional Practice.**

**Exercise 6.** Verify in `labs/chapter06/test_lab06.py` that modifying even 1 byte of `aad` causes `aes128_gcm_decrypt` to raise `ValueError("Authentication tag mismatch")` before returning any plaintext.

<details markdown="1">
<summary>Solution</summary>

`aes128_gcm_decrypt` compares `expected_tag` before calling `aes128_ctr_crypt`, ensuring unauthenticated bytes are never released.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- Among generic compositions, only **Encrypt-then-MAC** (with independent keys and a SUF-CMA MAC) guarantees IND-CCA security for any IND-CPA cipher.
- IND-CPA plus Ciphertext Integrity (INT-CTXT) implies IND-CCA: tampered ciphertexts are rejected before decryption.
- AEAD authenticates plaintext together with unencrypted **Associated Data (AAD)**.

</div>

## References

- M. Bellare, C. Namprempre. "Authenticated Encryption: Relations among Notions and Analysis of the Generic Composition Paradigm", *ASIACRYPT 2000*.
- P. Rogaway. "Authenticated-Encryption with Associated-Data", *ACM CCS 2002*.
- J. Katz, Y. Lindell. *Introduction to Modern Cryptography*, 3rd ed., CRC Press, 2020, Chapter 4.
