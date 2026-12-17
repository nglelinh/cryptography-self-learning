---
layout: post
title: "Hash-Based Signatures: Lamport, WOTS+, XMSS, and SPHINCS+"
chapter: '12'
order: 7
lang: en
categories:
- chapter12
excerpt: "Post-quantum signatures built purely from hash functions: Lamport OTS, Winternitz OTS (WOTS+) with checksum protection, stateful XMSS, and stateless SPHINCS+ (FIPS 205 SLH-DSA)."
---

<div class="textbook-objectives" markdown="1">

**Learning Objectives.** After this lesson, you will be able to:

- explain **Lamport One-Time Signatures (OTS)** from one-way functions;
- describe **Winternitz OTS (WOTS+)** hash chains and why the **checksum** prevents forward-hash forgeries;
- distinguish stateful **XMSS/LMS** from stateless **SPHINCS+ (NIST FIPS 205 SLH-DSA)**.

</div>

## Opening Problem

RSA, ECDSA, and Ed25519 all fall to Shor's quantum algorithm. Can we build post-quantum digital signatures relying *solely* on hash functions like SHA-256?

**Question:** How do hash chains produce signatures, and why does WOTS+ require a checksum?

## Intuition and Exploration

1. **Lamport OTS (1979):** Secret key has $256$ pairs $(x_{i,0}, x_{i,1})$; public key has $(H(x_{i,0}), H(x_{i,1}))$. Signing reveals $x_{i, b_i}$ per message bit—$8$ KB signature, strictly one-time.
2. **Winternitz OTS (WOTS+):** Groups $4$ bits into base-16 digits $d_i \in [0, 15]$, outputting $\sigma_i = H^{d_i}(sk_i)$ against $pk_i = H^{15}(sk_i)$. Adding checksum $C = \sum (15 - d_i)$ ensures increasing any $d_i$ forces $C$ to decrease, requiring hash inversion.
3. **XMSS vs. SPHINCS+:** Merkle trees aggregate $2^h$ OTS keys (stateful XMSS/LMS). **SPHINCS+ (FIPS 205 SLH-DSA)** combines a hypertree with **FORS** few-time signatures to eliminate state entirely.

## Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">

**Definition 1 (WOTS, $w = 16$).** Split a $256$-bit digest into $64$ base-$16$ digits plus $3$ checksum digits for $C = \sum_{i=0}^{63}(15 - d_i)$ ($\ell = 67$ chains). Sign $\sigma_i = H^{d_i}(sk_i)$; verify $H^{15-d_i}(\sigma_i) = pk_i$.

</div>

## Worked Examples and Computation

<div class="textbook-example" markdown="1">

**Example 1.** With digits $(3, 10)$ ($C = 17$), bumping $d_0$ to $4$ reduces $C$ to $16$, forcing the forger to invert $H^{17}(sk_C) \to H^{16}(sk_C)$.

</div>

## Applications

**XMSS/LMS** secures hardware firmware/bootloaders with monotonic counters, while **SLH-DSA (FIPS 205)** provides conservative stateless post-quantum signatures for software and Root CAs.

## Exercises and Extensions

### Tier 1: Computational

Compute the public key and signature size (in KB) of Lamport OTS for a $256$-bit hash.

<details markdown="1">
<summary>Answer</summary>

Public key: $512 \times 32 = 16$ KB; signature: $256 \times 32 = 8$ KB.

</details>

### Tier 2: Conceptual

Why are VM snapshots hazardous for stateful XMSS/LMS keys?

<details markdown="1">
<summary>Answer</summary>

Rolling back the leaf index reuses a one-time WOTS+ key on a second message, leaking secret chain elements and enabling forgery.

</details>

### Tier 3: Analytical & Proofs

Prove that if $d_i' \ge d_i$ for all $i$ with at least one strict inequality, then $C' < C$.

<details markdown="1">
<summary>Answer</summary>

$C - C' = \sum (d_i' - d_i) \ge 1 > 0$, so $C' < C$.

</details>

### Tier 4: Comparative & Critical Thinking

How does increasing Winternitz parameter $w$ from $16$ to $256$ trade signature size for speed?

<details markdown="1">
<summary>Answer</summary>

Signature size roughly halves ($67 \to 34$ chains), while hashing work increases by $\approx 255/15 = 17\times$.

</details>

### Tier 5: Exploratory

Read how **FORS** (Forest of Random Subsets) enables stateless signing in NIST FIPS 205 (SLH-DSA).

**Additional Practice.** Run `test_hash_based_signatures()` in `labs/chapter12/test_lab12.py` and Tab 2 of Lesson 8's interactive lab.

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- Lamport and WOTS+ build signatures solely from one-way hashes, using checksums to block forward-hash forgery.
- XMSS/LMS are compact but stateful; SPHINCS+ (FIPS 205 SLH-DSA) is stateless and post-quantum secure.

</div>

## References

- L. Lamport, *Constructing Digital Signatures from a One-Way Function*, 1979.
- NIST FIPS 205, *SLH-DSA*, 2024.
