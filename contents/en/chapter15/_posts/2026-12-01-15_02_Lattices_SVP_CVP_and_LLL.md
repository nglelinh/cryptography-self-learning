---
layout: post
title: "Lattices, SVP, CVP, and the LLL Algorithm"
chapter: '15'
order: 2
lang: en
categories:
- chapter15
excerpt: "Lattice geometry, determinant invariance, SVP and CVP hardness, and 2D Gauss–Lagrange / LLL basis reduction."
---

<div class="textbook-objectives" markdown="1">

**Learning Objectives.** After this lesson, you will be able to:

- define a **lattice** $\mathcal{L}(B)$, good vs. bad bases, and the **lattice determinant** $\det(\mathcal{L})$;
- state the **Shortest Vector Problem (SVP)** and **Closest Vector Problem (CVP)**;
- execute **2D Gauss–Lagrange / LLL reduction** by hand and explain why high dimension defeats LLL.

</div>

## Opening Problem

Finding the closest grid point in 2D takes a glance; doing the same in dimension $n = 500$ given a wildly skewed basis defeats both classical and quantum computers.

## Intuition and Discovery

Every valid basis of a lattice $\mathcal{L}$ is related by a unimodular integer matrix $U$ ($\det U = \pm 1$), leaving $\det(\mathcal{L}) = |\det B|$ invariant even when basis vectors vary hugely in length and angle.

## Definitions and Main Results

$$\mathcal{L}(B) = \left\{\sum_{i=1}^n z_i \mathbf{b}_i \;\middle|\; z_i \in \mathbb{Z}\right\}.$$

- **SVP:** find a nonzero $\mathbf{v} \in \mathcal{L}$ minimizing $\|\mathbf{v}\|$.
- **CVP:** given $\mathbf{t} \in \mathbb{R}^m$, find $\mathbf{v} \in \mathcal{L}$ minimizing $\|\mathbf{t} - \mathbf{v}\|$.
- **Minkowski bound:** $\lambda_1(\mathcal{L}) \le \sqrt{n}\det(\mathcal{L})^{1/n}$.
- **LLL (1982):** runs in polynomial time, returning vectors within $2^{(n-1)/2}\lambda_1(\mathcal{L})$ — harmless for $n \ge 500$.

## Worked Example

Reducing $b_1 = (201, 37), b_2 = (1648, 297)$ ($\det = 1279$):

- $\mu = 8 \implies b_2 \leftarrow (40, 1)$, swap to $b_1 = (40, 1), b_2 = (201, 37)$.
- $\mu = 5 \implies b_2 \leftarrow (1, 32)$, swap to $b_1 = (1, 32), b_2 = (40, 1)$, then $\mu = 0$ and stop.

Determinant stays $1279$ while shortest length drops from $204.4$ to $32.0$.

## Applications

Approximate SVP/CVP underpins **ML-KEM**, **ML-DSA**, and **FHE**, while LLL itself powers cryptanalysis (Coppersmith RSA attacks, biased-nonce ECDSA recovery).

## Exercises and Extensions

### Tier 1: Computational

Reduce $b_1 = (1, 0), b_2 = (100, 1)$ using Gauss–Lagrange reduction.

<details markdown="1">
<summary>Hint / Solution</summary>
$\mu = 100 \implies b_2 \leftarrow (0, 1)$, determinant stays $1$.
</details>

### Tier 2: Proof / Application

Prove $\mathbf{b}_2 \leftarrow \mathbf{b}_2 - \mu\mathbf{b}_1$ ($\mu \in \mathbb{Z}$) preserves both $\mathcal{L}$ and $\det(\mathcal{L})$.

<details markdown="1">
<summary>Hint / Solution</summary>
It multiplies $B$ by an integer matrix $U$ with $\det(U) = 1$, which is invertible over $\mathbb{Z}$.
</details>

### Tier 3: Analysis

Why does **Babai's Nearest Plane** fail badly on a skewed basis?

<details markdown="1">
<summary>Hint / Solution</summary>
The fundamental parallelepipeds are extremely thin and elongated, causing coordinate rounding to miss the true closest point by far.
</details>

### Tier 4: Practice / Coding

Run `lll_2d` in `labs/chapter15/lab15_lwe_lll.py` and Tab 2 of `interactives/chapter15/pqc_lab.html`.

<details markdown="1">
<summary>Hint / Solution</summary>
Reduces $(201, 37), (1648, 297)$ to $(1, 32), (40, 1)$ with invariant determinant $1279$.
</details>

### Tier 5: Exploratory

Contrast polynomial-time **LLL** with block-size-$\beta$ **BKZ** reduction used to benchmark ML-KEM/ML-DSA security.

**Additional Practice.**

1. Why do we round $\mu$ to the nearest integer instead of taking the floor?
2. Compute Minkowski's upper bound on $\lambda_1$ for a 4D lattice of determinant $100$.

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- Lattice determinant $\det(\mathcal{L})$ is basis-invariant under unimodular transforms.
- High-dimensional approximate **SVP/CVP** is believed hard even for quantum computers.
- **LLL** runs in polynomial time but only approximates within $2^{(n-1)/2}$.

</div>

## References

- Lenstra, A. K., Lenstra, H. W., & Lovász, L. (1982). *Factoring Polynomials with Rational Coefficients*. Math. Ann.
