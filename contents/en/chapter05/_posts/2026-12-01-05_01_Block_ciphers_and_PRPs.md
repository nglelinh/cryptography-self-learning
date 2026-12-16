---
layout: post
title: "Block Ciphers and Keyed Pseudorandom Permutations"
chapter: '05'
order: 1
lang: en
categories:
- chapter05
excerpt: "A block cipher is a keyed family of invertible permutations on n-bit blocks modeled as a strong PRP; this lesson covers Shannon's confusion–diffusion principles, SPN architecture, and block-size bounds."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson, you will be able to:

- formally define a block cipher as a keyed permutation $E_K : \{0, 1\}^n \to \{0, 1\}^n$ and model its security as a **strong pseudorandom permutation** (strong PRP);
- explain Claude Shannon's two principles of **confusion** and **diffusion**;
- distinguish the two foundational architectures: Substitution–Permutation Networks (**SPN**) and **Feistel** networks;
- analyze why block size $n$ (64-bit vs. 128-bit) matters under the $2^{n/2}$ birthday bound.

</div>

## Opening Problem

In Chapter 04, stream ciphers generated a continuous keystream to XOR with data. Many cryptographic protocols, however, need a more versatile building block: an invertible transformation mapping a fixed 128-bit block to a 128-bit block such that flipping any single input or key bit flips roughly half of all output bits.

**Question:** How do we formally define the security of a **block cipher**, and how can we build one from elementary operations so that it is fast yet indistinguishable from a truly random permutation?

## Intuition and Exploration

A block cipher with block size $n$ and key length $k$ assigns each key $K \in \{0, 1\}^k$ a bijection $E_K : \{0, 1\}^n \to \{0, 1\}^n$ with inverse $D_K = E_K^{-1}$. There are $(2^n)!$ bijections on $\{0, 1\}^n$ — far too many to store as lookup tables. Instead, a block cipher selects $2^k$ permutations from that universe so that no adversary without $K$ can distinguish $E_K$ from a uniformly random permutation.

In 1949, Claude Shannon proposed two guiding principles for building strong ciphers by iterating simple rounds:

