---
layout: post
title: "Key Derivation and Password Hashing: HKDF and Argon2"
chapter: '07'
order: 5
lang: en
categories:
- chapter07
excerpt: "HKDF's Extract-then-Expand paradigm (RFC 5869) for deriving independent session keys, and memory-hard Argon2id for defeating GPU/ASIC password cracking."
---

<div class="textbook-objectives" markdown="1">

**Learning Objectives.** After this lesson, you will be able to:

- distinguish **high-entropy KDFs** (HKDF) from **low-entropy password-hashing KDFs** (Argon2id, scrypt, PBKDF2);
- trace HKDF's **Extract** and **Expand** phases (RFC 5869) and the roles of `salt` and `info`;
- explain why both **per-user random salts** and **memory-hardness** in Argon2id are necessary against GPU and ASIC attacks.

</div>

## Opening Problem

After two parties finish a Diffie–Hellman exchange (Chapter 09), their shared secret $g^{xy}$ is a group element whose bit representation is not uniformly random—and the protocol also needs multiple independent keys (client/server encryption, MAC, IV). Meanwhile, an authentication server must store human passwords that are only 8–12 characters long.

**Question:** Why do these two key-derivation problems require opposite tools—blazing-fast **HKDF** versus intentionally slow, megabyte-hungry **Argon2id**?

## Intuition and Exploration

- **HKDF (for high-entropy secrets like DH or TRNGs):** The input keying material (IKM) already carries $\ge 128$ bits of min-entropy, just unevenly distributed. **Extract** concentrates it into a uniform pseudorandom key (`PRK`), and **Expand** stretches `PRK` with context labels `info` into arbitrarily many independent subkeys.
- **Password Hashing (for low-entropy user passwords):** Human passwords hold only ~30–50 bits of entropy, so database thieves will inevitably run dictionary brute force. To make brute force economically crippling:
  1. Mix a **unique 16-byte random salt per user** (defeating precomputed rainbow tables and identical-password detection).
  2. Enforce **memory-hardness** with **Argon2id**: requiring tens of megabytes of random-access RAM per guess, starving massively parallel GPU/ASIC cores of memory bandwidth!

## Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">
**Definition 1 (HKDF-SHA256 — RFC 5869).** Given public $\mathrm{salt}$, input keying material $\mathrm{IKM}$, and context $\mathrm{info}$:
1. **Extract:** $\mathrm{PRK} = \mathrm{HMAC}(\mathrm{salt}, \mathrm{IKM})$ (defaulting $\mathrm{salt}$ to $32$ zero bytes if omitted).
2. **Expand:** with $T_0 = \varepsilon$ and $i = 1, 2, \dots, N = \lceil L / 32 \rceil$:

$$
T_i = \mathrm{HMAC}(\mathrm{PRK}, T_{i-1} \parallel \mathrm{info} \parallel \langle i \rangle_8), \qquad \mathrm{OKM} = (T_1 \parallel \dots \parallel T_N)[0 : L] .
$$
</div>

<div class="textbook-statement" markdown="1">
**Argon2id Parameters (RFC 9106).** Argon2id combines **Argon2i** (data-independent memory indexing on initial passes to block cache-timing side channels) with **Argon2d** (data-dependent indexing on later passes to block time–memory trade-offs on ASICs), tuned by memory cost $m$ (e.g., 19–64 MiB), iterations $t$, and parallelism $p$.
</div>

## Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (Verifying RFC 5869 HKDF-SHA256 & Context Separation).**
In `labs/chapter07/lab07_hmac_hkdf.py`, `hkdf_sha256` on RFC 5869 Test Case 1 (`ikm = 22 bytes 0x0b`, `salt = 0001..0c`, `info = f0f1..f9`, $L = 42$) matches the expected 42-byte output `3cb25f25...85865` bit-for-bit. Passing distinct `info = b"aes-enc"` vs. `info = b"hmac-auth"` derives completely independent subkeys from the same `PRK`.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (Why GPUs Crush PBKDF2 but Stall on Argon2id).** A modern RTX GPU packs 10,000+ arithmetic cores that run `PBKDF2-HMAC-SHA256` at massive speed because each core needs only a few hundred bytes of state. Requiring $64\,\mathrm{MiB}$ of RAM per guess in Argon2id limits a 24 GB VRAM GPU to roughly $375$ concurrent evaluations—slashing cracking throughput by orders of magnitude!
</div>

