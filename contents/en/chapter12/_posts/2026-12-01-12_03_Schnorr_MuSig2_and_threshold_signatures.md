---
layout: post
title: "Schnorr Signatures, MuSig2, and Threshold Signatures"
chapter: '12'
order: 3
lang: en
categories:
- chapter12
excerpt: "Randomized batch verification for Schnorr signatures, 2-round MuSig2 multi-signatures defeating Wagner's attack, and FROST (t, n) threshold signatures."
---

<div class="textbook-objectives" markdown="1">

**Learning Objectives.** After this lesson, you will be able to:

- explain **randomized batch verification** for Schnorr signatures;
- trace **MuSig2** key aggregation and two-nonce mixing against rogue-key and Wagner attacks;
- distinguish $n$-of-$n$ **MuSig2** from $t$-of-$n$ **FROST** threshold signatures.

</div>

## Opening Problem

Sending three separate ECDSA signatures for a 3-of-3 multisig wastes space and leaks signer count. Schnorr's linear response $s = k + ex$ allows aggregating many signers into **one indistinguishable $64$-byte signature**.

**Question:** How does MuSig2 safely aggregate signatures in two rounds without falling to rogue-key or Wagner's attack?

## Intuition and Exploration

1. **Batch Verification:** Sample random $a_i \xleftarrow{\$} [1, 2^{128}]$ and check $g^{\sum a_i s_i} \stackrel{?}{=} \prod r_i^{a_i} y_i^{a_i e_i}$ via multi-exponentiation.
2. **MuSig2:** Weights public keys by $\ell_i = H_{\text{agg}}(L, Y_i)$ to defeat rogue keys, and commits to *two* nonces $(R_{i,1}, R_{i,2})$ mixed by $b = H_{\text{non}}(R_1, R_2, Y_{\text{agg}}, m)$ to defeat Drijvers–Wagner parallel attacks.

## Formal Definitions and Main Results

<div class="textbook-statement" markdown="1">

**MuSig2 (2 Rounds):**
- Aggregate key: $Y_{\text{agg}} = \sum [\ell_i] Y_i$.
- Round 1 (precomputable): each signer sends $(R_{i,1}, R_{i,2}) = ([k_{i,1}]G, [k_{i,2}]G)$.
- Round 2: $b = H_{\text{non}}(R_1, R_2, Y_{\text{agg}}, m)$, $R = R_1 + [b]R_2$, $e = H_{\text{sig}}(R, Y_{\text{agg}}, m)$, and $s_i = k_{i,1} + b k_{i,2} + e \ell_i x_i \bmod q$. Output $(R, \sum s_i \bmod q)$.

</div>

## Worked Examples and Computation

<div class="textbook-example" markdown="1">

**Example 1.** Summing $s = s_1 + s_2$ gives $[s]G = R_1 + [b]R_2 + [e]Y_{\text{agg}} = R + [e]Y_{\text{agg}}$—a single standard Schnorr signature under $Y_{\text{agg}}$.

</div>

## Applications

Bitcoin Taproot (BIP-340 / BIP-327 MuSig2) and institutional MPC custody (**FROST**, RFC 9591) use Schnorr aggregation for compact, private multi-party signing.

## Exercises and Extensions

### Tier 1: Computational

Why would setting $a_1 = a_2 = 1$ break Schnorr batch verification?

<details markdown="1">
<summary>Answer</summary>

Opposing errors $+1$ and $-1$ in $s_1$ and $s_2$ would cancel in $s_1 + s_2$, letting two invalid signatures pass.

</details>

### Tier 2: Conceptual

Why can Round 1 of MuSig2 be precomputed before message $m$ is known?

<details markdown="1">
<summary>Answer</summary>

$(R_{i,1}, R_{i,2})$ depend only on fresh random nonces $k_{i,1}, k_{i,2}$ and not on $m$.

</details>

### Tier 3: Analytical & Proofs

How does mixing two nonces $R = R_1 + [b]R_2$ via $b = H_{\text{non}}(R_1, R_2, Y_{\text{agg}}, m)$ block Wagner's parallel attack?

<details markdown="1">
<summary>Answer</summary>

The adversary cannot predict $b$ until all commitments $(R_1, R_2)$ are fixed, preventing linear combination tuning across parallel sessions.

</details>

### Tier 4: Comparative & Critical Thinking

When should a system choose MuSig2 vs. FROST?

<details markdown="1">
<summary>Answer</summary>

Use MuSig2 for $n$-of-$n$ policies (no DKG needed); use FROST for $t$-of-$n$ fault-tolerant threshold custody.

</details>

### Tier 5: Exploratory

Read RFC 9591 to see how FROST incorporates Shamir Lagrange coefficients $\lambda_i$ into Round 2.

**Additional Practice.** Test `schnorr_batch_verify` in `labs/chapter12/lab12_schnorr.py`.

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- Randomized batch verification accelerates Schnorr verification $2$–$4\times$.
- MuSig2 produces a single $64$-byte $n$-of-$n$ signature in 2 rounds; FROST generalizes to $t$-of-$n$ threshold signing.

</div>

## References

- J. Nick, T. Ruffing, Y. Seurin, *MuSig2*, CRYPTO 2021 (BIP-327).
- C. Komlo, I. Goldberg, *FROST*, SAC 2020 (RFC 9591).
