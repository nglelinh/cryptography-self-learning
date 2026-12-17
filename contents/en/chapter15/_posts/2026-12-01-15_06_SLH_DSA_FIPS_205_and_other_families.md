---
layout: post
title: "SLH-DSA (FIPS 205 / SPHINCS+) and Other Families"
chapter: '15'
order: 6
lang: en
categories:
- chapter15
excerpt: "Stateless hash-based signatures SLH-DSA (FIPS 205), comparison with lattice signatures, and backup PQC families."
---

<div class="textbook-objectives" markdown="1">

**Learning Objectives.** After this lesson, you will be able to:

- explain why **SLH-DSA (FIPS 205)** offers the most conservative security assumption (hashes only);
- describe how the **hypertree + FORS + WOTS+** design avoids mutable state;
- distinguish backup PQC families: **code-based**, **hash-based**, and **isogeny-based**.

</div>

## Opening Problem

Both ML-KEM and ML-DSA rest on lattice assumptions. To hedge against an unexpected lattice breakthrough, cryptography relies on **SLH-DSA**, whose security depends solely on standard hash functions like SHA-256/SHAKE256.

## Intuition and Discovery

Unlike stateful schemes (XMSS/LMS) that risk catastrophic key exposure upon VM rollback, **SLH-DSA** uses a massive stateless hypertree selecting leaves pseudorandomly from the message digest.

## Definitions and Main Results

| Parameter Set | Public Key | Signature | Speed | Best Fit |
| :--- | :--- | :--- | :--- | :--- |
| **SLH-DSA-128s** | $32$ B | $7856$ B | Slower | Firmware, Root CAs |
| **SLH-DSA-128f** | $32$ B | $17\,088$ B | Faster | Frequent signing |
| **SLH-DSA-256s** | $64$ B | $29\,792$ B | Slow | Ultra-long-term roots |

Other PQC families include **code-based** (*Classic McEliece*, *HQC* selected as NIST's backup KEM in 2025) and **isogeny-based** (under research after SIKE was broken in 2022).

## Worked Example

`SLH-DSA-128s` needs only a **$32$-byte public key** (matching Ed25519), which fits effortlessly in tiny embedded bootloaders even though signatures are $7.8$ KB.

## Applications

SLH-DSA excels for conservative root CAs, secure boot firmware signing, and long-lived archival verification.

## Exercises and Extensions

### Tier 1: Computational

How many times larger is an `SLH-DSA-128f` signature ($17\,088$ B) than `ML-DSA-44` ($2420$ B) and ECDSA P-256 ($64$ B)?

<details markdown="1">
<summary>Hint / Solution</summary>
Roughly $7.06\times$ ML-DSA-44 and $267\times$ ECDSA P-256.
</details>

### Tier 2: Proof / Application

Why is VM rollback catastrophic for **stateful** hash-based signatures (XMSS/LMS)?

<details markdown="1">
<summary>Hint / Solution</summary>
Reusing the same one-time WOTS+ leaf on two distinct messages leaks secret key chains and enables forgery.
</details>

### Tier 3: Analysis

Why did NIST select **HQC** as a backup KEM alongside **ML-KEM**?

<details markdown="1">
<summary>Hint / Solution</summary>
HQC relies on decoding random error-correcting codes — mathematically independent of Module-LWE.
</details>

### Tier 4: Practice / Coding

Build a side-by-side summary table comparing FIPS 203, 204, and 205 (assumption, primitive, key size, output size).

<details markdown="1">
<summary>Hint / Solution</summary>
ML-KEM (Module-LWE), ML-DSA (Module-LWE/SIS), SLH-DSA (Hash functions only).
</details>

### Tier 5: Exploratory

Summarize the 2022 classical break of **SIKE** and what it teaches about cryptographic agility.

**Additional Practice.**

1. Why are `-s` variants smaller yet slower than `-f` variants in SLH-DSA?
2. Name one scenario where stateful **LMS/XMSS** is still preferable to SLH-DSA.

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- **SLH-DSA (FIPS 205)** is stateless and relies solely on cryptographic hash functions.
- Tiny public keys ($32$–$64$ B) trade off against large signatures ($7.8$–$29.8$ KB).
- Maintaining diverse families (**lattices, hashes, codes**) guards against unexpected breaks.

</div>

## References

- NIST FIPS 205 (2024). *SLH-DSA Standard*.