## Applications

- **TLS 1.3 Key Schedule:** TLS 1.3 derives all handshake, application, IV, and resumption keys via a structured cascade of `HKDF-Extract` and `HKDF-Expand-Label` calls.
- **OWASP Password Storage:** OWASP recommends **Argon2id** (minimum 19 MiB RAM with 2 iterations, or 46 MiB with 1 iteration) as the default for new authentication backends.

## Exercises and Extensions

### Tier 1: Computational

**Exercise 1.** How many `HMAC-SHA256` calls does `HKDF-Expand` execute to output an $L = 80$-byte key?

<details markdown="1">
<summary>Solution</summary>

Each HMAC-SHA256 call emits 32 bytes, so $N = \lceil 80 / 32 \rceil = 3$ calls ($T_1, T_2, T_3$, truncated from 96 to 80 bytes).

</details>

### Tier 2: Conceptual

**Exercise 2.** A developer uses a **single global constant salt** (`salt = b"my_app_salt"`) for all users in Argon2id. What attacks does this stop, and what attacks does it *fail* to stop?

<details markdown="1">
<summary>Solution</summary>

A global salt stops off-the-shelf Internet-wide rainbow tables, but **still reveals users sharing the same password** (identical hashes) and still lets an attacker test common passwords against millions of accounts in a single pass or precompute a table for that specific app. Salts must be **unique and random per user**.

</details>

### Tier 3: Analytical & Proofs

**Exercise 3.** Explain why `HKDF-Expand` includes the 1-byte counter $\langle i \rangle_8$ inside $T_i = \mathrm{HMAC}(\mathrm{PRK}, T_{i-1} \parallel \mathrm{info} \parallel \langle i \rangle_8)$, and why this caps HKDF-SHA256 output at $255 \times 32 = 8{,}160$ bytes.

<details markdown="1">
<summary>Solution</summary>

The incrementing counter $\langle i \rangle_8 \in \{1, \dots, 255\}$ guarantees distinct inputs to $\mathrm{HMAC}(\mathrm{PRK}, \cdot)$ across blocks even if `info` is empty or $T_{i-1}$ repeats. Because the counter is 1 byte ($1 \dots 255$), at most $255 \times 32 = 8{,}160$ bytes can be generated.

</details>

### Tier 4: Comparative & Critical Thinking

**Exercise 4.** When migrating a legacy database storing `MD5(password)` to `Argon2id` without forcing millions of users to reset passwords immediately, describe the safe **two-stage upgrade** (wrapping + lazy re-hash on login).

<details markdown="1">
<summary>Solution</summary>

(1) **Immediately offline:** compute `Argon2id(MD5(password), new_salt)` across all legacy rows to protect dormant accounts at rest; (2) **On next login:** verify the password, then replace the wrapped hash with `Argon2id(password, fresh_salt)` computed directly on the raw password.

</details>

### Tier 5: Exploratory

**Exercise 5.** Contrast a **Salt** (stored publicly alongside the hash in the DB) with a **Pepper** (a global secret stored in an HSM or separate environment variable)—explaining why a pepper still protects password hashes against a read-only SQL dump leak.

**Additional Practice.**

**Exercise 6.** Run `hkdf_sha256` in `labs/chapter07/lab07_hmac_hkdf.py` with identical `ikm` and `salt` but distinct `info` strings (`b"enc"` and `b"mac"`) and verify the derived keys are completely unrelated.

<details markdown="1">
<summary>Solution</summary>

Changing even 1 byte of `info` yields completely independent pseudorandom bytes due to HMAC-SHA256's PRF property.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- **HKDF** follows **Extract-then-Expand** (RFC 5869) to turn high-entropy secrets (such as Diffie–Hellman outputs) into domain-separated subkeys via `info`.
- Password storage requires **unique per-user random salts** plus **memory-hard Argon2id** (RFC 9106) to throttle GPU/ASIC brute-force attacks.

</div>

## References

- H. Krawczyk. "Cryptographic Extraction and Key Derivation: The HKDF Scheme", *CRYPTO 2010* (RFC 5869).
- A. Biryukov, D. Dinu, D. Khovratovich. "Argon2: New Generation of Memory-Hard Functions for Password Hashing", *EuroS&P 2016* (RFC 9106).
- OWASP Password Storage Cheat Sheet.
