---
layout: post
title: "The Sponge Construction, SHA-3, and BLAKE2/BLAKE3"
chapter: '07'
order: 3
lang: en
categories:
- chapter07
excerpt: "The two-phase Absorb–Squeeze sponge model of Keccak/SHA-3, the role of rate r and capacity c, immunity to length extension, SHAKE XOFs, and parallel BLAKE3."
---

<div class="textbook-objectives" markdown="1">

**Learning Objectives.** After this lesson, you will be able to:

- describe the **Absorb** and **Squeeze** phases of the Sponge construction;
- distinguish the rate $r$ and secret capacity $c$, and state the Bertoni et al. $2^{c/2}$ security bound;
- explain why SHA-3 is completely immune to length-extension attacks, how XOFs (`SHAKE128/256`) work, and why `BLAKE3`'s Merkle tree enables massive parallelism.

</div>

## Opening Problem

Merkle–Damgård has two structural drawbacks: it exposes the entire internal state (causing length extension) and cannot naturally stretch outputs beyond its fixed state width (256 bits). When NIST ran the **SHA-3 competition (2007–2012)** following cracks in MD5 and SHA-1, the winning design **Keccak** introduced a fundamentally different paradigm: the **Sponge construction**.

**Question:** How does the Sponge construction separate "speed" ($r$) from "security" ($c$) to both resist length-extension attacks and produce arbitrary-length outputs (XOF)?

## Intuition and Exploration

Picture Keccak's $b = r + c$-bit internal state ($b = 1600$ bits) as a sponge:
- The top **$r$ bits (rate)** interface with the outside world: during **Absorb**, each $r$-bit message block is XORed into the top $r$ bits and passed through the public permutation $f$ (Keccak-$p[1600]$); during **Squeeze**, $r$ bits are read from the top and $f$ is re-applied to squeeze out as many bits as desired!
- The bottom **$c$ bits (capacity)** **are never exposed directly or XORed with input**. Because an attacker never observes all $1600$ bits of state (only $r$ or fewer output bits), length extension becomes impossible!

## Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">
**Definition 1 (Sponge Construction — Bertoni, Daemen, Peeters, Van Assche).** Given a permutation $f : \{0,1\}^b \to \{0,1\}^b$ with $b = r + c$, pad message $m$ into $r$-bit blocks $m_1, \dots, m_\ell$:
1. **Absorb:** initialize $S = 0^b$. For each $i = 1, \dots, \ell$: XOR $m_i$ into the first $r$ bits of $S$, then update $S \leftarrow f(S)$.
2. **Squeeze:** extract the first $r$ bits of $S$ into the output; while fewer than $d$ output bits have been collected, update $S \leftarrow f(S)$ and extract another $r$ bits.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Sponge Indifferentiability — 2008).** If $f$ is an ideal random permutation on $b = r + c$ bits, the Sponge construction is indifferentiable from a Random Oracle against any adversary making fewer than $O(2^{c/2})$ queries to $f$—regardless of $r$!
</div>

<div class="textbook-statement" markdown="1">
**NIST FIPS 202 Standard Parameters (2015).** All use $b = 1600$ bits:
- **SHA3-256:** $c = 512$, $r = 1088$ bits $\implies$ $2^{512/2} = 2^{256}$ preimage and $2^{128}$ collision security.
- **SHA3-512:** $c = 1024$, $r = 576$ bits $\implies$ $2^{256}$ collision security.
- **SHAKE128 / SHAKE256 (XOF):** extendable-output functions widely used in post-quantum cryptography (ML-KEM, ML-DSA).
</div>

## Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (Speed–Security Trade-off via $(r, c)$).** With $b = 1600$ bits fixed:
- `SHA3-256` ($c = 512, r = 1088$): each call to $f$ absorbs $1088 / 8 = 136$ bytes.
- `SHA3-512` ($c = 1024, r = 576$): each call to $f$ absorbs only $576 / 8 = 72$ bytes (nearly twice as slow), trading throughput for a hidden capacity $c = 1024$ yielding $2^{512}$ generic / $2^{256}$ collision security.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (BLAKE2 and BLAKE3).** In pure software on general CPUs, **SHA-3** is slower than hardware-accelerated SHA-256 (SHA-NI). **BLAKE2b/BLAKE2s** (RFC 7693, used in WireGuard, Linux kernel, Argon2) builds on the ChaCha core to beat software SHA-256, while **BLAKE3 (2020)** arranges 1 KiB chunks into a **binary Merkle tree**, enabling SIMD (AVX-512) and multi-threaded hashing past 10 GB/s!
</div>

## Applications

