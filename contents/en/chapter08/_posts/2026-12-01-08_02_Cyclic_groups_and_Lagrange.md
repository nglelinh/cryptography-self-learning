---
layout: post
title: "Cyclic Groups, Lagrange's Theorem, and (Z/nZ)*"
chapter: '08'
order: 2
lang: en
categories:
- chapter08
excerpt: "Finite groups, element order, Lagrange's theorem, cyclic groups, and primitive roots of (Z/pZ)* as the algebraic foundation of Diffie–Hellman and ElGamal."
---

<div class="textbook-objectives" markdown="1">

**Learning Objectives.** After this lesson, you will be able to:

- verify the four group axioms for $(G, \cdot)$ and distinguish abelian and cyclic groups;
- state and apply **Lagrange's Theorem**: the order of every subgroup and every element divides $\lvert G \rvert$;
- find generators (primitive roots) of $(\mathbb{Z}/p\mathbb{Z})^\times$ and identify prime-order subgroups $q$ used in Diffie–Hellman.

</div>

## Opening Problem

In Diffie–Hellman key exchange, Alice and Bob agree on a prime $p$ and generator $g$, then exchange $g^a \bmod p$ and $g^b \bmod p$. If they accidentally pick $g = p - 1$ (which cycles only over $\{1, p-1\}$!) or an element inside a tiny subgroup, an eavesdropper breaks the key by checking just a handful of values.

**Question:** What algebraic structure governs the invertible integers $(\mathbb{Z}/n\mathbb{Z})^\times$, and why does **Lagrange's Theorem** dictate which subgroups are safe for cryptography?

## Intuition and Exploration

Consider modular multiplication modulo $7$: $(\mathbb{Z}/7\mathbb{Z})^\times = \{1, 2, 3, 4, 5, 6\}$ has 6 elements.
- Starting at $g = 2$: $2^1=2, 2^2=4, 2^3=1 \pmod 7$ — cycling through only 3 elements $\{1, 2, 4\}$ (order 3).
- Starting at $g = 3$: $3^1=3, 3^2=2, 3^3=6, 3^4=4, 3^5=5, 3^6=1 \pmod 7$ — visiting **all 6 elements**!
Both 3 and 6 divide $6 = \lvert (\mathbb{Z}/7\mathbb{Z})^\times \rvert$. No element can have period 4 or 5 in a group of order 6—that is Lagrange's Theorem.

## Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">
**Definition 1 (Group and Cyclic Group).** A set $G$ with binary operation $\cdot$ is a **group** if it satisfies: (1) closure; (2) associativity; (3) an identity element $e$; (4) an inverse $a^{-1}$ for every $a \in G$. A group is **cyclic** if there exists a **generator** $g \in G$ such that $G = \langle g \rangle = \{g^k : k \in \mathbb{Z}\}$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Lagrange).** If $G$ is a finite group and $H \le G$ is a subgroup, then $\lvert H \rvert$ divides $\lvert G \rvert$. Consequently, for every $a \in G$, $\operatorname{ord}(a) = \min\{k \ge 1 : a^k = e\}$ divides $\lvert G \rvert$, and $a^{\lvert G \rvert} = e$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Cyclicity of $(\mathbb{Z}/p\mathbb{Z})^\times$ — Gauss).** For every prime $p$, the multiplicative group $(\mathbb{Z}/p\mathbb{Z})^\times$ of order $p - 1$ is **always cyclic**, with exactly $\varphi(p - 1)$ generators (primitive roots modulo $p$).
</div>

## Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (Subgroup Decomposition in $(\mathbb{Z}/11\mathbb{Z})^\times$).** The group $(\mathbb{Z}/11\mathbb{Z})^\times$ has order $10 = 2 \times 5$. By Lagrange's Theorem, element orders can only be $1, 2, 5,$ or $10$:
- $\operatorname{ord}(1) = 1$, $\operatorname{ord}(10) = 2$ (since $10 \equiv -1$).
- $2^1=2, 2^2=4, 2^3=8, 2^4=5, 2^5=10, \dots, 2^{10}=1 \implies \operatorname{ord}(2) = 10$ ($g=2$ is a generator).
- Taking $h = 2^2 = 4$: $4^1=4, 4^2=5, 4^3=9, 4^4=3, 4^5=1 \implies \langle 4 \rangle = \{1, 3, 4, 5, 9\}$ is the unique subgroup of prime order $q = 5$!
</div>

## Applications

