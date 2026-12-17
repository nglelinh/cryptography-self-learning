---
layout: post
title: "Elliptic Curves over the Reals and Point Addition"
chapter: '11'
order: 1
lang: en
categories:
- chapter11
excerpt: "Weierstrass equation y² = x³ + ax + b over ℝ, non-singularity Δ ≠ 0, chord-and-tangent point addition, and the Abelian group with point at infinity O."
---

<div class="textbook-objectives" markdown="1">

**Learning Objectives.** After this lesson, you will be able to:

- write the short Weierstrass equation $y^2 = x^3 + ax + b$ and check non-singularity $4a^3 + 27b^2 \neq 0$;
- describe the geometric **chord-and-tangent** rule for point addition;
- compute $P + Q$ and $2P$ algebraically over $\mathbb{R}$ and explain the role of the point at infinity $\mathcal{O}$.

</div>

## Opening Problem

In Chapters 09 and 10, cryptographic groups were built from modular integer multiplication. To achieve $128$-bit security with $256$-bit keys ($12\times$ smaller than RSA-$3072$), modern cryptography turns to the geometry of **elliptic curves**.

**Question:** How does a smooth cubic curve in $\mathbb{R}^2$ become an **Abelian group**?

## Intuition and Exploration

An elliptic curve $E: y^2 = x^3 + ax + b$ is symmetric across the $x$-axis: if $P = (x, y) \in E$, then $-P = (x, -y) \in E$.

1. **Adding $P \neq \pm Q$:** Draw the chord through $P$ and $Q$; it intersects $E$ at a unique third point $R'$. Reflect across the $x$-axis to define $P + Q = -R'$.
2. **Doubling $P$ ($y_P \neq 0$):** Draw the tangent line at $P$, intersect $E$ at $R'$, and reflect to get $2P = -R'$.
3. **Point at infinity $\mathcal{O}$:** A vertical line through $P$ and $-P$ meets $E$ at $\mathcal{O}$, the group identity: $P + (-P) = \mathcal{O}$ and $P + \mathcal{O} = P$.

## Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">

**Definition 1 (Elliptic Curve over $\mathbb{R}$).** For $a, b \in \mathbb{R}$ with $4a^3 + 27b^2 \neq 0$,

$$
E(\mathbb{R}) = \{(x, y) \in \mathbb{R}^2 : y^2 = x^3 + ax + b\} \cup \{\mathcal{O}\}
$$

forms an **Abelian group** under point addition.

</div>

<div class="textbook-statement" markdown="1">

**Algebraic Addition Formulas ($P = (x_1, y_1), Q = (x_2, y_2) \neq \mathcal{O}$):**

If $x_1 = x_2$ and $y_1 = -y_2$, then $P + Q = \mathcal{O}$. Otherwise:

$$
\lambda = \begin{cases}
\dfrac{y_2 - y_1}{x_2 - x_1}, & P \neq Q,\\[6pt]
\dfrac{3x_1^2 + a}{2y_1}, & P = Q,\; y_1 \neq 0,
\end{cases}
\qquad
x_3 = \lambda^2 - x_1 - x_2, \qquad y_3 = \lambda(x_1 - x_3) - y_1.
$$

</div>

## Worked Examples and Computation

<div class="textbook-example" markdown="1">

**Example 1.** On $E: y^2 = x^3 - 7x + 10$ ($4(-7)^3 + 27(10)^2 = 1328 \neq 0$), let $P = (1, 2)$ and $Q = (3, 4)$.

- $P + Q$: $\lambda = \frac{4-2}{3-1} = 1$, $x_3 = 1 - 1 - 3 = -3$, $y_3 = 1(1 - (-3)) - 2 = 2 \implies (-3, 2)$.
- $2P$: $\lambda = \frac{3(1)^2 - 7}{4} = -1$, $x_3 = 1 - 1 - 1 = -1$, $y_3 = -1(1 - (-1)) - 2 = -4 \implies (-1, -4)$.

</div>

## Applications

These exact rational formulas $\lambda, x_3, y_3$ transfer verbatim to finite fields $\mathbb{F}_p$ (replacing division by modular inversion), avoiding floating-point precision loss.

## Exercises and Extensions

### Tier 1: Computational

On $E: y^2 = x^3 + 17$, let $P = (-1, 4)$ and $Q = (2, 5)$. Compute $P + Q$ and $2P$.

<details markdown="1">
<summary>Answer</summary>

$P + Q = (-8/9, -109/27)$ and $2P = (137/64, -2651/512)$.

</details>

### Tier 2: Conceptual

Why do we reflect the third intersection $R'$ across the $x$-axis instead of defining $P + Q = R'$?

<details markdown="1">
<summary>Answer</summary>

Without reflection, $\mathcal{O}$ would not act as an identity element and the operation would fail associativity.

</details>

### Tier 3: Analytical & Proofs

Use Vieta's formulas on the intersection of $y = \lambda x + \nu$ and $y^2 = x^3 + ax + b$ to derive $x_3 = \lambda^2 - x_1 - x_2$.

<details markdown="1">
<summary>Answer</summary>

Expanding $(\lambda x + \nu)^2 = x^3 + ax + b$ gives $x^3 - \lambda^2 x^2 + \dots = 0$, so the sum of roots is $x_1 + x_2 + x_3 = \lambda^2$.

</details>

### Tier 4: Comparative & Critical Thinking

What happens geometrically when $4a^3 + 27b^2 = 0$, and why are singular curves forbidden in cryptography?

<details markdown="1">
<summary>Answer</summary>

The curve develops a cusp or node; the smooth part becomes isomorphic to $(\mathbb{F}_p, +)$ or $\mathbb{F}_p^\times$, making the discrete logarithm easy.

</details>

### Tier 5: Exploratory

Verify associativity $(P + Q) + R = P + (Q + R)$ on $y^2 = x^3 - 7x + 10$ with $P = (1, 2), Q = (3, 4), R = (5, 10)$.

**Additional Practice.** Implement exact rational point addition in Python using `fractions.Fraction`.

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- Elliptic curves $y^2 = x^3 + ax + b$ ($4a^3 + 27b^2 \neq 0$) with $\mathcal{O}$ form an Abelian group.
- Algebraic formulas use slope $\lambda$ and $x_3 = \lambda^2 - x_1 - x_2$, $y_3 = \lambda(x_1 - x_3) - y_1$.
- The same algebraic formulas power ECC over finite fields $\mathbb{F}_p$.

</div>

## References

- J. Silverman, J. Tate, *Rational Points on Elliptic Curves*, Chapter 1.
- D. Hankerson, A. Menezes, S. Vanstone, *Guide to Elliptic Curve Cryptography*, Chapter 3.