- **XOFs in Post-Quantum Cryptography:** `SHAKE128` and `SHAKE256` are core building blocks in **ML-KEM (Kyber)** and **ML-DSA (Dilithium)** to expand short seeds into full polynomial matrices over $\mathbb{Z}_q[X]/(X^{256}+1)$.
- **KMAC & TupleHash (NIST SP 800-185):** Because the sponge is immune to length extension, `SHA-3(key || msg)` (standardized as `KMAC`) serves directly as a single-pass MAC without needing HMAC's double-hash wrapper!

## Exercises and Extensions

### Tier 1: Computational

**Exercise 1.** When using `SHAKE128` ($b = 1600, c = 256, r = 1344$ bits) to generate a $1{,}000$-byte keystream, how many calls to the Keccak-$p[1600]$ permutation are required during the Squeeze phase?

<details markdown="1">
<summary>Solution</summary>

Each squeeze block yields $r = 1344\text{ bits} = 168$ bytes. The first block is ready right after absorbing, so reaching $1{,}000$ bytes requires $\lceil (1000 - 168)/168 \rceil = \lceil 832 / 168 \rceil = 5$ permutation calls in the squeeze phase (6 extracted $r$-bit blocks total).

</details>

### Tier 2: Conceptual

**Exercise 2.** Why does the security of the Sponge construction collapse completely if we set $c = 0$ (i.e., $r = b = 1600$), even when the permutation $f$ is cryptographically strong?

<details markdown="1">
<summary>Solution</summary>

When $c = 0$, $r = b$, meaning the output $H(m)$ reveals the **entire internal state** $S$! Because $f$ is a public invertible permutation ($f^{-1}$ is efficiently computable under Kerckhoffs's principle), an attacker simply applies $f^{-1}$ backward to invert hashes or craft collisions in $O(1)$ time. A nonzero hidden capacity $c > 0$ is what prevents inverting $f$.

</details>

### Tier 3: Analytical & Proofs

**Exercise 3.** Explain why an attacker cannot mount a length-extension attack on `SHA3-256(key || msg)` even if they know `len(key)` and the entire 256-bit digest.

<details markdown="1">
<summary>Solution</summary>

To continue absorbing, the attacker needs the full 1600-bit sponge state prior to applying $f$. However, `SHA3-256` reveals only **256 bits** out of 1600 (the remaining 1344 bits—including the 512-bit capacity $c$—stay completely hidden). Since those 1344 hidden bits cannot be recovered from the 256-bit output, length extension is blocked.

</details>

### Tier 4: Comparative & Critical Thinking

**Exercise 4.** Compare **SHA-256**, **SHA3-256**, and **BLAKE3** when selecting a hash for: (a) fast integrity checksums of a 10 GB file on a multi-core NVMe server; (b) seed expansion in post-quantum ML-KEM.

<details markdown="1">
<summary>Solution</summary>

(a) **BLAKE3** dominates thanks to its binary Merkle tree structure enabling full SIMD and multi-core parallelism (several times faster than sequential SHA-256 and SHA3-256). (b) **SHAKE128/256** (SHA-3 family) is a standardized NIST XOF that emits arbitrary-length outputs natively without an HMAC/HKDF loop.

</details>

### Tier 5: Exploratory

**Exercise 5.** Look up **Domain Separation** (bit suffixes `01` for SHA-3 vs. `1111` for SHAKE) in NIST FIPS 202, which ensures that `SHA3-256(m)` and `SHAKE256(m, 256)` produce completely independent outputs from the same Keccak-$p[1600]$ permutation.

**Additional Practice.**

**Exercise 6.** Use Python 3's standard `hashlib` module to compare `hashlib.sha3_256(b"abc").hexdigest()` and `hashlib.shake_128(b"abc").hexdigest(32)` and verify they differ completely.

<details markdown="1">
<summary>Solution</summary>

`sha3_256(b"abc")` starts with `3a985da7...`, whereas `shake_128(b"abc").hexdigest(32)` starts with `5881092d...`.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- The Sponge construction (Keccak / SHA-3) applies a public permutation $f$ over $b = r + c$ bits in two phases: **Absorb** and **Squeeze**.
- The hidden capacity $c$ guarantees $2^{c/2}$ security and conceals internal state, eliminating length-extension attacks.
- XOFs (`SHAKE128/256`) produce arbitrary-length outputs, while `BLAKE3` uses a Merkle tree for massive parallel speed.

</div>

## References

- G. Bertoni, J. Daemen, M. Peeters, G. Van Assche. "On the Indifferentiability of the Sponge Construction", *EUROCRYPT 2008*.
- NIST FIPS 202. *SHA-3 Standard: Permutation-Based Hash and Extendable-Output Functions*, 2015.
- J.-P. Aumasson et al. *BLAKE3: One Function, Fast Everywhere*, 2020.
