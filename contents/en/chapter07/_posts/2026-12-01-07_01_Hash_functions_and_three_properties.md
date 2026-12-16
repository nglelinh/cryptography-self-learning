---
layout: post
title: "Cryptographic Hash Functions and Their Three Properties"
chapter: '07'
order: 1
lang: en
categories:
- chapter07
excerpt: "Preimage, second-preimage, and collision resistance; implication hierarchy among them; and why the birthday bound forces at least 256-bit digests."
---

<div class="textbook-objectives" markdown="1">

**Learning Objectives.** After this lesson, you will be able to:

- state the formal definitions of preimage resistance, second-preimage resistance, and collision resistance;
- prove that collision resistance implies second-preimage resistance while constructing counterexamples to the reverse and to CR $\implies$ preimage;
- compute the $O(2^{n/2})$ birthday collision bound and explain why modern digests need $n \ge 256$ bits.

</div>

## Opening Problem

Software mirrors often publish just a 64-character hex string (256 bits)—a SHA-256 digest—to verify a 4 GB ISO image. An unkeyed hash compresses arbitrary-length files down to 256 bits, so infinitely many distinct inputs necessarily map to the exact same output.

**Question:** If collisions are mathematically guaranteed to exist by the pigeonhole principle, what does it mean for a hash function to be cryptographically secure, how do its three security properties relate, and why did 128-bit hashes like MD5 fall far below $2^{128}$ work?

## Intuition and Exploration

Although collisions *exist*, a secure hash makes them **computationally infeasible to find**:
- **Preimage resistance (one-wayness):** given $y$, it is hard to find any $x$ with $H(x) = y$ (brute force $\approx 2^n$).
- **Second-preimage resistance:** given $x_1$, it is hard to find $x_2 \ne x_1$ with $H(x_2) = H(x_1)$ (brute force $\approx 2^n$).
- **Collision resistance:** it is hard to find **any** pair $x_1 \ne x_2$ with $H(x_1) = H(x_2)$. Because the adversary chooses both $x_1$ and $x_2$ freely, the **birthday paradox** cuts collision work down to $\approx 2^{n/2}$ hashes!

## Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">
**Definition 1 (Three Security Properties of $H : \{0,1\}^* \to \{0,1\}^n$).**
1. **Preimage Resistance:** for random $x \leftarrow \{0,1\}^m$ ($m \ge n$) and $y = H(x)$, no PPT adversary finds $x'$ with $H(x') = y$ except with negligible probability.
2. **Second-Preimage Resistance:** for random $x_1 \leftarrow \{0,1\}^m$, no PPT adversary finds $x_2 \ne x_1$ with $H(x_2) = H(x_1)$ except with negligible probability.
3. **Collision Resistance:** no PPT adversary finds any $x_1 \ne x_2$ with $H(x_1) = H(x_2)$ except with negligible probability.
</div>

<div class="textbook-theorem" markdown="1">
**Proposition 1 (Implication Hierarchy).** Every **collision-resistant** hash function is automatically **second-preimage resistant** (for input domains larger than the output). However, collision resistance does *not* necessarily imply preimage resistance.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Suppose $\mathcal{A}$ breaks second-preimage resistance: given $x_1 \leftarrow \{0,1\}^{n+1}$, $\mathcal{A}$ outputs $x_2 \ne x_1$ with $H(x_2) = H(x_1)$. Then $(x_1, x_2)$ is directly a valid collision! Conversely, define $H^*(x) = (0 \parallel x)$ if $\lvert x \rvert = n$, and $(1 \parallel H(x))$ otherwise (for collision-resistant $H$): $H^*$ remains collision-resistant yet is trivially invertible on every output starting with $0$.
</div>

## Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (Birthday Thresholds: MD5, SHA-1, SHA-256).**
- **MD5 ($n = 128$ bits):** generic birthday bound is $2^{64}$ (and cryptanalysis cut it to $2^{18}$!).
- **SHA-1 ($n = 160$ bits):** generic birthday bound is $2^{80}$ (broken by SHAttered in 2017 at $\approx 2^{63.1}$).
- **SHA-256 ($n = 256$ bits):** generic birthday bound is $2^{128}$ hashes—delivering full 128-bit collision resistance and 256-bit preimage resistance.
</div>

## Applications

