---
layout: post
title: "Quadratic Residues, Legendre–Jacobi Symbols, and Modular Square Roots"
chapter: '08'
order: 7
lang: en
categories:
- chapter08
excerpt: "Quadratic residues QR_p, Euler's criterion, Legendre and Jacobi symbols (computed without factoring), Tonelli–Shanks square roots, and Rabin's factoring equivalence."
---

<div class="textbook-objectives" markdown="1">

**Learning Objectives.** After this lesson, you will be able to:

- determine whether $a \in (\mathbb{Z}/p\mathbb{Z})^\times$ is a **quadratic residue (QR)** via Euler's criterion $a^{(p-1)/2} \bmod p$;
- compute the **Legendre symbol** $(a/p)$ and **Jacobi symbol** $(a/n)$ (using quadratic reciprocity without factoring $n$);
- compute **modular square roots** $r^2 \equiv a \pmod p$ via $a^{(p+1)/4} \bmod p$ (for $p \equiv 3 \pmod 4$) and **Tonelli–Shanks**.

</div>

## Opening Problem

Given a large prime $p$ and $a \in \mathbb{F}_p$, elliptic-curve point decompression receives only $x$ and a sign bit, and must solve $y^2 \equiv x^3 + a x + b \pmod p$ for $y$! Conversely, modulo a composite $n = p q$, **computing square roots modulo $n$ is as hard as factoring $n$**—the foundation of the **Rabin cryptosystem**!

**Question:** How do we decide whether $a$ has a square root modulo $p$, compute that square root over $\mathbb{F}_p$, and why does the same task become intractable modulo $n = pq$ without knowing $p$ and $q$?

## Intuition and Exploration

For an odd prime $p$, the nonzero squares $\mathrm{QR}_p = \{x^2 \bmod p : x \in \mathbb{F}_p^\times\}$ form **exactly half** of $\mathbb{F}_p^\times$ (since $x$ and $-x$ share the same square). Picking a generator $g$ of $\mathbb{F}_p^\times$, every **even** power $g^{2k}$ is a quadratic residue, while every **odd** power $g^{2k+1}$ is a non-residue! Raising to $(p-1)/2$ maps even powers to $1$ and odd powers to $g^{(p-1)/2} \equiv -1 \pmod p$.

## Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">
**Definition 1 (Quadratic Residue & Legendre Symbol).** For odd prime $p$ and $a \in \mathbb{Z}$, $a$ is a **quadratic residue** modulo $p$ if $x^2 \equiv a \pmod p$ has a solution. The **Legendre symbol** $\left(\frac{a}{p}\right)$ is:
$$\left(\frac{a}{p}\right) = \begin{cases} 0 & \text{if } p \mid a, \\ +1 & \text{if } a \in \mathrm{QR}_p, \\ -1 & \text{if } a \notin \mathrm{QR}_p \text{ (non-residue)}. \end{cases}$$
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Euler's Criterion & Quadratic Reciprocity).**
1. **Euler's Criterion:** $\left(\frac{a}{p}\right) \equiv a^{(p-1)/2} \pmod p$.
2. **Jacobi Symbol:** $\left(\frac{a}{n}\right) = \prod_i \left(\frac{a}{p_i}\right)^{e_i}$ (for odd $n = \prod p_i^{e_i}$) is computable in $O(\log^2 n)$ **without factoring $n$** via Gauss's Quadratic Reciprocity:
$$\left(\frac{p}{q}\right)\left(\frac{q}{p}\right) = (-1)^{\frac{p-1}{2}\cdot\frac{q-1}{2}}, \qquad \left(\frac{2}{n}\right) = (-1)^{(n^2 - 1)/8}.$$
</div>

<div class="textbook-statement" markdown="1">
**Square Roots when $p \equiv 3 \pmod 4$.** If $\left(\frac{a}{p}\right) = +1$ and $p \equiv 3 \pmod 4$, then:
$$r = a^{(p+1)/4} \bmod p \implies r^2 \equiv a^{(p+1)/2} = a \cdot a^{(p-1)/2} \equiv a \cdot 1 = a \pmod p!$$
When $p \equiv 1 \pmod 4$, **Tonelli–Shanks** finds a square root in $O(\log^2 p)$ multiplications.
</div>

## Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (Squares in $\mathbb{F}_7$ and Modular Square Root).**
- In $\mathbb{F}_7$: $1^2=1, 2^2=4, 3^2=2 \pmod 7$, so $\mathrm{QR}_7 = \{1, 2, 4\}$ and $\mathrm{QNR}_7 = \{3, 5, 6\}$.
- Check $a = 2$ modulo $p = 7$ (note $7 \equiv 3 \pmod 4$):
  $\left(\frac{2}{7}\right) \equiv 2^3 = 8 \equiv +1 \pmod 7$.
  Square root: $r = 2^{(7+1)/4} = 2^2 = \mathbf{4} \pmod 7$ (and $-4 \equiv 3 \pmod 7$). Check: $4^2 = 16 \equiv 2 \pmod 7$!
</div>

## Applications

