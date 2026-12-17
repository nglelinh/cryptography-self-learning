---
layout: post
title: "Modern Applications"
chapter: '14'
order: 10
lang: en
categories:
- chapter14
excerpt: "How ZKP, MPC/TSS, commitments, and FHE combine inside zk-rollups, confidential transactions, MPC wallets, PSI, and privacy-preserving ML."
---

<div class="textbook-objectives" markdown="1">

**Learning Objectives.** After this lesson, you will be able to:

- match each Chapter 14 primitive (ZKP, MPC, OT, AHE/FHE, ring signatures) to its real-world application;
- evaluate trade-offs in **compute cost, proof size, and trust assumptions**;
- spot common deployment pitfalls such as missing range proofs.

</div>

## Opening Problem

Modern cryptographic systems rarely deploy one primitive alone. Wallets, Layer-2 rollups, and private analytics platforms compose **multiple Chapter 14 building blocks** like Lego bricks.

## Intuition and Discovery

- Prove correct execution privately $\implies$ **zk-SNARK / STARK**.
- Split signing authority with no single point of failure $\implies$ **Shamir + MPC / TSS**.
- Compute on encrypted user data $\implies$ **Paillier / FHE**.
- Sign anonymously within a group $\implies$ **Ring Signatures**.

## Definitions and Main Results

| Application | Primary Primitives | Security Goal | Key Bottleneck |
| :--- | :--- | :--- | :--- |
| **zk-Rollup** | zk-SNARK / STARK | Succinct verifiable execution | Prover time |
| **Confidential Tx** | Pedersen, Bulletproofs, ring sigs | Hide amounts & parties | Proof size |
| **MPC Wallet** | Shamir $(t, n)$, Paillier, OT | No single point of failure | Interaction rounds |
| **Password Checkup** | OT / OPRF-based PSI | Never expose plaintext passwords | Bandwidth |
| **Private ML** | CKKS / TFHE / SNARK | Hide medical data or weights | $10^2$–$10^4\times$ overhead |

## Worked Example

In a **confidential transaction** using Pedersen commitments $C = g^v h^r$, spending $v_{\mathrm{in}} = 10$ into $v_1 = 7, v_2 = 3$ with $r_{\mathrm{in}} = r_1 + r_2$ allows anyone to check $C_1 \cdot C_2 = C_{\mathrm{in}}$ without seeing the values. Without a **range proof** (e.g., Bulletproofs), however, a cheater could set $v_1 = 100$ and $v_2 = -90 \equiv q - 90$ to mint money out of thin air.

## Applications

These constructions power breached-password alerting in browsers, confidential ledgers, and exchange **Proof of Solvency** systems combining Merkle sum trees with zk-SNARKs.

## Exercises and Extensions

### Tier 1: Computational

If $r_{\mathrm{in}} = 12$ and $r_1 = 5$, what value of $r_2$ balances $C_{\mathrm{in}} = C_1 \cdot C_2$?

<details markdown="1">
<summary>Hint / Solution</summary>
$r_2 = 12 - 5 = 7$.
</details>

### Tier 2: Proof / Application

Explain why Pedersen-based confidential transactions require **range proofs** ($0 \le v < 2^{64}$).

<details markdown="1">
<summary>Hint / Solution</summary>
Modular wrap-around lets a huge positive number representing $-90$ balance a forged positive output unless every output is proven non-negative and bounded.
</details>

### Tier 3: Analysis

Why is **Proof of Assets** alone insufficient for **Proof of Solvency**?

<details markdown="1">
<summary>Hint / Solution</summary>
Without a binding **Proof of Liabilities** (sum of user balances), users cannot verify assets exceed total obligations.
</details>

### Tier 4: Practice / Coding

Verify the homomorphic property $C(v_1, r_1)\cdot C(v_2, r_2) = C(v_1 + v_2, r_1 + r_2)$ using `labs/chapter14/lab14_shamir_pedersen.py`.

<details markdown="1">
<summary>Hint / Solution</summary>
Verified automatically inside `test_pedersen_commitment` in `labs/chapter14/test_lab14.py`.
</details>

### Tier 5: Exploratory

Compare **Linkable Ring Signatures** and **Group Signatures** for anonymous e-voting and double-spend prevention.

**Additional Practice.**

1. Give one advantage and one trade-off of **MPC wallets** versus on-chain **multisig**.
2. In a zk-rollup, what happens to user funds if the prover goes offline?

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- Production systems compose **ZKP**, **MPC/TSS**, **FHE/AHE**, and **ring signatures**.
- **Pedersen commitments** require **range proofs** to prevent negative-value wrap-around attacks.
- Every deployment navigates the trade-off triangle of **compute, bandwidth, and trust assumptions**.

</div>

## References

- Bünz, B., et al. (2018). *Bulletproofs: Short Proofs for Confidential Transactions and More*. IEEE S&P.
