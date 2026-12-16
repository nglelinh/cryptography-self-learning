---
layout: post
title: "Introduction to Pairings and BLS Signatures"
chapter: '11'
order: 7
lang: en
categories:
- chapter11
excerpt: "Bilinear pairings e: G₁ × G₂ → G_T, bilinearity e([a]P, [b]Q) = e(P, Q)^{ab}, pairing-friendly curves (BLS12-381), and non-interactive BLS signature aggregation."
---

<div class="textbook-objectives" markdown="1">

**Learning Objectives.** After this lesson, you will be able to:

- state the three axioms of a **bilinear pairing** $e: G_1 \times G_2 \to G_T$;
- explain why pairings solve DDH in $G_1$ while keeping CDH/BDH hard;
- trace **BLS signing, verification, and signature aggregation** (plus Proof-of-Possession defense against rogue keys).

</div>

## Opening Problem

In Proof-of-Stake blockchains like Ethereum 2.0, tens of thousands of validators sign every block. Storing $30,000$ separate $64$-byte signatures consumes nearly $2$ MB per slot. **BLS signatures** aggregate all $30,000$ signatures into a single **$48$-byte** point.

**Question:** What algebraic map lets us verify products of secret scalars in the exponent without revealing the secrets?

## Intuition and Exploration

A bilinear pairing $e: G_1 \times G_2 \to G_T$ satisfies $e([a]P, [b]Q) = e(P, Q)^{ab}$. With $pk = [sk]G_2$ and $\sigma = [sk]H(m) \in G_1$, verification simply checks $e(\sigma, G_2) = e(H(m), pk)$, and aggregating signatures is plain point addition $\sigma_{\text{agg}} = \sum \sigma_i$.

## Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">

**Definition 1 (Bilinear Pairing).** For prime-order-$n$ cyclic groups $G_1, G_2, G_T$, $e: G_1 \times G_2 \to G_T$ is: (1) **bilinear**: $e([a]P, [b]Q) = e(P, Q)^{ab}$; (2) **non-degenerate**: $e(G_1, G_2) \neq 1_{G_T}$; (3) **efficiently computable** (Miller's algorithm).

</div>

<div class="textbook-definition" markdown="1">

**Definition 2 (BLS Signature).** With hash-to-curve $H: \{0,1\}^* \to G_1$: $pk = [sk]G_2$, $\sigma = [sk]H(m)$, verify $e(\sigma, G_2) = e(H(m), pk)$.

</div>

## Worked Examples and Computation

<div class="textbook-example" markdown="1">

**Example 1 (Aggregation & Rogue-Key Defense).** For Alice and Bob signing $m$, $\sigma_{\text{agg}} = \sigma_1 + \sigma_2$ verifies against $pk_1 + pk_2$ because $e(\sigma_1 + \sigma_2, G_2) = e(H(m), pk_1 + pk_2)$. Systems require **Proof of Possession (PoP)** so an attacker cannot register $pk_2 = [sk_2']G_2 - pk_1$ to forge aggregate signatures.

</div>

## Applications

Pairings on **BLS12-381** power Ethereum 2.0 consensus, Identity-Based Encryption (Boneh–Franklin), and zk-SNARKs (Groth16, KZG commitments).

## Exercises and Extensions

### Tier 1: Computational

Given $e(P, Q) = g \in G_T$ of order $n = 11$, compute $e([3]P, [4]Q)$ in terms of $g$.

<details markdown="1">
<summary>Answer</summary>

$g^{12 \bmod 11} = g$.

</details>

### Tier 2: Conceptual

Why does a symmetric pairing $e: G \times G \to G_T$ make DDH easy while CDH remains hard?

<details markdown="1">
<summary>Answer</summary>

Checking $e([a]G, [b]G) == e(G, C)$ decides whether $C = [ab]G$, solving DDH without computing $[ab]G$.

</details>

### Tier 3: Analytical & Proofs

Write the verification equation for $N$ aggregated BLS signatures on *distinct* messages $m_1, \dots, m_N$.

<details markdown="1">
<summary>Answer</summary>

$e(\sigma_{\text{agg}}, G_2) = \prod_{i=1}^N e(H(m_i), pk_i)$.

</details>

### Tier 4: Comparative & Critical Thinking

Compare BLS12-381 vs. Ed25519 on signature size, aggregation capability, and single-signature verification speed.

<details markdown="1">
<summary>Answer</summary>

BLS12-381 gives $48$-byte signatures and non-interactive aggregation, whereas Ed25519 verifies $10$–$30\times$ faster without pairing arithmetic.

</details>

### Tier 5: Exploratory

Explain why BLS12-381 chooses embedding degree $k = 12$ and $381$-bit $p$ ($p^{12} \approx 4572$ bits) to resist Index Calculus in $G_T$.

**Additional Practice.** Review the IRTF BLS signature specification (`BLS12-381`).

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- Pairings satisfy $e([a]P, [b]Q) = e(P, Q)^{ab}$.
- BLS produces $48$-byte signatures with non-interactive aggregation, protected by PoP against rogue keys.
- Essential for Ethereum 2.0, IBE, and zk-SNARKs.

</div>

## References

- D. Boneh, B. Lynn, H. Shacham, *Short Signatures from the Weil Pairing*, ASIACRYPT 2001.
- A. Joux, *A One Round Protocol for Tripartite Diffie–Hellman*, ANTS 2000.
