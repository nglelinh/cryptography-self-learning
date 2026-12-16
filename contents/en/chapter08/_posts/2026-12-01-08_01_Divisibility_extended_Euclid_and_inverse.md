---
layout: post
title: "Divisibility, Extended Euclidean Algorithm, and Modular Inverse"
chapter: '08'
order: 1
lang: en
categories:
- chapter08
excerpt: "Division with remainder, greatest common divisor, Bézout's identity, the extended Euclidean algorithm, and the invertibility criterion in Z/mZ."
---

<div class="textbook-objectives" markdown="1">

**Learning Objectives.** After this lesson, you will be able to:

- state divisibility properties, the greatest common divisor $\gcd(a, b)$, and Bézout's identity;
- execute the **Extended Euclidean Algorithm** by hand and in code in $O(\log b)$ time;
- determine when a **modular inverse** $a^{-1} \bmod m$ exists and compute it to derive RSA private keys $d \equiv e^{-1} \pmod{\varphi(n)}$.

</div>

## Opening Problem

In RSA public-key cryptography, the public exponent $e$ is published (for example $e = 65537$), while the secret exponent $d$ must satisfy $e \cdot d \equiv 1 \pmod{\varphi(n)}$, where $\varphi(n)$ is $2048$ bits long! Trial search is impossible across $2^{2048}$ candidates. We need an algorithm that finds $d$ in a few hundred integer divisions.

**Question:** How does Euclid's 2300-year-old algorithm not only compute $\gcd(a, m)$ in milliseconds, but also solve Bézout's equation $a x + m y = 1$ directly to yield the modular inverse $a^{-1} \bmod m$?

## Intuition and Exploration

The key invariant is simple: if $a = q b + r$, then every common divisor of $(a, b)$ is also a common divisor of $(b, r)$, so $\gcd(a, b) = \gcd(b, r)$. Because the remainder $r$ drops by at least half every two steps, the process terminates in $O(\log b)$ divisions. Tracking each remainder as a linear combination of $a$ and $b$ immediately yields coefficients $(x, y)$ satisfying $a x + b y = \gcd(a, b)$ at the final step.

## Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">
**Definition 1 (Congruence and Modular Inverse).** For $m \ge 1$, we write $a \equiv b \pmod m$ if $m \mid (a - b)$. An integer $x$ is the **multiplicative inverse of $a$ modulo $m$** (written $a^{-1} \bmod m$) if $a x \equiv 1 \pmod m$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Bézout's Identity and Invertibility Criterion).** For any integers $a, b \in \mathbb{Z}$ not both zero, there exist $x, y \in \mathbb{Z}$ such that
$$a x + b y = \gcd(a, b).$$
Consequently, $a$ has a multiplicative inverse modulo $m$ **if and only if** $\gcd(a, m) = 1$, and that inverse is unique in $\{0, 1, \dots, m - 1\}$.
</div>

<div class="textbook-proof" markdown="1">
**Proof Idea.** Consider the set of positive combinations $S = \{a x + b y > 0 : x, y \in \mathbb{Z}\}$. By the well-ordering principle, $S$ has a smallest element $d = a x_0 + b y_0$. Dividing $a$ by $d$ gives $a = q d + r$ with $0 \le r < d$. If $r > 0$, then $r = a(1 - q x_0) + b(-q y_0) \in S$ contradicts the minimality of $d$; hence $d \mid a$ and similarly $d \mid b$. Conversely, any common divisor of $a, b$ divides $a x_0 + b y_0 = d$, so $d = \gcd(a, b)$. When $\gcd(a, m) = 1$, $a x + m y = 1$ implies $a x \equiv 1 \pmod m$.
</div>

## Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (Deriving an RSA Private Key via Extended Euclid).** Let $e = 17$ and $\varphi(n) = 3120$. Solve $17x + 3120y = 1$:
- $3120 = 183 \times 17 + 9$
- $17 = 1 \times 9 + 8$
- $9 = 1 \times 8 + 1$
- $8 = 8 \times 1 + 0$

Back-substituting:
$$1 = 9 - 8 = 9 - (17 - 9) = 2 \times 9 - 17 = 2(3120 - 183 \times 17) - 17 = 2 \times 3120 - 367 \times 17.$$
Thus $x = -367 \equiv 3120 - 367 = \mathbf{2753} \pmod{3120}$. Check: $17 \times 2753 = 46801 = 15 \times 3120 + 1 \equiv 1 \pmod{3120}$.
</div>

In `labs/chapter08/lab08_euclid_crt.py`, `egcd(a, b)` and `modinv(a, m)` compute this in $O(\log m)$ steps.