- **Hash-then-Sign Digital Signatures:** Instead of signing a 100 MB file directly with RSA/ECDSA, sign $h = H(m)$. If $H$ lacks collision resistance, an attacker generates $m_{\text{benign}} \ne m_{\text{evil}}$ with $H(m_{\text{benign}}) = H(m_{\text{evil}})$, gets a signature on $m_{\text{benign}}$, and transfers it to $m_{\text{evil}}$!
- **File Integrity & Content Addressing:** SHA-256 serves as a compact cryptographic fingerprint for software releases, container images, and blockchain transactions.

## Exercises and Extensions

### Tier 1: Computational

**Exercise 1.** For a hash function with $n = 96$-bit digests, estimate the approximate number of hash evaluations needed for a $50\%$ birthday collision versus finding a single preimage.

<details markdown="1">
<summary>Solution</summary>

Birthday collision takes $\approx 2^{96/2} = 2^{48} \approx 2.8 \times 10^{14}$ hashes; preimage search takes $\approx 2^{96} \approx 7.9 \times 10^{28}$ hashes.

</details>

### Tier 2: Conceptual

**Exercise 2.** In Hash-then-Sign digital signatures, suppose $H$ remains perfectly *preimage-resistant* yet its **collision resistance is broken**. How can an attacker forge a signature on a malicious document?

<details markdown="1">
<summary>Solution</summary>

The attacker crafts two documents with $H(m_1) = H(m_2)$ (an innocent contract $m_1$ and a fraudulent transfer $m_2$), gets the victim to sign $m_1$, and attaches that exact signature to $m_2$ since both share the identical digest.

</details>

### Tier 3: Analytical & Proofs

**Exercise 3.** Let $H : \{0,1\}^* \to \{0,1\}^{256}$ be collision-resistant. Explain why truncating it to $H'(m) = H(m)[0:128]$ lowers collision resistance to $\approx 2^{64}$ work, and why $x \bmod 2^n$ is not collision-resistant even though its outputs are uniformly distributed.

<details markdown="1">
<summary>Solution</summary>

Truncating to 128 bits shrinks the output space to $2^{128}$, so the birthday bound drops to $\approx 1.18 \cdot 2^{64}$ evaluations. For $x \bmod 2^n$, picking $x_1 = 0$ and $x_2 = 2^n$ produces an instant $O(1)$ collision.

</details>

### Tier 4: Comparative & Critical Thinking

**Exercise 4.** Why is **preimage resistance** the primary property for stored password digests (`H(password)`), yet why is raw fast `SHA-256` still **unsafe** for password storage?

<details markdown="1">
<summary>Solution</summary>

An attacker stealing a database has the digest $y$ and wants the original password $x$ (a preimage). However, human passwords have low entropy, so GPUs evaluating billions of fast SHA-256 hashes per second crack dictionaries rapidly—requiring **salted, memory-hard password hashes like Argon2id** (Lesson 07.05).

</details>

### Tier 5: Exploratory

**Exercise 5.** Look up **Chosen-Prefix Collision Attacks** (fixing distinct prefixes $P_1 \ne P_2$ and searching for suffixes $S_1, S_2$ with $H(P_1 \parallel S_1) = H(P_2 \parallel S_2)$) and how they broke real MD5 and SHA-1 certificate authorities.

**Additional Practice.**

**Exercise 6.** Use Tab 1 of `hash_mac_merkle_lab.html` (Lesson 07.07) to test SHA-256's avalanche effect when changing 1 character: roughly what percentage of the 256 output bits flip?

<details markdown="1">
<summary>Solution</summary>

Roughly $128 / 256$ bits ($50\%$) flip unpredictably on any 1-bit or 1-character change.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- Cryptographic hashes require **preimage resistance**, **second-preimage resistance**, and **collision resistance**.
- Collision resistance implies second-preimage resistance, though not necessarily preimage resistance in contrived constructions.
- Because of the $O(2^{n/2})$ birthday bound, modern hashes require at least **256-bit** outputs for 128-bit collision security.

</div>

## References

- J. Katz, Y. Lindell. *Introduction to Modern Cryptography*, 3rd ed., CRC Press, 2020, Chapter 6.
- D. Boneh, V. Shoup. *A Graduate Course in Applied Cryptography*, draft v0.6, Chapter 8.
- NIST FIPS 180-4. *Secure Hash Standard (SHS)*, 2015.
