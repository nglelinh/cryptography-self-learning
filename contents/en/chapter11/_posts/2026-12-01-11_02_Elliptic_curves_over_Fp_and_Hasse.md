---
layout: post
title: "Elliptic Curves over F_p, Hasse's Theorem, and Scalar Multiplication"
chapter: '11'
order: 2
lang: en
categories:
- chapter11
excerpt: "Finite group E(F_p), Hasse's bound |#E(F_p) - (p+1)| ≤ 2√p, Double-and-Add scalar multiplication, and Jacobian projective coordinates."
---

<div class="textbook-objectives" markdown="1">

**Learning Objectives.** After this lesson, you will be able to:

- list points of $E(\mathbb{F}_p)$ and perform modular point addition;
- state **Hasse's Theorem** bounding $\#E(\mathbb{F}_p) \in [p+1-2\sqrt{p},\; p+1+2\sqrt{p}]$;
- compute $[k]P$ via **Double-and-Add** and explain why **Jacobian coordinates** avoid costly inversions.

</div>

## Opening Problem

Over $\mathbb{R}$, elliptic curves are infinite and subject to rounding errors. Cryptography reduces the curve modulo a prime $p > 3$ to obtain a finite Abelian group $E(\mathbb{F}_p)$ with exact bit-level arithmetic.

**Question:** Roughly how many points lie on $E(\mathbb{F}_p)$, and how do we compute $[k]P$ for a $256$-bit scalar $k$ in microseconds?

## Intuition and Exploration

1. **Why $\approx p+1$ points?** For each $x \in \mathbb{F}_p$, $x^3 + ax + b$ is a quadratic residue roughly half the time ($2$ solutions $\pm y$) and non-residue half the time ($0$ solutions), averaging $p$ affine points plus $\mathcal{O}$.
2. **Double-and-Add:** Scanning the $256$ bits of $k$ computes $[k]P$ in $256$ doublings and $\approx 128$ additions.
3. **Jacobian Coordinates $(X:Y:Z)$:** Representing $x = X/Z^2, y = Y/Z^3$ replaces every intermediate modular inversion with cheap multiplications, leaving just one inversion at the end.

## Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">

**Definition 1 ($E(\mathbb{F}_p)$).** For prime $p > 3$ and $4a^3 + 27b^2 \not\equiv 0 \pmod p$, $E(\mathbb{F}_p)$ is the set of solutions $(x, y) \in \mathbb{F}_p^2$ to $y^2 \equiv x^3 + ax + b \pmod p$ together with $\mathcal{O}$.

</div>

<div class="textbook-theorem" markdown="1">

**Theorem 1 (Hasse's Theorem, 1933).**

$$
\lvert \#E(\mathbb{F}_p) - (p + 1) \rvert \le 2\sqrt{p}.
$$

</div>

<div class="textbook-theorem" markdown="1">

**Theorem 2 (Group Structure).** $E(\mathbb{F}_p) \cong \mathbb{Z}/n_1\mathbb{Z} \times \mathbb{Z}/n_2\mathbb{Z}$ with $n_1 \mid n_2$. Cryptographic curves pick $\#E(\mathbb{F}_p) = h \cdot n$ with large prime $n$ and small cofactor $h \in \{1, 4, 8\}$.

</div>

## Worked Examples and Computation

<div class="textbook-example" markdown="1">

**Example 1.** On $E: y^2 \equiv x^3 + 2x + 2 \pmod{17}$, Hasse bounds $\#E(\mathbb{F}_{17}) \in [10, 26]$. Starting from $G = (5, 1)$, doubling gives $[2]G = (6, 3)$, and the full group order is prime $N = 19$.

</div>

## Applications

Standard curves like NIST P-256 and `secp256k1` use special primes $p$ for fast reduction, Jacobian coordinates, and constant-time ladders (like Montgomery Ladder) to defeat timing/SPA side channels.

## Exercises and Extensions

### Tier 1: Computational

On $y^2 \equiv x^3 + 2x + 2 \pmod{17}$ with $G = (5, 1)$ and $[2]G = (6, 3)$, compute $[3]G = [2]G + G$.

<details markdown="1">
<summary>Answer</summary>

$\lambda = (1-3)(5-6)^{-1} \equiv 2 \pmod{17}$, $x_3 = 4 - 6 - 5 \equiv 10$, $y_3 = 2(6-10) - 3 \equiv 6$, so $[3]G = (10, 6)$.

</details>

### Tier 2: Conceptual

Why do ECC standards keep the cofactor $h = \#E(\mathbb{F}_p)/n$ very small (ideally $1$, or $4, 8$ with validation)?

<details markdown="1">
<summary>Answer</summary>

Large cofactors introduce small subgroups vulnerable to small-subgroup confinement and Pohlig–Hellman attacks.

</details>

### Tier 3: Analytical & Proofs

Prove that points of order $2$ on $E(\mathbb{F}_p)$ ($p > 2$) are precisely those with $y = 0$, so there are at most $3$ of them.

<details markdown="1">
<summary>Answer</summary>

$2P = \mathcal{O} \iff P = -P \iff y \equiv -y \pmod p \iff y = 0$, and $x^3 + ax + b = 0$ has at most $3$ roots in $\mathbb{F}_p$.

</details>

### Tier 4: Comparative & Critical Thinking

Why does naive `if k & 1: point_add(...)` in Double-and-Add leak the secret key $k$?

<details markdown="1">
<summary>Answer</summary>

Conditional point additions create distinguishable timing and power traces (Simple Power Analysis), directly revealing the bits of $k$.

</details>

### Tier 5: Exploratory

Read about **Schoof's algorithm (SEA)** used to count $\#E(\mathbb{F}_p)$ in polynomial time for $256$-bit primes.

**Additional Practice.** Use Tab 1 of Lesson 8's interactive lab to test Hasse's bound across different $(p, a, b)$ curves.

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- $E(\mathbb{F}_p)$ is a finite Abelian group satisfying Hasse's bound $\lvert \#E(\mathbb{F}_p) - (p+1) \rvert \le 2\sqrt{p}$.
- Double-and-Add computes $[k]P$ in $O(\log k)$ steps; Jacobian coordinates eliminate intermediate inversions.
- Constant-time execution and prime-order subgroups protect against SPA and small-subgroup attacks.

</div>

## References

- D. Hankerson, A. Menezes, S. Vanstone, *Guide to Elliptic Curve Cryptography*, Chapters 2–3.
- J. Silverman, *The Arithmetic of Elliptic Curves*, Chapter V.
