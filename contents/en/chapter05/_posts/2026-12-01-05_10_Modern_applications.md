---
layout: post
title: "Modern Applications: AES-NI and Disk Encryption"
chapter: '05'
order: 10
lang: en
categories:
- chapter05
excerpt: "Hardware AES-NI instructions deliver multi-GB/s constant-time encryption immune to cache timing; XTS-AES (IEEE 1619 / NIST SP 800-38E) enables length-preserving full-disk encryption."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson, you will be able to:

- describe hardware **AES-NI** instructions (`AESENC`, `AESENCLAST`, `AESKEYGENASSIST`) and explain why they achieve >10x speedups while eliminating cache-timing leakage;
- analyze the constraints of **Full-Disk Encryption (FDE)**: random sector access (512/4096 bytes) and **strict length preservation** (no extra room for per-sector IVs or MAC tags);
- write the **XTS-AES** formula (tweakable block cipher with two keys $(K_1, K_2)$ and sector tweak multiplied by $\alpha^j$ in $\mathrm{GF}(2^{128})$);
- state the threat model and limits of XTS-AES (protects lost/stolen drives at rest, not active tampering without separate integrity checks).

</div>

## Opening Problem

When full-disk encryption (BitLocker on Windows, FileVault on macOS, LUKS/dm-crypt on Linux) is enabled, an NVMe SSD must still sustain multi-gigabyte random reads and writes, and every **512-byte sector** must encrypt into **exactly 512 bytes** — leaving zero spare bytes for a nonce or MAC tag!

**Question:** How do CPU hardware instructions (**AES-NI**) and **XTS-AES** solve both challenges simultaneously — high-speed constant-time execution and length-preserving sector encryption?

## Intuition and Exploration

- **AES-NI (Intel 2010, AMD, and ARMv8 Crypto Extensions):** instead of dozens of RAM T-table lookups, silicon hardware executes an entire AES round (`ShiftRows` + `SubBytes` + `MixColumns` + `AddRoundKey`) in a single constant-time instruction (`AESENC`). Throughput jumps to **5–10+ GB/s per core** while eliminating cache-timing attacks (Lesson 05.07).
- **XTS-AES for disk encryption:** without room for a stored IV, XTS uses the **sector index $i$** as a public **tweak**, combined with block position $j$ inside the sector. Identical sectors (such as all-zero blocks) encrypt to completely different ciphertexts — avoiding ECB's structure leakage (Chapter 06) with zero storage overhead.

## Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">
**Definition 1 (XTS-AES Mode — IEEE 1619 / NIST SP 800-38E).** Given two independent keys $(K_1, K_2)$ (512 bits total for AES-256-XTS), for the $j$-th 16-byte block ($j = 0, 1, \dots$) in sector $i$:

1. Encrypt the sector index: $T_0 = E_{K_2}(i)$.
2. Multiply by powers of $\alpha = x$ in $\mathrm{GF}(2^{128})$ (modulo $x^{128} + x^7 + x^2 + x + 1$): $T_j = T_0 \otimes \alpha^j$.
3. Encrypt plaintext block $P_j$ to ciphertext block $C_j$:

$$C_j = E_{K_1}(P_j \oplus T_j) \oplus T_j.$$
</div>

<div class="textbook-statement" markdown="1">
**Threat model and limits of XTS-AES.** XTS-AES is designed to protect data at rest on a **lost or stolen drive** (single snapshot). Without a MAC tag, XTS-AES does **not** detect an active attacker modifying disk sectors between boots, and an adversary taking multiple snapshots can tell which 16-byte blocks changed (though not their contents).
</div>

## Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (Why XTS-AES needs TWO keys $(K_1, K_2)$ — 512 total bits for AES-256-XTS).**

| Disk configuration (LUKS / BitLocker / FileVault) | Key $K_1$ | Key $K_2$ | Total header key size |
|---|---|---|---|
| `aes-xts-plain64` (128-bit) | 128 bits | 128 bits | 256 bits |
| `aes-xts-plain64` (256-bit) | 256 bits | 256 bits | 512 bits |

Keeping $K_2$ independent of $K_1$ prevents algebraic correlations between tweak generation $E_{K_2}(i)$ and block encryption $E_{K_1}(P_j \oplus T_j)$. Thus `cryptsetup --key-size 512` with XTS provides **AES-256** security, not 512-bit security.
</div>

