---
layout: post
title: "Oblivious Transfer and Yao's Garbled Circuits"
chapter: '14'
order: 5
lang: en
categories:
- chapter14
excerpt: "1-out-of-2 Oblivious Transfer (OT), Yao's garbled circuits, and the millionaires' problem in secure two-party computation."
---

<div class="textbook-objectives" markdown="1">

**Learning Objectives.** After this lesson, you will be able to:

- define **1-out-of-2 Oblivious Transfer (OT)** and implement a Diffie–Hellman-style protocol;
- explain how a Boolean gate is **garbled** using symmetric encryption keys;
- describe the privacy guarantees for both garbler and evaluator in **Yao's protocol**.

</div>

## Opening Problem

Two millionaires Alice and Bob want to learn who is richer without revealing either net worth. More generally, they wish to evaluate any function $f(x, y)$ revealing only the output and nothing about the other party's private input.

## Intuition and Discovery

Yao (1982, 1986) represents $f$ as a Boolean circuit. Alice assigns two random keys $(K_w^0, K_w^1)$ to every wire $w$ and encrypts each row of every gate's truth table, then shuffles the four ciphertexts. Bob obtains the wire keys for his own private input bits via **1-out-of-2 Oblivious Transfer**, so Alice never learns Bob's input and Bob never learns the unused keys.

## Definitions and Main Results

**1-out-of-2 OT:** Sender holds $(m_0, m_1)$; Receiver holds choice bit $c \in \{0, 1\}$. At the end, Receiver learns only $m_c$ and Sender learns nothing about $c$.

**Chou–Orlandi-style OT** in $\langle g \rangle$:

1. Sender picks $a$, sends $A = g^a \bmod p$.
2. Receiver picks $b$, sends $B = g^b$ if $c = 0$, or $B = A g^b$ if $c = 1$.
3. Sender computes $k_0 = B^a$, $k_1 = (B A^{-1})^a$, and masks $m_0, m_1$ under $k_0, k_1$.
4. Receiver computes $k_R = A^b$, matching exactly $k_c$.

**Garbled gate:** for each $(i, j) \in \{0, 1\}^2$, Alice creates $c_{i, j} = \mathrm{Enc}_{K_u^i, K_v^j}(K_w^{g(i, j)})$ and shuffles the four rows.

## Worked Example

In $\mathbb{F}_{467}^*$ with $g = 4$, $(m_0, m_1) = (111, 333)$, $a = 17$, $b = 29$, and $c = 1$: Bob sends $B = A \cdot 4^{29}$, so Alice derives $k_1 = (B A^{-1})^{17} = 4^{17\cdot 29}$. Bob computes $k_R = A^{29} = 4^{17\cdot 29} = k_1$ and decrypts $m_1 = 333$.

## Applications

OT and garbled circuits power private auctions, **Private Set Intersection (PSI)** (e.g., breached-password checks), cross-institution analytics, and 2PC wallets. Optimizations like **Free-XOR** and **Half-Gates** cut bandwidth dramatically.

## Exercises and Extensions

### Tier 1: Computational

How many random wire keys are needed to garble a single 2-input `AND` gate?

<details markdown="1">
<summary>Hint / Solution</summary>
Each wire has $2$ keys ($0$ and $1$). Three wires (two inputs, one output) require $6$ keys.
</details>

### Tier 2: Proof / Application

Prove that in the Chou–Orlandi-style OT, $k_R = k_c$ for both $c = 0$ and $c = 1$.

<details markdown="1">
<summary>Hint / Solution</summary>
If $c = 0$, $k_0 = (g^b)^a = g^{ab} = A^b = k_R$. If $c = 1$, $k_1 = ((Ag^b)A^{-1})^a = g^{ab} = A^b = k_R$.
</details>

### Tier 3: Analysis

Why is textbook Yao only secure against **semi-honest** adversaries? What can a malicious garbler do?

<details markdown="1">
<summary>Hint / Solution</summary>
A malicious garbler can garble a different circuit that simply outputs the evaluator's private input. Defenses include cut-and-choose or authenticated garbling.
</details>

### Tier 4: Practice / Coding

Run `simple_dh_ot_demo` in `labs/chapter14/lab14_paillier_ot.py` with `choice_bit = 0` and `choice_bit = 1`.

<details markdown="1">
<summary>Hint / Solution</summary>
Returns `111` for `0` and `333` for `1`.
</details>

### Tier 5: Exploratory

Explain **IKNP OT Extension**: how $128$ base public-key OTs bootstrap millions of fast symmetric-key OTs.

**Additional Practice.**

1. Why must the four rows of each garbled gate be shuffled?
2. Give a real-world enterprise example reducible to the millionaires' problem ($x < y$).

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- **1-out-of-2 OT** lets a receiver obtain $m_c$ without revealing $c$ or learning $m_{1-c}$.
- **Yao's garbled circuits** assign key pairs to wires and encrypt shuffled truth-table rows.
- Together they enable secure two-party evaluation of arbitrary functions $f(x, y)$.

</div>

## References

- Yao, A. C. (1986). *How to Generate and Exchange Secrets*. FOCS.
- Chou, T., & Orlandi, C. (2015). *The Simplest Protocol for Oblivious Transfer*. LATINCRYPT.
