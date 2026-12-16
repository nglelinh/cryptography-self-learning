---
layout: post
title: "Modern Applications: RSA-CRT, Curve25519 over F_p, and PQC NTT"
chapter: '08'
order: 10
lang: en
categories:
- chapter08
excerpt: "Bringing all Chapter 08 number-theoretic and algebraic tools together in production: RSA-CRT keygen, constant-time F_{2^{255}-19} arithmetic, and ML-KEM NTT polynomial multiplication."
---

<div class="textbook-objectives" markdown="1">

**Learning Objectives.** After this lesson, you will be able to:

- combine Extended Euclid, Miller–Rabin, and CRT into a complete **RSA-CRT** key-generation and decryption pipeline;
- explain how **Curve25519 / Ed25519** exploits the special prime $p = 2^{255} - 19$ for both speed and timing-attack resistance;
- describe the role of modular arithmetic and the **Number Theoretic Transform (NTT)** in post-quantum **ML-KEM (Kyber)**.

</div>

## Opening Problem

Throughout Chapter 08 we built five mathematical tools: Extended Euclid, cyclic groups, Fermat–Euler, CRT, Miller–Rabin, and finite fields. In a real TLS 1.3 connection or cryptocurrency transaction, these tools do not operate in isolation—they interlock inside high-speed cryptographic engines!

**Question:** How do production cryptosystems (RSA-2048, Ed25519, and post-quantum ML-KEM) assemble Chapter 08's theorems into fast, constant-time engines?

## Intuition and Exploration

Each generation of public-key cryptography chooses an optimal algebraic terrain:
1. **RSA:** Combines **Miller–Rabin** (finding $p, q$), **Extended Euclid** (computing $d = e^{-1} \bmod \varphi(n)$ and $q_{\text{inv}} = q^{-1} \bmod p$), and **CRT** (~4× decryption speedup).
2. **Modern ECC (Curve25519):** Operates over $\mathbb{F}_p$ with $p = 2^{255} - 19$. Because $2^{255} \equiv 19 \pmod p$, modular reduction turns into bit shifts and multiplying by $19$, eliminating slow integer division!
3. **Post-Quantum (ML-KEM / Kyber):** Operates in $\mathbb{Z}_{3329}[X]/(X^{256}+1)$ using **NTT** (the finite-field cousin of FFT over $\mathbb{F}_{3329}$) to multiply polynomials in $O(n \log n)$ time.

## Formal Definitions and Main Results

<div class="textbook-statement" markdown="1">
**1. Standard RSA-CRT Key Generation:**
1. Generate two distinct $(k/2)$-bit primes $p \ne q$ via small-prime sieving + $64$ rounds of **Miller–Rabin** (ensuring $\gcd(e, p-1) = \gcd(e, q-1) = 1$).
2. Compute $n = p q$, $\varphi(n) = (p-1)(q-1)$, and $d = e^{-1} \bmod \varphi(n)$ via **Extended Euclid**.
3. Precompute CRT parameters: $d_p = d \bmod (p-1)$, $d_q = d \bmod (q-1)$, and $q_{\text{inv}} = q^{-1} \bmod p$.
</div>

<div class="textbook-statement" markdown="1">
**2. Fast Reduction in $\mathbb{F}_{2^{255}-19}$:**
For any 510-bit product $T = T_{\text{low}} + 2^{255} T_{\text{high}}$, since $2^{255} \equiv 19 \pmod p$:
$$T \equiv T_{\text{low}} + 19 \cdot T_{\text{high}} \pmod{2^{255} - 19}.$$
Two reduction passes suffice with **zero division instructions**! And field inversion $a^{-1} \bmod p$ uses **Fermat's Little Theorem** $a^{p-2} \bmod p$ for 100% constant-time execution.
</div>

## Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 ($2^{255} \equiv 19 \pmod p$ Reduction & ML-KEM's NTT).**
- In $\mathbb{F}_{2^{255}-19}$, reducing $(2^{255} + 100) \bmod (2^{255}-19)$ replaces $2^{255}$ with $19 \implies 19 + 100 = \mathbf{119}$ instantly!
- In **ML-KEM (NIST FIPS 203)** with $q = 3329$ and $n = 256$: because $q - 1 = 3328 = 256 \times 13$, $\mathbb{F}_{3329}$ contains a primitive 256th root of unity ($\zeta = 17$, with $17^{256} \equiv 1 \pmod{3329}$ and $17^{128} \equiv -1$). By **polynomial CRT**, $X^{256} + 1$ splits into $128$ quadratics $X^2 - \zeta^{2i+1}$, cutting degree-256 polynomial multiplication from $65{,}536$ multiplications down to a few thousand!
</div>

## Applications

