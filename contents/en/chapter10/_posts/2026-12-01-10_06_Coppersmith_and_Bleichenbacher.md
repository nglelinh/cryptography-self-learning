---
layout: post
title: "Coppersmith's Method and Bleichenbacher's Padding Oracle"
chapter: '10'
order: 6
lang: en
categories:
- chapter10
excerpt: "Finding small roots of modular polynomials via LLL lattice reduction (Coppersmith) and adaptive interval-narrowing attacks against PKCS#1 v1.5 (Bleichenbacher)."
---

<div class="textbook-objectives" markdown="1">

**Learning Objectives.** After this lesson, you will be able to:

- state **Coppersmith's Theorem** for finding small roots of $f(x) \equiv 0 \pmod n$ via LLL;
- explain stereotyped-message attacks ($e = 3$) and factoring $n$ with partial prime leakage;
- describe how **Bleichenbacher's 1998 attack** narrows plaintext intervals using a PKCS#1 v1.5 validity oracle.

</div>

## Opening Problem

Suppose you know all but the last $40$ bytes of an $e=3$ RSA plaintext, or an old TLS server merely leaks 1 bit: whether a ciphertext decrypts to a valid `0x00 0x02 ...` PKCS#1 v1.5 block. Both tiny leaks suffice to recover the entire plaintext.

**Question:** How does Coppersmith turn modular equations into integer equations, and how does a 1-bit padding oracle decrypt RSA?

## Intuition and Exploration

1. **Coppersmith (1996):** Using LLL lattice reduction on shifts $x^j n^{m-i} f(x)^i$, we build a polynomial $g(x)$ sharing root $x_0 \pmod{n^m}$ with tiny coefficients so $\lvert g(x_0) \rvert < n^m$, forcing $g(x_0) = 0$ over $\mathbb{Z}$.
2. **Bleichenbacher (1998):** Valid PKCS#1 v1.5 blocks satisfy $m \in [2B, 3B - 1]$ for $B = 2^{8(k-2)}$. Querying $c \cdot s_i^e \bmod n$ checks whether $m s_i \bmod n \in [2B, 3B - 1]$, iteratively narrowing $[a, b]$ until $a = b$.

## Formal Definitions and Main Results

<div class="textbook-theorem" markdown="1">

**Theorem 1 (Coppersmith, 1996).** Let $f(x) \in (\mathbb{Z}/n\mathbb{Z})[x]$ be monic of degree $d$. Any root $x_0$ with $\lvert x_0 \rvert < n^{1/d - \varepsilon}$ can be found in polynomial time via LLL.

</div>

**Corollaries:** Stereotyped messages with $e = 3$ fall whenever fewer than $n^{1/3}$ bits are unknown; knowing the top $n/2$ bits of $p$ ($\lvert x_0 \rvert < n^{1/4}$) factors $n$.

<div class="textbook-statement" markdown="1">

**Bleichenbacher Interval Update.** Whenever $m s_i - r n \in [2B, 3B - 1]$, each candidate interval $[a, b]$ narrows to

$$
\max\!\left(a,\; \left\lceil \frac{2B + rn}{s_i} \right\rceil\right) \le m \le \min\!\left(b,\; \left\lfloor \frac{3B - 1 + rn}{s_i} \right\rfloor\right).
$$

</div>

## Worked Examples and Computation

<div class="textbook-example" markdown="1">

**Example 1.** On RSA-$2048$, Coppersmith recovers up to $2048/3 \approx 682$ unknown bits ($85$ bytes) when $e = 3$, whereas for $e = 65537$ the bound $2048/65537 < 1$ bit is vacuous.

</div>

## Applications

Bleichenbacher's oracle resurfaced in **DROWN (2016)** and **ROBOT (2017)**, motivating **TLS 1.3 (2018)** to remove RSA key transport entirely.

## Exercises and Extensions

### Tier 1: Computational

For RSA-$2048$ ($k = 256$ bytes), compute $B = 2^{8(k-2)}$ and approximate the probability a random integer in $[0, n)$ lies in $[2B, 3B-1]$.

<details markdown="1">
<summary>Answer</summary>

$B = 2^{2032}$, so $B/n \approx 2^{-16}$ to $2^{-15}$.

</details>

### Tier 2: Conceptual

Why does $\lvert g(x_0) \rvert < n^m$ together with $g(x_0) \equiv 0 \pmod{n^m}$ imply $g(x_0) = 0$ over $\mathbb{Z}$?

<details markdown="1">
<summary>Answer</summary>

The only multiple of $n^m$ strictly inside $(-n^m, n^m)$ is $0$.

</details>

### Tier 3: Analytical & Proofs

Derive the interval bounds $\left\lceil \frac{2B + rn}{s_i} \right\rceil \le m \le \left\lfloor \frac{3B - 1 + rn}{s_i} \right\rfloor$ from $2B \le m s_i - rn \le 3B - 1$.

<details markdown="1">
<summary>Answer</summary>

Add $rn$, divide by $s_i > 0$, and apply ceiling/floor since $m \in \mathbb{Z}$.

</details>

### Tier 4: Comparative & Critical Thinking

Compare Bleichenbacher's attack on PKCS#1 v1.5 with Manger's attack (2001) on RSA-OAEP.

<details markdown="1">
<summary>Answer</summary>

Bleichenbacher exploits `0x00 0x02` format validation leaks; Manger exploits separate error/timing paths between `Y != 0x00` and `lHash' != lHash` in OAEP.

</details>

### Tier 5: Exploratory

Investigate the **ROCA (2017)** vulnerability in Infineon smartcards and how structured prime generation enabled Coppersmith factoring from public keys alone.

**Additional Practice.** Prototype a simplified Manger-style interval-narrowing oracle in Python for $n = 3233$.

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- Coppersmith uses LLL to find roots $\lvert x_0 \rvert < n^{1/d}$ modulo $n$.
- Bleichenbacher's padding oracle decrypts PKCS#1 v1.5 ciphertexts via adaptive interval narrowing.
- TLS 1.3 eliminated RSA key transport to eliminate this attack surface.

</div>

## References

- D. Coppersmith, *Small Solutions to Polynomial Equations*, J. Cryptology, 1997.
- D. Bleichenbacher, *Chosen Ciphertext Attacks Against Protocols Based on PKCS #1*, CRYPTO 1998.
- H. Böck et al., *Return Of Bleichenbacher's Oracle Threat (ROBOT)*, USENIX Security 2018.
