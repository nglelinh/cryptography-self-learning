---
layout: post
title: "LWE, Ring-LWE, and Module-LWE"
chapter: '15'
order: 3
lang: en
categories:
- chapter15
excerpt: "Regev's Learning With Errors (2005), 1-bit encryption with error bounds, and why Module-LWE powers NIST PQC standards."
---

<div class="textbook-objectives" markdown="1">

**Learning Objectives.** After this lesson, you will be able to:

- state **Search-LWE** and **Decision-LWE**;
- trace **Regev 1-bit encryption/decryption** and its $|e| < q/4$ noise bound;
- compare **Plain LWE**, **Ring-LWE**, and **Module-LWE** for key size and structure.

</div>

## Opening Problem

Solving $A\mathbf{s} = \mathbf{b} \pmod q$ is trivial via Gaussian elimination. Adding tiny random noise $\mathbf{e}$ to get $\mathbf{b} = A\mathbf{s} + \mathbf{e} \pmod q$ destroys elimination completely — yielding a problem with worst-case lattice hardness reductions.

## Intuition and Discovery

Finding $\mathbf{s}$ from $\mathbf{b} = A\mathbf{s} + \mathbf{e}$ is geometrically a bounded-distance CVP instance. Regev (2005) proved that breaking average-case LWE implies solving worst-case lattice problems in high dimensions.

## Definitions and Main Results

- **Search-LWE:** recover $\mathbf{s}$ from $(A, A\mathbf{s} + \mathbf{e} \bmod q)$.
- **Decision-LWE:** distinguish $(A, A\mathbf{s} + \mathbf{e} \bmod q)$ from uniform $(A, \mathbf{u})$.
- **Regev encryption:** pick random subset $S$, send $\mathbf{u} = \sum_{i\in S} \mathbf{a}_i$, $v = \sum_{i\in S} b_i + m\lfloor q/2\rfloor \bmod q$. Decryption recovers $m$ correctly whenever $|\sum_{i\in S} e_i| < q/4$.

| Variant | Algebra | Key Size | Notes |
| :--- | :--- | :--- | :--- |
| **Plain LWE** | Matrix $A \in \mathbb{Z}_q^{n\times n}$ | $O(n^2)$ | Simplest assumption, slow |
| **Ring-LWE** | $R_q = \mathbb{Z}_q[X]/(X^N+1)$ | $O(N)$ | Fast via NTT |
| **Module-LWE** | $k \times k$ matrix over $R_q$ | $O(kN)$ | **Used in ML-KEM & ML-DSA** |

## Worked Example

For $q = 97$, $\mathbf{s} = [3, 1, 2]$, $\mathbf{e} = [1, -1, 2, 0]$, summing rows $0$ and $2$ gives total noise $e_0 + e_2 = 3 \ll 24 = \lfloor 97/4\rfloor$, so both $m = 0$ and $m = 1$ decrypt accurately.

## Applications

Module-LWE fixes $N = 256$ (reusing one fast NTT multiplier) and scales security cleanly via $k \in \{2, 3, 4\}$.

## Exercises and Extensions

### Tier 1: Computational

If $q = 97$, $e_0 = 15$, $e_2 = 14$, what happens when encrypting $m = 0$?

<details markdown="1">
<summary>Hint / Solution</summary>
The centered difference is $29 > 24$, causing a **decryption error** (outputs $1$).
</details>

### Tier 2: Proof / Application

Why is multiplication in $\mathbb{Z}_q[X]/(X^N + 1)$ called **negacyclic**?

<details markdown="1">
<summary>Hint / Solution</summary>
Since $X^N \equiv -1$, terms wrapping past degree $N - 1$ flip sign ($X^{N+r} \equiv -X^r$).
</details>

### Tier 3: Analysis

Why do many cryptographers prefer **Module-LWE** over pure **Ring-LWE**?

<details markdown="1">
<summary>Hint / Solution</summary>
Module-LWE hedges against algebraic structure attacks targeting single ideal lattices while retaining NTT efficiency.
</details>

### Tier 4: Practice / Coding

Test the noise threshold interactively in Tab 1 of `interactives/chapter15/pqc_lab.html` and run `test_lwe_roundtrip_and_noise_bound` in `labs/chapter15/test_lab15.py`.

<details markdown="1">
<summary>Hint / Solution</summary>
Decryption stays correct for $|e_0 + e_2| \le 24$ and flips once it exceeds $24$.
</details>

### Tier 5: Exploratory

Explain how the **Number Theoretic Transform (NTT)** speeds up degree-$255$ polynomial multiplication to $O(N\log N)$.

**Additional Practice.**

1. Why can ML-KEM transmit matrix $A$ as just a $32$-byte seed?
2. Contrast **Search-LWE** and **Decision-LWE**.

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- **LWE** hides a secret vector behind small additive noise, reducing from worst-case lattice problems.
- Regev decryption succeeds whenever total noise stays below $q/4$.
- **Module-LWE** balances speed, compact keys, and security in NIST standards.

</div>

## References

- Regev, O. (2005). *On Lattices, Learning with Errors*. STOC.