- **Confusion:** make the relationship between key and ciphertext as complex and nonlinear as possible (typically via **S-boxes**).
- **Diffusion:** spread the influence of every plaintext and key bit across all ciphertext bits (via bit permutations or linear mixing such as AES's `ShiftRows` + `MixColumns`).

## Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">
**Definition 1 (Block Cipher and Strong PRP).** A **block cipher** with key length $k$ and block length $n$ is a pair of efficient algorithms $(E, D)$ such that for every $K \in \{0, 1\}^k$, $E_K : \{0, 1\}^n \to \{0, 1\}^n$ is a bijection with $D_K(E_K(x)) = x$ for all $x \in \{0, 1\}^n$.

$(E, D)$ is a **strong pseudorandom permutation** (strong PRP) if for every polynomial-time distinguisher $\mathcal{D}$ given both forward and inverse oracles:

$$\mathrm{Adv}^{\mathsf{sprp}}_E(\mathcal{D}) = \Big\lvert \Pr_{K \leftarrow \{0,1\}^k}\!\big[\mathcal{D}^{E_K(\cdot), D_K(\cdot)} = 1\big] - \Pr_{\pi \leftarrow \mathrm{Perm}_n}\!\big[\mathcal{D}^{\pi(\cdot), \pi^{-1}(\cdot)} = 1\big] \Big\rvert$$

is negligible, where $\mathrm{Perm}_n$ is the set of all bijections on $\{0, 1\}^n$.
</div>

<div class="textbook-definition" markdown="1">
**Definition 2 (Substitution–Permutation Network — SPN).** An $r$-round SPN on an $n$-bit state applies three layers per round:

1. **Key Mixing:** $x \leftarrow x \oplus K_i$.
2. **Substitution:** split $x$ into small chunks (4 or 8 bits) and pass each through a bijective nonlinear S-box.
3. **Permutation / Linear Diffusion:** permute bits or multiply by an invertible matrix over a finite field.

A final key-whitening XOR with $K_r$ follows the last round so an adversary cannot trivially invert the final S-box layer.
</div>

<div class="textbook-statement" markdown="1">
**Block-size rule.** Under standard modes (CBC, CTR, GCM), an $n$-bit block cipher should encrypt at most roughly $2^{n/2}$ blocks per key due to the **PRP/PRF switching lemma** (Lesson 03.03): after $q$ blocks, output collisions occur with probability $\approx q^2 / 2^{n+1}$. For $n = 64$ (DES, 3DES), $2^{32}$ blocks is only $32\text{ GiB}$ — enabling the Sweet32 attack. For $n = 128$ (AES), $2^{64}$ blocks is $256\text{ exabytes}$.
</div>

## Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (Block size and the Sweet32 threshold).**

| Cipher | Block size $$n$$ | Key length $$k$$ | Birthday threshold $$2^{n/2}$$ blocks | Data volume |
|---|---|---|---|---|
| DES | 64 bits (8 B) | 56 bits | $$2^{32}$$ blocks | 32 GiB |
| 3DES | 64 bits (8 B) | 112 / 168 bits | $$2^{32}$$ blocks | 32 GiB |
| AES-128 | 128 bits (16 B) | 128 bits | $$2^{64}$$ blocks | $$2^{68}$$ bytes (256 EiB) |

Even though 3DES enlarges the key to 112/168 bits, its 64-bit block size remains vulnerable to Sweet32 on long-lived connections.
</div>

## Applications

Block ciphers are the workhorse primitive of symmetric cryptography: from a single secure block cipher like AES, we construct authenticated encryption (AES-GCM, AES-CCM), message authentication codes (CMAC), deterministic random bit generators (CTR_DRBG), and hash compression functions (Davies–Meyer, Chapter 07).

## Exercises and Extensions

### Tier 1: Computational

**Exercise 1.** How many bijections exist on $n = 3$-bit blocks? If a 3-bit block cipher has a $k = 4$-bit key, what percentage of all permutations can it represent?

<details markdown="1">
<summary>Answer</summary>

There are $(2^3)! = 8! = 40\,320$ bijections. A 4-bit key selects at most $2^4 = 16$ of them, or $16 / 40\,320 \approx 0.0397\%$.

</details>

### Tier 2: Conceptual

**Exercise 2.** Why must every S-box in an SPN be a **bijection**, whereas the round function $F$ in a Feistel network (Lesson 05.02) need not be invertible?

<details markdown="1">
<summary>Answer</summary>

SPN decryption directly applies the inverse of each layer in reverse order, so $S^{-1}$ must exist. Feistel decryption runs the exact same forward function $F$ (merely reversing round keys), so $F$ never needs to be inverted.

</details>

### Tier 3: Analytical & Proofs

**Exercise 3.** Prove that omitting the final key-whitening step $K_r$ at the end of an SPN (leaving $y = P(S(x_{r-1}))$) makes the last $S$ and $P$ layers contribute **zero security**.

<details markdown="1">
<summary>Answer</summary>

Because $P$ and $S$ are public and invertible, any adversary can compute $x_{r-1} = S^{-1}(P^{-1}(y))$ on every ciphertext $y$ without knowing the key, reducing the cipher to one fewer round.

</details>

### Tier 4: Comparative & Critical Thinking

**Exercise 4.** Why does **strong PRP** security imply ordinary **PRP** security, while the converse does not hold in general?

<details markdown="1">
<summary>Answer</summary>

A strong PRP adversary receives both $E_K$ and $D_K$ oracles (CCA-like), strictly more power than a PRP adversary with $E_K$ alone (CPA-like). Some constructions (such as a 3-round Luby–Rackoff Feistel cipher) are secure PRPs yet trivially distinguishable with a decryption oracle.

</details>

### Tier 5: Exploratory

**Exercise 5.** Look up the **Even–Mansour** theorem (1997): given a single public random permutation $P$ and two independent keys $(K_1, K_2)$, the construction $E_{K_1, K_2}(x) = P(x \oplus K_1) \oplus K_2$ already achieves security up to $2^{n/2}$ queries. How does this clarify modern permutation-based cipher design?

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- A block cipher is a keyed permutation $E_K : \{0, 1\}^n \to \{0, 1\}^n$, modeled as a **strong PRP**.
- Iterating Shannon's confusion (nonlinear S-boxes) and diffusion (linear mixing) builds an SPN.
- A 128-bit block size is the modern baseline to avoid $2^{n/2}$ birthday collisions (Sweet32 on 64-bit blocks).

</div>

## References

- J. Katz, Y. Lindell. *Introduction to Modern Cryptography*, 3rd ed., CRC Press, 2020, Chapter 6.
- C. E. Shannon. "Communication Theory of Secrecy Systems". *Bell System Technical Journal* 28(4), 1949.
- K. Bhargavan, G. Leurent. "On the Practical (In-)Security of 64-bit Block Ciphers: Collision Attacks on HTTP over TLS and OpenVPN" (Sweet32). *ACM CCS 2016*.