- **Safe Primes ($p = 2q + 1$) in Diffie–Hellman:** Choosing $p = 2q + 1$ (with $q$ prime) makes $\lvert (\mathbb{Z}/p\mathbb{Z})^\times \rvert = 2q$, leaving only subgroup orders $1, 2, q, 2q$. Squaring any element $\ne \pm 1$ lands directly in the prime-order-$q$ subgroup, defeating small-subgroup attacks!
- **Elliptic Curve Cryptography (ECC):** Points on $E(\mathbb{F}_p)$ form a finite abelian group; parameters select a prime-order-$q$ subgroup ($q \approx 2^{256}$) so discrete logarithms require $\approx 2^{128}$ steps.

## Exercises and Extensions

### Tier 1: Computational

**Exercise 1.** Find the orders of $3$ and $5$ in $(\mathbb{Z}/13\mathbb{Z})^\times$, and identify a generator of $(\mathbb{Z}/13\mathbb{Z})^\times$.

<details markdown="1">
<summary>Solution</summary>

The group has order $12$. $3^1=3, 3^2=9, 3^3=1 \implies \operatorname{ord}(3) = 3$. For $5$: $5^2=12 \equiv -1 \implies \operatorname{ord}(5) = 4$. For $2$: $2^6 \equiv -1$ and $2^4 \equiv 3 \ne 1$, so $\operatorname{ord}(2) = 12$ ($2$ is a generator).

</details>

### Tier 2: Conceptual

**Exercise 2.** Why is $(\mathbb{Z}/8\mathbb{Z})^\times = \{1, 3, 5, 7\}$ **not** cyclic, even though $(\mathbb{Z}/p\mathbb{Z})^\times$ is always cyclic for prime $p$?

<details markdown="1">
<summary>Solution</summary>

Squaring every element modulo $8$ gives $1^2 \equiv 1, 3^2 \equiv 1, 5^2 \equiv 1, 7^2 \equiv 1 \pmod 8$. Every non-identity element has order $2$; none has order $4$! Indeed, $(\mathbb{Z}/8\mathbb{Z})^\times \cong \mathbb{Z}_2 \times \mathbb{Z}_2$.

</details>

### Tier 3: Analytical & Proofs

**Exercise 3.** Prove that in a cyclic group $G$ of prime order $q$, **every** non-identity element $a \ne e$ is a generator of $G$.

<details markdown="1">
<summary>Solution</summary>

Pick any $a \in G$ with $a \ne e$. By Lagrange's Theorem, $\operatorname{ord}(a) \mid q$. Since $q$ is prime, $\operatorname{ord}(a) \in \{1, q\}$. Because $a \ne e$, $\operatorname{ord}(a) \ne 1$, so $\operatorname{ord}(a) = q$ and $\langle a \rangle = G$.

</details>

### Tier 4: Comparative & Critical Thinking

**Exercise 4.** Let $p = 2q + 1$ with $q$ a large prime. In Diffie–Hellman over $(\mathbb{Z}/p\mathbb{Z})^\times$, why do modern standards operate in the prime-order-$q$ subgroup rather than using a full generator of order $2q$?

<details markdown="1">
<summary>Solution</summary>

With a generator $g$ of order $2q$, the least significant bit of the secret $a$ ($a \bmod 2$) leaks immediately via $(g^a)^q \equiv (-1)^a \pmod p$ (the Legendre symbol)! Operating in the prime-order-$q$ subgroup eliminates nontrivial proper subgroups and preserves the Decisional Diffie–Hellman (DDH) assumption.

</details>

### Tier 5: Exploratory

**Exercise 5.** Look up the **Pohlig–Hellman algorithm**, which solves discrete logarithms $g^x \equiv h \pmod p$ in time proportional to $\sqrt{q_{\max}}$, where $q_{\max}$ is the largest prime factor of $p - 1$.

**Additional Practice.**

**Exercise 6.** Use Python to count all generators of $(\mathbb{Z}/17\mathbb{Z})^\times$ and verify it equals $\varphi(16)$.

<details markdown="1">
<summary>Solution</summary>

$\varphi(16) = 8$, matching the 8 primitive roots in $(\mathbb{Z}/17\mathbb{Z})^\times$: $\{3, 5, 6, 7, 10, 11, 12, 14\}$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- A group has closure, associativity, an identity, and inverses.
- Lagrange's Theorem: every element's order divides $\lvert G \rvert$, so $a^{\lvert G \rvert} = e$.
- $(\mathbb{Z}/p\mathbb{Z})^\times$ is always cyclic of order $p - 1$, and public-key schemes typically use a prime-order-$q$ subgroup to prevent parity leakage and small-subgroup attacks.

</div>

## References

- J. Katz, Y. Lindell. *Introduction to Modern Cryptography*, 3rd ed., CRC Press, 2020, Chapter 9.
- V. Shoup. *A Computational Introduction to Number Theory and Algebra*, 2nd ed., Cambridge University Press, 2009, Chapters 6–7.