- **ECC Point Decompression (secp256k1 / P-256):** Compressed keys store only $x$ and 1 sign bit for $y$, using $p \equiv 3 \pmod 4$ (satisfied by both secp256k1 and P-256!) to recover $y = (x^3 + ax + b)^{(p+1)/4} \bmod p$ with one exponentiation.
- **Rabin Cryptosystem & Quadratic Residuosity:** Modulo $n = pq$, any $a \in \mathrm{QR}_n$ has **4 square roots** ($\pm x, \pm y$); knowing two non-opposite roots ($x \not\equiv \pm y \pmod n$) immediately factors $n$ via $\gcd(x - y, n)$!
- **Goldwasser–Micali Encryption (1982):** The first semantically secure (IND-CPA) public-key scheme, built on the hardness of distinguishing Jacobi $+1$ non-residues from true quadratic residues modulo $n = pq$.

## Exercises and Extensions

### Tier 1: Computational

**Exercise 1.** Compute $\left(\frac{3}{11}\right)$ via Euler's criterion and find both square roots of $3$ modulo $11$.

<details markdown="1">
<summary>Solution</summary>

$3^{(11-1)/2} = 3^5 = 243 \equiv 1 \pmod{11} \implies \left(\frac{3}{11}\right) = +1$. Since $11 \equiv 3 \pmod 4$, $r = 3^{(11+1)/4} = 3^3 = 27 \equiv 5 \pmod{11}$. Both roots are $5$ and $-5 \equiv 6 \pmod{11}$.

</details>

### Tier 2: Conceptual

**Exercise 2.** For $n = 15 = 3 \times 5$, find an element $a \in (\mathbb{Z}/15\mathbb{Z})^\times$ with Jacobi symbol $\left(\frac{a}{15}\right) = +1$ that is **not** a quadratic residue modulo $15$.

<details markdown="1">
<summary>Solution</summary>

Pick $a$ with $\left(\frac{a}{3}\right) = -1$ and $\left(\frac{a}{5}\right) = -1$, so $\left(\frac{a}{15}\right) = (-1)(-1) = +1$, yet $a$ has no square root modulo $3$ or $5$. For example $a = 2$: $2 \notin \mathrm{QR}_3 = \{1\}$ and $2 \notin \mathrm{QR}_5 = \{1, 4\}$, so $\left(\frac{2}{15}\right) = +1$ despite $2$ being a pseudo-square!

</details>

### Tier 3: Analytical & Proofs

**Exercise 3.** Prove that for $n = pq$ ($p \ne q$ odd) and $a \in \mathrm{QR}_n$, $x^2 \equiv a \pmod n$ has $4$ solutions, and given any two non-opposite solutions $x \not\equiv \pm y \pmod n$, $\gcd(x - y, n)$ yields a nontrivial factor of $n$.

<details markdown="1">
<summary>Solution</summary>

By CRT, $x^2 \equiv a \pmod{pq}$ splits into $x^2 \equiv a \pmod p$ (2 roots $\pm r_p$) and $x^2 \equiv a \pmod q$ (2 roots $\pm r_q$), yielding $2 \times 2 = 4$ roots modulo $pq$. If $x \not\equiv \pm y \pmod n$, then $n \nmid (x - y)$ and $n \nmid (x + y)$. Yet $n \mid (x^2 - y^2) = (x - y)(x + y)$, so exactly one of $p, q$ divides $(x - y)$, giving $\gcd(x - y, n) \in \{p, q\}$.

</details>

### Tier 4: Comparative & Critical Thinking

**Exercise 4.** Why can the Jacobi symbol $\left(\frac{a}{n}\right)$ be computed in $O(\log^2 n)$ **without factoring** $n$, whereas deciding whether $a \in \mathrm{QR}_n$ is believed **hard** without $p, q$?

<details markdown="1">
<summary>Solution</summary>

Quadratic reciprocity lets us flip $(a/n) \leftrightarrow (n/a)$ in a Euclid-like loop without factoring $n$. However, when $\left(\frac{a}{n}\right) = +1$, the Jacobi symbol cannot distinguish $(+1)(+1)$ (true QR) from $(-1)(-1)$ (non-residue) without knowing $p$ and $q$!

</details>

### Tier 5: Exploratory

**Exercise 5.** Look up the **Solovay–Strassen primality test (1977)**—the first probabilistic primality test, based on Euler's criterion $\left(\frac{a}{n}\right) \equiv a^{(n-1)/2} \pmod n$ (historical predecessor to Miller–Rabin).

**Additional Practice.**

**Exercise 6.** Run `test_qr_and_tonelli_shanks()` in `labs/chapter08/test_lab08.py` to test `tonelli_shanks(a, p)` for both $p \equiv 1 \pmod 4$ ($17, 41, 97$) and $p \equiv 3 \pmod 4$ ($10^9 + 7$).

<details markdown="1">
<summary>Solution</summary>

`tonelli_shanks` returns $r$ satisfying $(r^2) \bmod p = a \bmod p$ across all test cases.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- Half of $\mathbb{F}_p^\times$ are quadratic residues, detected by Euler's criterion $a^{(p-1)/2} \equiv \pm 1 \pmod p$.
- The Jacobi symbol is fast to compute without factoring $n$, yet cannot separate $(+1)(+1)$ from $(-1)(-1)$.
- Square roots modulo prime $p$ are easy ($O(\log^2 p)$ via Tonelli–Shanks), whereas square roots modulo composite $n = pq$ are equivalent to factoring $n$.

</div>

## References

- J. Katz, Y. Lindell. *Introduction to Modern Cryptography*, 3rd ed., CRC Press, 2020, Chapter 14.
- V. Shoup. *A Computational Introduction to Number Theory and Algebra*, 2nd ed., Cambridge University Press, 2009, Chapter 12.
