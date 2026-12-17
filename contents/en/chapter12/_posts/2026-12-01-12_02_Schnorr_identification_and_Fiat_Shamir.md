---
layout: post
title: "Schnorr Identification and the Fiat–Shamir Transform"
chapter: '12'
order: 2
lang: en
categories:
- chapter12
excerpt: "Schnorr's 3-move Sigma protocol (Commit, Challenge, Response), Completeness, Special Soundness, HVZK, and turning interactive proofs into signatures via Fiat–Shamir."
---

<div class="textbook-objectives" markdown="1">

**Learning Objectives.** After this lesson, you will be able to:

- trace the 3-move **Schnorr Sigma protocol**;
- verify **Completeness**, **Special Soundness**, and **HVZK**;
- explain how the **Fiat–Shamir transform** replaces the verifier's challenge with $e = H(r \parallel y \parallel m)$.

</div>

## Opening Problem

How can Alice prove she knows secret $x$ for $y = g^x \bmod p$ without leaking $x$, and how can an interactive proof become a static digital signature?

**Question:** How does Schnorr's 3-move protocol work, and why does hashing turn it into an EUF-CMA signature?

## Intuition and Exploration

1. **Commit:** Alice samples $k \xleftarrow{\$} \mathbb{Z}_q$ and sends $r = g^k \bmod p$.
2. **Challenge:** Bob sends random $e \xleftarrow{\$} \mathbb{Z}_q$.
3. **Response:** Alice replies $s = (k + ex) \bmod q$; Bob checks $g^s \equiv r \cdot y^e \pmod p$.
4. **Fiat–Shamir (1986):** Alice computes $e = H(r \parallel y \parallel m)$ herself in the Random Oracle Model, binding $(r, s)$ non-interactively to message $m$.

## Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">

**Definition 1 (Sigma Protocol Properties).**
1. **Completeness:** Honest prover always convinces the verifier.
2. **Special Soundness:** Two valid transcripts $(r, e_1, s_1)$ and $(r, e_2, s_2)$ ($e_1 \neq e_2$) extract $x = (s_1 - s_2)(e_1 - e_2)^{-1} \bmod q$.
3. **HVZK:** A simulator picks $s, e \xleftarrow{\$} \mathbb{Z}_q$ and sets $r = g^s y^{-e}$ without knowing $x$.

</div>

<div class="textbook-theorem" markdown="1">

**Theorem 1 (Fiat–Shamir Security — Pointcheval, Stern 1996).** Applying Fiat–Shamir to a Sigma protocol with large challenge space yields an EUF-CMA signature in the Random Oracle Model (via the **Forking Lemma**).

</div>

## Worked Examples and Computation

<div class="textbook-example" markdown="1">

**Example 1.** With $p=23, q=11, g=2, x=6$ ($y=18$), $k=3$ ($r=8$), and $e=4$: $s = (3 + 24) \bmod 11 = 5$, and $2^5 \equiv 9 \equiv 8 \cdot 18^4 \pmod{23}$.

</div>

## Applications

Fiat–Shamir powers Schnorr signatures (Ed25519, Bitcoin Taproot) and transforms interactive Zero-Knowledge Proofs into NIZKs, zk-SNARKs, and zk-STARKs.

## Exercises and Extensions

### Tier 1: Computational

Verify $(r, s) = (8, 5)$ for $p=23, q=11, g=2, y=18, e=4$.

<details markdown="1">
<summary>Answer</summary>

$2^5 \bmod 23 = 9$ and $8 \cdot 18^4 \bmod 23 = 8 \cdot 4 = 32 \equiv 9 \pmod{23}$.

</details>

### Tier 2: Conceptual

Why can't an attacker use the HVZK simulator ($s, e$ first, then $r = g^s y^{-e}$) to forge a Fiat–Shamir signature on $m$?

<details markdown="1">
<summary>Answer</summary>

In Fiat–Shamir, $e = H(r \parallel y \parallel m)$ depends on $r$; guessing $r$ that hashes to the pre-chosen $e$ succeeds with negligible probability $1/q$.

</details>

### Tier 3: Analytical & Proofs

Prove Special Soundness for Schnorr's protocol.

<details markdown="1">
<summary>Answer</summary>

Dividing $g^{s_1} \equiv r y^{e_1}$ by $g^{s_2} \equiv r y^{e_2}$ gives $g^{s_1 - s_2} \equiv y^{e_1 - e_2}$, and raising to $(e_1 - e_2)^{-1} \bmod q$ recovers $y = g^{(s_1 - s_2)(e_1 - e_2)^{-1}}$.

</details>

### Tier 4: Comparative & Critical Thinking

Why must $y$ be included inside $H(r \parallel y \parallel m)$?

<details markdown="1">
<summary>Answer</summary>

Omitting $y$ enables related-key and multi-user key-substitution attacks.

</details>

### Tier 5: Exploratory

Read about the Pointcheval–Stern Forking Lemma and how rewinding the random oracle extracts the discrete log.

**Additional Practice.** Run Tab 1 of Lesson 8's interactive lab and `test_schnorr()` in `labs/chapter12/test_lab12.py`.

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- Schnorr's 3-move Sigma protocol satisfies Completeness, Special Soundness, and HVZK.
- Fiat–Shamir sets $e = H(r \parallel y \parallel m)$ to produce non-interactive EUF-CMA signatures.

</div>

## References

- C.-P. Schnorr, *Efficient Identification and Signatures for Smart Cards*, CRYPTO 1989.
- A. Fiat, A. Shamir, *How to Prove Yourself*, CRYPTO 1986.