## Applications

- **Full-disk encryption:** **LUKS/dm-crypt** (Linux), **FileVault 2** (macOS), **BitLocker** (Windows), and Android/iOS storage encryption rely on XTS-AES (or Adiantum on entry-level phones without ARMv8 AES).
- **Cloud and TLS throughput:** pairing AES-NI with `PCLMULQDQ` (hardware $\mathrm{GF}(2^{128})$ multiplication for GHASH) lets modern web servers handle hundreds of thousands of concurrent **AES-GCM** connections with under 1–2% CPU overhead.

## Exercises and Extensions

### Tier 1: Computational

**Exercise 1.** A modern 4 KiB disk sector holds $4096$ bytes. With 16-byte AES blocks, how many blocks $P_j$ fit in one sector, and how many AES calls ($E_{K_2}$ for tweak + $E_{K_1}$ for data) encrypt one sector under XTS-AES?

<details markdown="1">
<summary>Answer</summary>

$4096 / 16 = 256$ data blocks ($j = 0 \dots 255$). That requires $1$ call to $E_{K_2}(i)$ for $T_0$ plus $256$ calls to $E_{K_1}$: $257$ AES calls total (each subsequent $T_j$ is just a 1-bit shift and conditional XOR in $\mathrm{GF}(2^{128})$).

</details>

### Tier 2: Conceptual

**Exercise 2.** Why can **AES-GCM** (AEAD) not be applied directly to each 512-byte sector on a standard block device with no extra metadata space?

<details markdown="1">
<summary>Answer</summary>

AES-GCM adds at least a 12-byte nonce and 16-byte authentication tag (28 bytes overhead) per sector, which does not fit inside a fixed 512-byte sector unless a separate integrity layer (like dm-integrity or ZFS) stores metadata elsewhere.

</details>

### Tier 3: Analytical & Proofs

**Exercise 3.** Write the XTS-AES decryption formula for $P_j$ given $C_j$, $(K_1, K_2)$, and tweak $T_j$, and verify correctness.

<details markdown="1">
<summary>Answer</summary>

Compute $T_j = E_{K_2}(i) \otimes \alpha^j$ (forward encryption), then $P_j = D_{K_1}(C_j \oplus T_j) \oplus T_j$. Verification: $D_{K_1}((E_{K_1}(P_j \oplus T_j) \oplus T_j) \oplus T_j) \oplus T_j = (P_j \oplus T_j) \oplus T_j = P_j$.

</details>

### Tier 4: Comparative & Critical Thinking

**Exercise 4.** A user configures LUKS with `--cipher aes-xts-plain64 --key-size 256` believing they enabled AES-256. Explain why this actually runs **AES-128** and why `--key-size 512` is required for AES-256.

<details markdown="1">
<summary>Answer</summary>

XTS splits the configured key evenly into two independent keys $K_1$ and $K_2$. A 256-bit key splits into two 128-bit keys (AES-128-XTS); AES-256-XTS requires 512 total key bits.

</details>

### Tier 5: Exploratory

**Exercise 5.** Study **Adiantum** (Google, 2019 — combining XChaCha12 + NH + Poly1305) designed for disk encryption on low-end Android devices lacking ARMv8 AES, and compare wide-block (whole-sector) encryption against 16-byte-block XTS-AES.

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- Hardware **AES-NI** executes AES rounds in silicon at multi-GB/s speeds in constant time, eliminating cache-timing attacks.
- **XTS-AES** uses two keys $(K_1, K_2)$ and a sector tweak to deliver length-preserving disk encryption for data at rest, though it does not provide active integrity protection.

</div>

## References

- Intel. *Intel Advanced Encryption Standard (AES) New Instructions Set*, White Paper, 2010.
- NIST. SP 800-38E, *Recommendation for Block Cipher Modes of Operation: The XTS-AES Mode for Confidentiality on Storage Devices*, 2010.
- IEEE Std 1619-2018, *Standard for Cryptographic Protection of Data on Block-Oriented Storage Devices*.
- P. Crowley, E. Biggers. "Adiantum: Length-Preserving Encryption for Entry-Level Processors". *IACR ToSC* 2018(4), 2018.
