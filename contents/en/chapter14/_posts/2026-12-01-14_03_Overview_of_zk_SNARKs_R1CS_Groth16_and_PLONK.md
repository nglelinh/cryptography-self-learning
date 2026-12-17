---
layout: post
title: "Overview of zk-SNARKs: R1CS, QAP, Groth16, and PLONK"
chapter: '14'
order: 3
lang: en
categories:
- chapter14
excerpt: "From arithmetic circuits to Rank-1 Constraint Systems (R1CS), Quadratic Arithmetic Programs (QAP), and comparing Groth16 with PLONK."
---

<div class="textbook-objectives" markdown="1">

**Learning Objectives.** After this lesson, you will be able to:

- explain each letter of **zk-SNARK** (Zero-Knowledge Succinct Non-Interactive Argument of Knowledge);
- encode a simple computation as an **arithmetic circuit** and **R1CS**;
- compare the **trusted setup**, proof size, and verification cost of **Groth16**, **PLONK**, and **STARKs**.

</div>

## Opening Problem

Schnorr proofs handle concise algebraic relations like $y = g^x$. A zk-rollup, however, wants to prove: *"I validly executed $1000$ transactions, verified $1000$ signatures, and updated the Merkle root"* — with a proof of only a few hundred bytes that verifies in milliseconds. That is the domain of **zk-SNARKs**.

## Intuition and Discovery

Rather than checking every gate one by one, a SNARK **encodes the entire computation into polynomials**. By the Schwartz–Zippel lemma, two distinct degree-$d$ polynomials over a large field $\mathbb{F}_p$ rarely agree at a random point $\tau$. Millions of gate checks collapse into **one polynomial divisibility check** evaluated at a hidden point $\tau$.

## Definitions and Main Results

Classical arithmetization pipeline:

1. **Arithmetic circuit:** decompose a program into addition and multiplication gates over $\mathbb{F}_p$.
2. **R1CS:** with witness vector $\mathbf{z} = (1, \text{inputs}, \text{witness})$, each constraint enforces:

$$(\mathbf{a}_i \cdot \mathbf{z}) \cdot (\mathbf{b}_i \cdot \mathbf{z}) = (\mathbf{c}_i \cdot \mathbf{z}).$$

3. **QAP:** interpolate matrix columns into polynomials $u_j(X), v_j(X), w_j(X)$ over roots $r_1, \dots, r_m$, with vanishing polynomial $t(X) = \prod_i (X - r_i)$. Satisfaction is equivalent to $t(X)$ dividing:

$$p(X) = \left(\sum_j z_j u_j(X)\right)\left(\sum_j z_j v_j(X)\right) - \sum_j z_j w_j(X).$$

| Proof System | Arithmetization | Trusted Setup | Proof Size | Verification |
| :--- | :--- | :--- | :--- | :--- |
| **Groth16** | R1CS / QAP | Circuit-specific | Tiny ($\sim 128$–$200$ B) | Very fast ($3$ pairings) |
| **PLONK** | PLONKish gates + copy | Universal & updatable | Small ($\sim 400$–$800$ B) | Fast (KZG commitments) |
| **STARK** | AIR | None (transparent) | Larger ($50$–$200$ KB) | Fast, post-quantum |

## Worked Example

Encode $f(x) = x^3 + x + 5 = y$ with $v_1 = x^2$, $v_2 = v_1 x$, and $\mathbf{z} = (1, x, y, v_1, v_2)$:

- Constraint 1 ($x \cdot x = v_1$): $\mathbf{a}_1 = (0,1,0,0,0), \mathbf{b}_1 = (0,1,0,0,0), \mathbf{c}_1 = (0,0,0,1,0)$.
- Constraint 2 ($v_1 \cdot x = v_2$): $\mathbf{a}_2 = (0,0,0,1,0), \mathbf{b}_2 = (0,1,0,0,0), \mathbf{c}_2 = (0,0,0,0,1)$.
- Constraint 3 ($(v_2 + x + 5) \cdot 1 = y$): $\mathbf{a}_3 = (5,1,0,0,1), \mathbf{b}_3 = (1,0,0,0,0), \mathbf{c}_3 = (0,0,1,0,0)$.

For $x = 3$: $v_1 = 9, v_2 = 27, y = 35$, satisfying all three constraints.

## Applications

zk-SNARKs power **Zcash** shielded transactions, Ethereum **zk-rollups** (zkSync, Scroll, Starknet), and **zkML** for verifiable model inference without exposing proprietary weights.

## Exercises and Extensions

### Tier 1: Computational

Verify whether $\mathbf{z} = (1, 2, 15, 4, 8)$ satisfies all three R1CS constraints above.

<details markdown="1">
<summary>Hint / Solution</summary>
$2\cdot 2 = 4$, $4\cdot 2 = 8$, and $(8 + 2 + 5)\cdot 1 = 15$. All three hold.
</details>

### Tier 2: Proof / Application

Write the single R1CS constraint enforcing that $x \in \{0, 1\}$ with $\mathbf{z} = (1, x)$.

<details markdown="1">
<summary>Hint / Solution</summary>
Set $\mathbf{a} = (0, 1)$, $\mathbf{b} = (-1, 1)$, $\mathbf{c} = (0, 0)$ to enforce $x(x - 1) = 0$.
</details>

### Tier 3: Analysis

Why does leaking the **toxic waste** $\tau$ in Groth16's trusted setup completely break soundness?

<details markdown="1">
<summary>Hint / Solution</summary>
Knowing $\tau$ lets an attacker evaluate $h(\tau) = p(\tau)/t(\tau)$ directly even when $t(X) \nmid p(X)$, forging proofs for false statements.
</details>

### Tier 4: Practice / Coding

Write a small Python script interpolating the three R1CS constraints at $r = 1, 2, 3$ over $\mathbb{F}_{97}$ and verifying $p(1) = p(2) = p(3) = 0$.

<details markdown="1">
<summary>Hint / Solution</summary>
When $\mathbf{z}$ is valid, $p(X)$ vanishes at every root of $t(X) = (X-1)(X-2)(X-3)$, so $t(X) \mid p(X)$.
</details>

### Tier 5: Exploratory

Compare **KZG polynomial commitments** (pairing-based, trusted setup) against **FRI** (hash-based, transparent, post-quantum) used in STARKs.

**Additional Practice.**

1. Why do bitwise hashes like SHA-256 require far more R1CS constraints than algebraic hashes like Poseidon?
2. Explain why a multi-party trusted setup ceremony remains secure as long as at least one participant destroys their secret share.

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- zk-SNARKs turn general computations into **circuits $\to$ R1CS $\to$ QAP**, checking $t(X) \mid p(X)$.
- **Groth16** produces the smallest proofs with circuit-specific setup; **PLONK** uses a universal updatable setup.
- **STARKs** eliminate trusted setup via FRI and hash functions at the cost of larger proofs.

</div>

## References

- Groth, J. (2016). *On the Size of Pairing-Based Non-interactive Arguments*. EUROCRYPT.
- Gabizon, A., Williamson, Z. J., & Ciobotaru, O. (2019). *PLONK*. ePrint.
