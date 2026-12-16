---
layout: post
title: "3DES, Brute Force, and Meet-in-the-Middle"
chapter: '05'
order: 3
lang: en
categories:
- chapter05
excerpt: "Why double encryption (Double-DES) only raises security from 56 to 57 bits under meet-in-the-middle, how 3DES-EDE reaches 112-bit key security, and why 3DES still gives way to AES."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson, you will be able to:

- explain the **meet-in-the-middle** attack breaking Double-DES in $O(2^{57})$ time instead of $2^{112}$;
- describe **3DES** in EDE form ($E_{K_3}(D_{K_2}(E_{K_1}(x)))$) and why E-D-E was chosen over E-E-E for backward compatibility;
- analyze the 112-bit effective key security of three-key 3DES (and why it is not 168 bits);
- explain why 3DES has been phased out of modern standards (slow speed and 64-bit Sweet32 block collisions).

</div>

## Opening Problem

As DES's 56-bit key grew vulnerable in the 1980s, the most natural engineering instinct was: *"Just encrypt twice with two independent keys $K_1, K_2$ for $56 + 56 = 112$ bits of security!"*

**Question:** Why does **Double-DES** ($y = E_{K_2}(E_{K_1}(x))$) achieve only about **57 bits** of security rather than 112 bits, and how many encryptions are needed to truly reach 112 bits?

## Intuition and Exploration

Double encryption exposes a **middle state** $z = E_{K_1}(x) = D_{K_2}(y)$. Rather than looping over all $2^{56} \times 2^{56} = 2^{112}$ pairs $(K_1, K_2)$, an attacker works inward from both ends $(x, y)$:

1. From $x$, compute $z = E_{K_1}(x)$ for all $2^{56}$ keys $K_1$ and store $(z, K_1)$ in a hash table.
2. From $y$, compute $z' = D_{K_2}(y)$ for each $K_2$ and look up $z'$ in the table.

Every collision $z = z'$ yields a candidate pair $(K_1, K_2)$, which is tested on a second known plaintext–ciphertext pair $(x_2, y_2)$ to discard false positives. Total work is roughly $2 \cdot 2^{56} = 2^{57}$ evaluations!

## Formal Definitions and Main Results

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Meet-in-the-Middle Attack on Double Encryption — Diffie–Hellman 1977).** For a block cipher $E$ with $k$-bit key and $n$-bit block, double encryption $E^{(2)}_{K_1, K_2}(x) = E_{K_2}(E_{K_1}(x))$ can be broken from $t$ known plaintext–ciphertext pairs in $O(2^k)$ time and $O(2^k)$ memory. The expected number of false-positive key pairs surviving $t$ checks is roughly $2^{2k - tn}$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Building the table for $x_1$ costs $2^k$ encryptions and $O(2^k)$ storage; scanning $y_1$ costs at most $2^k$ decryptions. Each of the $2^{2k}$ key pairs matches on $(x_1, y_1)$ with probability $2^{-n}$, leaving $\approx 2^{2k - n}$ false candidates. Checking $t$ independent pairs reduces false candidates to $2^{2k - tn}$. For DES ($k = 56, n = 64$), $t = 2$ gives $2^{112 - 128} = 2^{-16} \ll 1$, uniquely pinpointing the true key pair.
</div>

<div class="textbook-definition" markdown="1">
**Definition 1 (Triple-DES — 3DES-EDE).** Given three DES keys $(K_1, K_2, K_3)$ (168 effective bits total), **3DES** is defined as:

$$E^{\text{3DES}}_{K_1, K_2, K_3}(x) = E_{K_3}\!\Big(D_{K_2}\!\big(E_{K_1}(x)\big)\Big).$$

Setting $K_1 = K_2 = K_3 = K$ reduces 3DES to single DES $E_K(x)$, preserving backward compatibility with legacy hardware.
</div>

<div class="textbook-statement" markdown="1">
**Effective security of 3DES.** A meet-in-the-middle split places $E_{K_1}$ on one side ($2^{56}$ memory) and $D_{K_3} \circ E_{K_2}$ on the other ($2^{112}$ time), capping three-key 3DES at **112 bits of key security** (not 168), while running three times slower than DES and keeping a 64-bit block size (Sweet32). NIST deprecated 3DES for new applications (SP 800-131A).
</div>

## Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (False-positive count for Double-DES).** With $k = 56$ and $n = 64$:

| Known pairs $$(x_i, y_i)$$ | Expected false key pairs $$2^{112 - 64t}$$ |
|---|---|
| $$t = 1$$ | $$2^{48} \approx 2.8 \times 10^{14}$$ candidates |
| $$t = 2$$ | $$2^{-16} \approx 0.000015$$ (unique true key) |

Just **2 known pairs** (16 bytes) eliminate all false positives.
</div>

## Applications

Time–memory tradeoffs and **meet-in-the-middle** techniques reach far beyond DES, powering Shanks's Baby-step Giant-step discrete logarithm algorithm (Chapter 09), subset-sum solvers, and security analysis of multi-layer ciphers.

## Exercises and Extensions

### Tier 1: Computational

**Exercise 1.** A toy block cipher has $k = 16$-bit keys and $n = 16$-bit blocks. How many cipher evaluations does meet-in-the-middle take on double encryption, and how many pairs $(x_i, y_i)$ are needed to expect fewer than 1 false positive?

<details markdown="1">
<summary>Answer</summary>

Time is $2 \cdot 2^{16} = 2^{17} = 131\,072$ evaluations. False positives scale as $2^{32 - 16t}$: $t = 2$ leaves $\approx 1$ false candidate, so $t = 3$ pairs ($2^{-16} \ll 1$) uniquely identify the key.

</details>

### Tier 2: Conceptual

**Exercise 2.** Why does 3DES use **Encrypt–Decrypt–Encrypt** (EDE) rather than **Encrypt–Encrypt–Encrypt** (EEE)? Does EDE weaken security compared to EEE?

<details markdown="1">
<summary>Answer</summary>

EDE allows $K_1 = K_2 = K_3 = K$ to collapse cleanly to single DES $E_K(x)$ for backward compatibility. Because $D_{K_2}$ is just as strong a PRP as $E_{K_2}$, EDE and EEE have identical security when keys are independent.

</details>

### Tier 3: Analytical & Proofs

**Exercise 3.** Show that if DES formed a **group** under functional composition (for every $K_1, K_2$ there exists $K_3$ with $E_{K_2}(E_{K_1}(x)) = E_{K_3}(x)$), then both Double-DES and 3DES would add zero security. (Campbell & Wiener 1992 proved DES is **not** a group.)

<details markdown="1">
<summary>Answer</summary>

If $\{E_K\}$ were closed under composition, any cascade $E_{K_m} \circ \dots \circ E_{K_1}$ would equal a single DES key $E_{K^*}$, allowing recovery via a single $2^{56}$ brute-force search.

</details>

### Tier 4: Comparative & Critical Thinking

**Exercise 4.** Even though three-key 3DES has 112-bit key security, why did NIST require financial systems and TLS to migrate to AES-128?

<details markdown="1">
<summary>Answer</summary>

Two reasons: (1) its 64-bit block size suffers birthday collisions after $2^{32}$ blocks ($\approx 32\text{ GiB}$, Sweet32); (2) triple DES is slow in software compared to AES, especially on CPUs with AES-NI.

</details>

### Tier 5: Exploratory

**Exercise 5.** Study Ron Rivest's **DESX** construction ($E_{K, K_1, K_2}(x) = K_2 \oplus \mathrm{DES}_K(x \oplus K_1)$) and analyze how pre-/post-whitening boosts brute-force resistance without running DES three times.

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- Meet-in-the-middle breaks double encryption in $O(2^k)$ time and memory, leaving Double-DES at ~57-bit security.
- 3DES-EDE achieves 112-bit key security with DES backward compatibility, yet remains constrained by 64-bit blocks (Sweet32) and low speed.

</div>

## References

- W. Diffie, M. E. Hellman. "Exhaustive Cryptanalysis of the NBS Data Encryption Standard". *Computer* 10(6), 1977.
- K. W. Campbell, M. J. Wiener. "DES is Not a Group". *CRYPTO 1992*, LNCS 740, Springer, 1993.
- NIST. SP 800-131A Rev. 2, *Transitioning the Use of Cryptographic Algorithms and Key Lengths*, 2019.