- **TLS 1.3 & SSH:** Pairs X25519 (Curve25519 over $\mathbb{F}_{2^{255}-19}$), Ed25519 signatures, and hybrid post-quantum X25519MLKEM768 deployed in Chrome and Cloudflare.
- **Zero-Knowledge Proofs (ZK-SNARKs / STARKs):** Use NTT-friendly prime fields (such as BabyBear $p = 2^{31} - 2^{27} + 1$ or Goldilocks $p = 2^{64} - 2^{32} + 1$) for ultra-fast polynomial arithmetic over millions of elements.

## Exercises and Extensions

### Tier 1: Computational

**Exercise 1.** Using $\mathbb{F}_{2^{255}-19}$'s fast reduction rule ($2^{255} \equiv 19 \pmod p$), reduce $(3 \cdot 2^{255} + 50) \bmod (2^{255} - 19)$.

<details markdown="1">
<summary>Solution</summary>

Substituting $2^{255} \equiv 19$: $3 \times 19 + 50 = 57 + 50 = 107$.

</details>

### Tier 2: Conceptual

**Exercise 2.** In ML-KEM ($q = 3329$), why does verifying $17^{128} \equiv -1 \pmod{3329}$ allow factoring $X^{256} + 1 = \prod_{i=0}^{127} (X^2 - 17^{2i+1})$ over $\mathbb{F}_{3329}$?

<details markdown="1">
<summary>Solution</summary>

Because $(17^{2i+1})^{128} = (17^{128})^{2i+1} \equiv (-1)^{2i+1} = -1 \pmod{3329}$, every $17^{2i+1}$ is a root of $Y^{128} + 1 = 0$ (where $Y = X^2$). Having $128$ distinct roots splits $X^{256} + 1$ completely into $\prod_{i=0}^{127} (X^2 - 17^{2i+1})$!

</details>

### Tier 3: Analytical & Proofs

**Exercise 3.** Prove that for any pseudo-Mersenne prime $p = 2^k - c$ ($c$ small, e.g. $k=255, c=19$) and any $T = T_{\text{low}} + 2^k T_{\text{high}}$, we have $T \equiv T_{\text{low}} + c \cdot T_{\text{high}} \pmod p$.

<details markdown="1">
<summary>Solution</summary>

Since $p = 2^k - c$, $2^k \equiv c \pmod p$. Therefore $T = T_{\text{low}} + 2^k T_{\text{high}} \equiv T_{\text{low}} + c \cdot T_{\text{high}} \pmod p$.

</details>

### Tier 4: Comparative & Critical Thinking

**Exercise 4.** Compare the **modular arithmetic** of three public-key generations—**RSA** (Chapter 09), **Curve25519 ECC** (Chapter 10), and **ML-KEM** (Chapter 11 / post-quantum)—in terms of modulus size and core operation complexity.

<details markdown="1">
<summary>Solution</summary>

RSA requires huge 2048–4096-bit composite moduli (heavy $O(k^2)$ arithmetic) to resist the Number Field Sieve. Curve25519 needs only a 255-bit prime ($p = 2^{255}-19$) due to generic $\sqrt{p}$ discrete-log hardness. ML-KEM uses a tiny 12-bit prime ($q = 3329$) over degree-256 polynomials multiplied via $O(n \log n)$ NTT, outperforming both ECC and RSA!

</details>

### Tier 5: Exploratory

**Exercise 5.** Look up **Montgomery Multiplication**, which performs modular multiplication for *any* odd modulus $N$ (such as an arbitrary RSA modulus $n$) using bit shifts instead of expensive integer division.

**Additional Practice.**

**Exercise 6.** Verify in Python that in ML-KEM's $\mathbb{F}_{3329}$, `pow(17, 128, 3329) == 3328` ($\equiv -1 \pmod{3329}$) and `pow(17, 256, 3329) == 1`.

<details markdown="1">
<summary>Solution</summary>

`pow(17, 128, 3329)` equals `3328` ($\equiv -1$) and `pow(17, 256, 3329)` equals `1`.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- All Chapter 08 tools (Euclid, Fermat–Euler, CRT, Miller–Rabin, finite fields, quadratic residues) converge in RSA-CRT, Curve25519, and ML-KEM.
- Smart modulus choices ($p = 2^{255}-19$, $q = 3329$) turn abstract number theory into blazing-fast, constant-time code.

</div>

## References

- D. J. Bernstein. "Curve25519: New Diffie-Hellman Speed Records", *PKC 2006*.
- NIST FIPS 203. *Module-Lattice-Based Key-Encapsulation Mechanism Standard (ML-KEM)*, 2024.
- J. Katz, Y. Lindell. *Introduction to Modern Cryptography*, 3rd ed., CRC Press, 2020.
