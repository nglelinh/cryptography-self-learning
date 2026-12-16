---
layout: post
title: "Fermat's Little Theorem, Euler's Theorem, and the Totient Function"
chapter: '08'
order: 3
lang: en
categories:
- chapter08
excerpt: "Euler's totient φ(n), multiplicativity, Fermat's Little Theorem, Euler's Theorem, and the full proof of RSA decryption correctness on all of Z/nZ."
---

<div class="textbook-objectives" markdown="1">

**Learning Objectives.** After this lesson, you will be able to:

- compute Euler's totient $\varphi(n)$ from the prime factorization of $n$;
- state and prove **Fermat's Little Theorem** and **Euler's Theorem**;
- prove complete correctness of RSA decryption $(m^e)^d \equiv m \pmod{pq}$ for **every** $m \in \mathbb{Z}_{pq}$ (even when $\gcd(m, pq) \ne 1$).

</div>

## Opening Problem

RSA works through a single modular power: encryption computes $c = m^e \bmod n$ and decryption computes $c^d \bmod n$. Why does raising $m$ to $e \cdot d$ (where $e \cdot d = 1 + k \cdot \varphi(n)$) restore $m$ untouched? The secret is **Euler's Theorem**, which reduces giant exponents modulo $\varphi(n)$.

**Question:** Why does Euler's Theorem hold for every integer coprime to $n$, and what guarantees that RSA decryption still works even if $m$ happens to be divisible by $p$ or $q$?

## Intuition and Exploration

The count of integers in $\{1, \dots, n\}$ coprime to $n$ is precisely the order of the multiplicative group $(\mathbb{Z}/n\mathbb{Z})^\times$, denoted $\varphi(n)$. By Lagrange's Theorem (Lesson 08.02), raising any $a \in (\mathbb{Z}/n\mathbb{Z})^\times$ to the group order $\varphi(n)$ always returns $1 \pmod n$. When $n = p$ is prime, there are $p - 1$ coprime residues, giving Fermat's Little Theorem $a^{p-1} \equiv 1 \pmod p$.

## Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">
**Definition 1 (Euler's Totient $\varphi(n)$).** For $n \ge 1$, $\varphi(n) = \lvert \{a \in \{1, \dots, n\} : \gcd(a, n) = 1\} \rvert = \lvert (\mathbb{Z}/n\mathbb{Z})^\times \rvert$.
If $n = \prod_{i=1}^r p_i^{e_i}$, then:
$$\varphi(n) = n \prod_{i=1}^r \left(1 - \frac{1}{p_i}\right) = \prod_{i=1}^r p_i^{e_i - 1}(p_i - 1).$$
In particular, for $n = p q$ ($p \ne q$ prime): $\varphi(pq) = (p - 1)(q - 1)$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Euler & Fermat's Little Theorem).**
- **Euler's Theorem:** If $\gcd(a, n) = 1$, then $a^{\varphi(n)} \equiv 1 \pmod n$.
- **Fermat's Little Theorem:** If $p$ is prime, then $a^p \equiv a \pmod p$ for all $a \in \mathbb{Z}$, and $a^{p-1} \equiv 1 \pmod p$ whenever $p \nmid a$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Full RSA Correctness on $\mathbb{Z}_n$).** Let $n = p q$ ($p \ne q$ prime) and $e d \equiv 1 \pmod{\varphi(n)}$. Then for **every** $m \in \mathbb{Z}$ (even if $\gcd(m, n) > 1$):
$$m^{e d} \equiv m \pmod n.$$
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Write $e d = 1 + k (p - 1)(q - 1)$ with $k \ge 0$. Consider modulo $p$:
- If $p \mid m$, both $m^{ed}$ and $m$ are $0 \pmod p$.
- If $p \nmid m$, Fermat's Little Theorem gives $m^{p-1} \equiv 1 \pmod p$, so $m^{ed} = m \cdot (m^{p-1})^{k(q-1)} \equiv m \cdot 1 = m \pmod p$.
By symmetry, $m^{ed} \equiv m \pmod q$. Since $\gcd(p, q) = 1$, $m^{ed} \equiv m \pmod{pq}$.
</div>

## Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (Reducing Huge Exponents via Fermat).** Compute $7^{256} \bmod 13$:
Since $13$ is prime and $13 \nmid 7$, $7^{12} \equiv 1 \pmod{13}$.
Dividing $256 = 21 \times 12 + 4$:
$$7^{256} \equiv (7^{12})^{21} \cdot 7^4 \equiv 1^{21} \cdot 49^2 \equiv 10^2 = 100 \equiv \mathbf{9} \pmod{13}.$$
</div>

## Applications

- **RSA & Rabin:** Guarantees $(m^e)^d \equiv m \pmod n$ across the entire message ring $\mathbb{Z}_n$.
- **Prime-Field Inversion:** Computing $a^{-1} \equiv a^{p-2} \pmod p$ in constant time inside Curve25519/Ed25519 ($p = 2^{255} - 19$).
- **Totient Leakage Breaks RSA:** Knowing $n = pq$ and $\varphi(n)$ gives $p + q = n - \varphi(n) + 1$, factoring $n$ immediately via a quadratic equation!

## Exercises and Extensions

### Tier 1: Computational

**Exercise 1.** Compute $\varphi(1000)$ and find $3^{1002} \bmod 100$.

<details markdown="1">
<summary>Solution</summary>

$1000 = 2^3 \cdot 5^3 \implies \varphi(1000) = 1000(1 - 1/2)(1 - 1/5) = 400$. For $3^{1002} \bmod 100$: $\varphi(100) = 40$ and $\gcd(3, 100) = 1$, so $3^{40} \equiv 1 \pmod{100}$. Since $1002 = 25 \times 40 + 2$, $3^{1002} \equiv 3^2 = 9 \pmod{100}$.

</details>

### Tier 2: Conceptual

**Exercise 2.** Given $n = 3233$ and $\varphi(n) = 3120$, recover the two prime factors $p, q$ without trial division!

<details markdown="1">
<summary>Solution</summary>

Since $\varphi(n) = (p-1)(q-1) = n - (p+q) + 1$, we get $p + q = 3233 - 3120 + 1 = 114$. Solving $x^2 - 114x + 3233 = 0$ ($\Delta = 114^2 - 4\cdot 3233 = 64 = 8^2$) yields $p = 61$ and $q = 53$.

</details>

### Tier 3: Analytical & Proofs

**Exercise 3.** Prove Fermat's Little Theorem by examining the set $S = \{a, 2a, 3a, \dots, (p-1)a\} \pmod p$ when $p \nmid a$.

<details markdown="1">
<summary>Solution</summary>

No two elements of $S$ are congruent modulo $p$: if $i a \equiv j a \pmod p$ with $1 \le i, j \le p-1$, $\gcd(a, p) = 1$ implies $i \equiv j \pmod p$. Thus $S$ is a permutation of $\{1, 2, \dots, p-1\} \pmod p$. Multiplying all elements gives $a^{p-1}(p-1)! \equiv (p-1)! \pmod p$, and canceling $(p-1)!$ yields $a^{p-1} \equiv 1 \pmod p$.

</details>

### Tier 4: Comparative & Critical Thinking

**Exercise 4.** Euler's Theorem states $a^{\varphi(n)} \equiv 1 \pmod n$, yet **Carmichael's lambda function $\lambda(n) = \operatorname{lcm}(p-1, q-1)$** (for $n = pq$) is the smallest universal exponent. Explain why PKCS #1 / FIPS 186 allows $d = e^{-1} \bmod \lambda(n)$ instead of $\varphi(n)$.

<details markdown="1">
<summary>Solution</summary>

Because $\lambda(n) \mid \varphi(n)$ and both $(p-1)$ and $(q-1)$ divide $\lambda(n)$, any $e d \equiv 1 \pmod{\lambda(n)}$ still guarantees $m^{ed} \equiv m \pmod n$. Using $\lambda(n)$ can yield a slightly smaller private exponent $d$ (at most half the size of $\varphi(n)$) while remaining equivalent for decryption.

</details>

### Tier 5: Exploratory

**Exercise 5.** Look up **Carmichael numbers** (composites $n$ satisfying $a^{n-1} \equiv 1 \pmod n$ for all $\gcd(a, n) = 1$, smallest being $561 = 3 \times 11 \times 17$) and **Korselt's criterion** explaining why they fool the naive Fermat primality test.

**Additional Practice.**

**Exercise 6.** Run `modexp(7, 256, 13)` in `labs/chapter08/lab08_euclid_crt.py` to verify Example 1.

<details markdown="1">
<summary>Solution</summary>

`modexp(7, 256, 13)` returns `9`.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- $\varphi(n)$ counts invertible residues modulo $n$; for $n = pq$, $\varphi(n) = (p-1)(q-1)$.
- Euler's Theorem ($a^{\varphi(n)} \equiv 1 \pmod n$) and Fermat's Little Theorem ($a^{p-1} \equiv 1 \pmod p$) reduce large exponents and prove RSA correctness on all of $\mathbb{Z}_n$.
- Knowing both $n$ and $\varphi(n)$ immediately factors $n$.

</div>

## References

- J. Katz, Y. Lindell. *Introduction to Modern Cryptography*, 3rd ed., CRC Press, 2020, Chapter 9.
- K. Rosen. *Elementary Number Theory and Its Applications*, 6th ed., Pearson, 2011.
