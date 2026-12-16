---
layout: post
title: "Factoring Algorithms: Pollard's Rho, p-1, and GNFS"
chapter: '10'
order: 4
lang: en
categories:
- chapter10
excerpt: "Integer factorization from Pollard's Rho and Pollard p-1 to Quadratic Sieve and the General Number Field Sieve (GNFS), and modern RSA key sizes."
---

<div class="textbook-objectives" markdown="1">

**Learning Objectives.** After this lesson, you will be able to:

- implement and analyze **Pollard's Rho** ($O(n^{1/4})$) and **Pollard's $p-1$** method;
- explain the congruence-of-squares principle $x^2 \equiv y^2 \pmod n$ behind **QS** and **GNFS**;
- justify why modern RSA requires $2048$–$3072$ bit moduli for $112$–$128$ bits of security.

</div>

## Opening Problem

Trial division takes $O(\sqrt{n})$ steps, but modern factoring algorithms run orders of magnitude faster. The **General Number Field Sieve (GNFS)** factored RSA-$768$ (2009), RSA-$240$ (2019), and RSA-$250$ (2020, $829$ bits).

**Question:** What mathematical structures do modern factoring algorithms exploit, and why must RSA keys be $2048$ bits or larger?

## Intuition and Exploration

Factoring algorithms fall into two families:

1. **Group-based (complexity depends on the smallest prime factor $p$):**
   - **Pollard's Rho:** Iterates $x_{i+1} = (x_i^2 + c) \bmod n$ with Floyd cycle detection; by the birthday paradox modulo $p$, a collision modulo $p$ occurs after $O(\sqrt{p}) \le O(n^{1/4})$ steps, revealing $\gcd(\lvert x_i - x_j \rvert, n) = p$.
   - **Pollard $p-1$:** If $p-1$ is $B$-smooth, $B!$ is a multiple of $p-1$, so $\gcd(a^{B!} - 1, n)$ extracts $p$.
2. **Congruence-of-squares sieves (complexity depends only on $n$):**
   - Finding $x \not\equiv \pm y \pmod n$ with $x^2 \equiv y^2 \pmod n$ yields $\gcd(x-y, n) \in \{p, q\}$. **QS** and **GNFS** collect $B$-smooth relations and combine them via linear algebra over $\mathbb{F}_2$.

## Formal Definitions and Main Results

<div class="textbook-statement" markdown="1">

**Algorithm 1 (Pollard's Rho).** Initialize $x = y = 2$, $f(x) = (x^2 + 1) \bmod n$, and iterate $x \leftarrow f(x)$, $y \leftarrow f(f(y))$, $d \leftarrow \gcd(\lvert x - y \rvert, n)$ until $1 < d < n$. Expected complexity is $O(n^{1/4})$.

</div>

<div class="textbook-theorem" markdown="1">

**Theorem 1 (Asymptotic Complexity $L_n[\alpha, c]$).** With $L_n[\alpha, c] = \exp\!\big((c + o(1))(\ln n)^\alpha (\ln\ln n)^{1-\alpha}\big)$:

| Algorithm | Complexity class | $\alpha$ | $c$ |
| :--- | :--- | :--- | :--- |
| Trial Division | Exponential in $\ln n$ | $1$ | $1/2$ |
| Pollard's Rho | Exponential in $\ln n$ | $1$ | $1/4$ |
| Quadratic Sieve (QS) | Subexponential | $1/2$ | $1$ |
| General Number Field Sieve (GNFS) | Subexponential | $1/3$ | $(64/9)^{1/3} \approx 1.923$ |

</div>

## Worked Examples and Computation

<div class="textbook-example" markdown="1">

**Example 1 (Pollard $p-1$).** Factor $n = 1403 = 23 \cdot 61$. Notice $61 - 1 = 60 = 2^2 \cdot 3 \cdot 5$ is $5$-smooth. With $B = 5$, $M = 60$, we get $2^{60} \bmod 1403 = 1221$ and $\gcd(1220, 1403) = 61$.

</div>

## Applications

NIST SP 800-57 maps RSA-$2048$ to $\approx 112$-bit security and RSA-$3072$ to $128$-bit security based on GNFS. Key generators also ensure balanced prime bit-lengths to defeat ECM.

## Exercises and Extensions

### Tier 1: Computational

Trace Pollard's Rho with $f(x) = (x^2 + 1) \bmod n$ and $x_0 = y_0 = 2$ on $n = 91$.

<details markdown="1">
<summary>Answer</summary>

Step 1: $x = 5$, $y = 26$, $\gcd(\lvert 5 - 26 \rvert, 91) = \gcd(21, 91) = 7$.

</details>

### Tier 2: Conceptual

Why does any non-trivial solution $x^2 \equiv y^2 \pmod{pq}$ with $x \not\equiv \pm y \pmod{pq}$ factor $n = pq$?

<details markdown="1">
<summary>Answer</summary>

$pq \mid (x-y)(x+y)$ while $pq$ divides neither factor individually, so $\gcd(x-y, pq) \in \{p, q\}$.

</details>

### Tier 3: Analytical & Proofs

Evaluate $L_n[1/3, 1.923]$ numerically for $n = 2^{2048}$ and compare with $n^{1/4}$.

<details markdown="1">
<summary>Answer</summary>

$n^{1/4} = 2^{512}$, whereas $(\ln 2^{2048})^{1/3}(\ln\ln 2^{2048})^{2/3} \approx 42.15$, giving $L_n[1/3, 1.923] \approx e^{81.05} \approx 2^{117}$.

</details>

### Tier 4: Comparative & Critical Thinking

Is an unbalanced $2048$-bit RSA modulus ($256$-bit $p$, $1792$-bit $q$) secure? Which algorithm breaks it fastest?

<details markdown="1">
<summary>Answer</summary>

No. Lenstra's Elliptic Curve Method (ECM) runs in $L_p[1/2, \sqrt{2}]$, factoring a $256$-bit prime factor rapidly regardless of how large $q$ is.

</details>

### Tier 5: Exploratory

Benchmark `pollard_rho_factor` in `labs/chapter10/lab10_rsa_attacks.py` on a $40$-bit semiprime.

**Additional Practice.** Implement `pollard_p_minus_1(n, B)` in Python and test it on a semiprime where $p-1$ is $100$-smooth.

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- Pollard's Rho runs in $O(n^{1/4})$; Pollard $p-1$ exploits smooth $p-1$.
- QS and GNFS find $x^2 \equiv y^2 \pmod n$, with GNFS reaching $L_n[1/3, 1.923]$.
- Modern RSA uses $2048$–$3072$ bit keys to stay ahead of GNFS.

</div>

## References

- R. Crandall, C. Pomerance, *Prime Numbers: A Computational Perspective*, Chapters 5–6.
- NIST SP 800-57 Part 1 Rev. 5.
