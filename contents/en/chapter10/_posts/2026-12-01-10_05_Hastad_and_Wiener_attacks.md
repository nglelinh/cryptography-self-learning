---
layout: post
title: "Håstad's Broadcast Attack and Wiener's Small-d Attack"
chapter: '10'
order: 5
lang: en
categories:
- chapter10
excerpt: "Two classic RSA parameter pitfalls: broadcasting the same unpadded message under small e (Håstad's CRT attack) and choosing a small private exponent d (Wiener's continued fraction attack)."
---

<div class="textbook-objectives" markdown="1">

**Learning Objectives.** After this lesson, you will be able to:

- state and execute **Håstad's Broadcast Attack** when $e$ is small and the same $m$ is encrypted to $e$ recipients;
- prove Wiener's bound $d < \frac{1}{3} n^{1/4}$ and recover $d, p, q$ from the continued fraction of $e/n$;
- explain how standard parameter choices and OAEP prevent both attacks.

</div>

## Opening Problem

Two engineers make opposite mistakes for speed: the first sets $e = 3$ and sends the same unpadded message $m$ to $3$ recipients; the second picks a tiny secret exponent $d$ first and computes $e = d^{-1} \bmod \varphi(n)$. Both systems fall in polynomial time without factoring $n$ by general sieves.

**Question:** How do three ciphertexts $c_i = m^3 \bmod n_i$ reveal $m$, and why does a small $d$ leave a trace in $e/n$?

## Intuition and Exploration

1. **Håstad's Attack ($e = 3$):** Given $c_i = m^3 \bmod n_i$ for pairwise coprime $n_1, n_2, n_3$, CRT yields $M \equiv m^3 \pmod{n_1 n_2 n_3}$. Since $m < \min(n_i)$, $m^3 < n_1 n_2 n_3$, so $m = \lfloor M^{1/3} \rfloor$ over $\mathbb{Z}$.
2. **Wiener's Attack (small $d$):** Dividing $ed - k\varphi(n) = 1$ by $dn$ shows $\left\lvert \frac{e}{n} - \frac{k}{d} \right\rvert < \frac{1}{2d^2}$ whenever $d < \frac{1}{3} n^{1/4}$, forcing $k/d$ to be a convergent of the continued fraction of $e/n$.

## Formal Definitions and Main Results

<div class="textbook-theorem" markdown="1">

**Theorem 1 (Håstad's Broadcast Attack).** If $m$ ($0 \le m < \min_i n_i$) is encrypted under $e$ pairwise coprime moduli $n_1, \dots, n_e$ with textbook RSA, solving CRT modulo $N = \prod n_i$ yields $M = m^e$, and integer root extraction recovers $m = M^{1/e}$.

</div>

<div class="textbook-theorem" markdown="1">

**Theorem 2 (Wiener's Attack, 1990).** If $q < p < 2q$, $e < \varphi(n)$, and $d < \frac{1}{3} n^{1/4}$, then $k/d$ is a convergent of $e/n$, allowing recovery of $\varphi(n) = (ed-1)/k$ and $p, q$ in $O(\log^2 n)$ time.

</div>

## Worked Examples and Computation

<div class="textbook-example" markdown="1">

**Example 1 (Wiener on $(n, e) = (90581, 17993)$).** The continued fraction of $17993/90581$ is $[0; 5, 29, 4, 1, 3, 2, 4, 3]$. Testing convergent $k/d = 1/5$ gives $\varphi(n) = 89964$, $S = 90581 - 89964 + 1 = 618$, and roots $p = 379, q = 239$.

</div>

<div class="textbook-example" markdown="1">

**Example 2 (Håstad with $e = 3$).** With $n_1 = 323, n_2 = 391, n_3 = 437$ and $c_1 = 181, c_2 = 169, c_3 = 285$, CRT modulo $N = 55190021$ gives $M = 9938375$, whose integer cube root is $m = 215$.

</div>

## Applications

Modern standards choose $e = 65537$ first (keeping $d$ near $n$ bits, well above Wiener's $n^{0.25}$ and Boneh–Durfee's $n^{0.292}$ bounds) and mandate randomized OAEP padding so recipients never encrypt identical integers.

## Exercises and Extensions

### Tier 1: Computational

Run Wiener's attack on $(n, e) = (160523347, 60728973)$ to find $d, p, q$.

<details markdown="1">
<summary>Answer</summary>

Convergent $15/41$ yields $d = 41$, $\varphi(n) = 160498048$, $p = 13007$, $q = 12341$.

</details>

### Tier 2: Conceptual

Does Håstad's attack still work if the same message $m$ is sent to $3$ recipients using $e = 3$ with independent RSA-OAEP seeds?

<details markdown="1">
<summary>Answer</summary>

No, because each recipient receives the encryption of a completely independent randomized integer $EM_i$.

</details>

### Tier 3: Analytical & Proofs

Prove that for $q < p < 2q$ and $d < \frac{1}{3} n^{1/4}$, $\left\lvert \frac{e}{n} - \frac{k}{d} \right\rvert < \frac{1}{2d^2}$.

<details markdown="1">
<summary>Answer</summary>

$n - \varphi(n) = p + q - 1 < 3\sqrt{n}$, and $k < d$, so $\left\lvert \frac{e}{n} - \frac{k}{d} \right\rvert < \frac{3k\sqrt{n}}{dn} < \frac{3}{\sqrt{n}} < \frac{1}{3d^2} < \frac{1}{2d^2}$.

</details>

### Tier 4: Comparative & Critical Thinking

What happens if two related messages $m_1$ and $m_2 = m_1 + 1$ are encrypted under the same $(n, e=3)$?

<details markdown="1">
<summary>Answer</summary>

Franklin–Reiter's attack computes $\gcd(x^3 - c_1, (x+1)^3 - c_2)$ in $(\mathbb{Z}/n\mathbb{Z})[x]$ to recover $x - m_1$ directly.

</details>

### Tier 5: Exploratory

Look up the Boneh–Durfee (1999) bound using LLL lattice reduction: how far above $n^{0.25}$ does it push the vulnerable range of $d$?

**Additional Practice.** Run `python3 labs/chapter10/test_lab10.py` and experiment with Tab 2 of the interactive lab in Lesson 8.

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- Håstad's attack uses CRT and integer $e$-th roots to break small-$e$ broadcast encryption.
- Wiener's attack uses continued fractions of $e/n$ to recover $d < \frac{1}{3} n^{1/4}$.
- Using $e = 65537$ and OAEP prevents both attacks.

</div>

## References

- J. Håstad, *Solving Simultaneous Modular Equations of Low Degree*, SIAM J. Comput., 1988.
- M. Wiener, *Cryptanalysis of Short RSA Secret Exponents*, IEEE Trans. Inf. Theory, 1990.