## Applications

- **RSA Key Generation:** Computing $d = e^{-1} \bmod \varphi(n)$ and the CRT coefficient $q_{\text{inv}} = q^{-1} \bmod p$.
- **Elliptic Curve Cryptography (ECC):** Point addition on a Weierstrass curve $y^2 = x^3 + ax + b$ over $\mathbb{F}_p$ requires computing the slope $\lambda = \Delta y \cdot (\Delta x)^{-1} \bmod p$ via Extended Euclid (or Fermat's Little Theorem).

## Exercises and Extensions

### Tier 1: Computational

**Exercise 1.** Use the Extended Euclidean Algorithm to compute $\gcd(240, 46)$ and find $19^{-1} \bmod 997$.

<details markdown="1">
<summary>Solution</summary>

$\gcd(240, 46) = 2$ (with $240(-9) + 46(47) = 2$). For $19^{-1} \bmod 997$: $997 = 52 \times 19 + 9$, $19 = 2 \times 9 + 1 \implies 1 = 19 - 2(997 - 52 \times 19) = 105 \times 19 - 2 \times 997$, so $19^{-1} \equiv 105 \pmod{997}$.

</details>

### Tier 2: Conceptual

**Exercise 2.** Explain why $6$ has no multiplicative inverse modulo $15$, and how many solutions $6x \equiv 3 \pmod{15}$ has in $\{0, 1, \dots, 14\}$.

<details markdown="1">
<summary>Solution</summary>

Because $\gcd(6, 15) = 3 \ne 1$, $6x + 15y$ is always divisible by $3$ and can never equal $1$. However, since $3 \mid 3$, dividing $6x \equiv 3 \pmod{15}$ by $3$ gives $2x \equiv 1 \pmod 5 \implies x \equiv 3 \pmod 5$, yielding $\gcd(6, 15) = 3$ solutions modulo $15$: $\{3, 8, 13\}$.

</details>

### Tier 3: Analytical & Proofs

**Exercise 3.** Prove that when $\gcd(a, m) = 1$, the inverse $x \in \{0, \dots, m-1\}$ of $a$ modulo $m$ is **unique**.

<details markdown="1">
<summary>Solution</summary>

Suppose $a x_1 \equiv 1 \pmod m$ and $a x_2 \equiv 1 \pmod m$. Then $a(x_1 - x_2) \equiv 0 \pmod m$, so $m \mid a(x_1 - x_2)$. Since $\gcd(a, m) = 1$, Euclid's lemma gives $m \mid (x_1 - x_2)$, meaning $x_1 \equiv x_2 \pmod m$.

</details>

### Tier 4: Comparative & Critical Thinking

**Exercise 4.** To compute $a^{-1} \bmod p$ for prime $p$, one can use **Extended Euclid** or **Fermat's Little Theorem** ($a^{p-2} \bmod p$). Compare their speed and constant-time side-channel resistance.

<details markdown="1">
<summary>Solution</summary>

Extended Euclid is faster for large integers (avoiding $O(\log p)$ modular multiplications), but standard implementations have data-dependent branches that leak via timing. Computing $a^{p-2} \bmod p$ (e.g., via a Montgomery ladder) is naturally **constant-time**, making it popular in side-channel-hardened ECC libraries (alongside constant-time binary GCD such as Bernstein–Yang).

</details>

### Tier 5: Exploratory

**Exercise 5.** Look up **Lamé's Theorem** on the worst-case runtime of the Euclidean algorithm and its connection to consecutive Fibonacci numbers $F_k$.

**Additional Practice.**

**Exercise 6.** Run `egcd` and `modinv` in `labs/chapter08/lab08_euclid_crt.py` to find the inverse of $e = 65537$ modulo $\varphi(n) = (10^{9}+7-1)(10^{9}+9-1)$.

<details markdown="1">
<summary>Solution</summary>

`modinv(65537, 1000000006 * 1000000008)` instantly returns `206126120263480961`.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- $\gcd(a, b)$ can be expressed as $a x + b y = \gcd(a, b)$ (Bézout) and computed in $O(\log b)$ steps via Extended Euclid.
- $a^{-1} \bmod m$ exists and is unique if and only if $\gcd(a, m) = 1$.
- This is the fundamental building block for RSA key generation and finite-field division.

</div>

## References

- J. Katz, Y. Lindell. *Introduction to Modern Cryptography*, 3rd ed., CRC Press, 2020, Chapter 9.
- V. Shoup. *A Computational Introduction to Number Theory and Algebra*, 2nd ed., Cambridge University Press, 2009, Chapter 4.
