---
layout: post
title: "RSA Signatures: PKCS#1 v1.5 and RSA-PSS"
chapter: '10'
order: 7
lang: en
categories:
- chapter10
excerpt: "Hash-and-Sign RSA signatures, deterministic RSASSA-PKCS1-v1_5 and its ASN.1 parsing pitfalls, and randomized RSASSA-PSS with tight EUF-CMA security."
---

<div class="textbook-objectives" markdown="1">

**Learning Objectives.** After this lesson, you will be able to:

- explain why textbook RSA signatures ($\sigma = m^d \bmod n$) allow existential forgery and how **Full-Domain Hash (FDH)** fixes it;
- distinguish **RSASSA-PKCS1-v1_5** from **RSASSA-PSS**;
- explain why **RSA-PSS** achieves a tight **EUF-CMA** security reduction and is mandatory in TLS 1.3.

</div>

## Opening Problem

Textbook RSA signatures ($\sigma = m^d \bmod n$) allow instant existential forgery: pick any $\sigma$ and set $m = \sigma^e \bmod n$. Even with hashing, weak verification of PKCS#1 v1.5 padding led to Bleichenbacher's $e=3$ signature forgery (2006).

**Question:** What padding structure makes RSA signatures tightly **EUF-CMA** secure?

## Intuition and Exploration

1. **Full-Domain Hash (FDH):** Signing $y = H_{\mathrm{FDH}}(m)$ prevents choosing $\sigma$ first because inverting $H_{\mathrm{FDH}}$ is infeasible.
2. **PKCS#1 v1.5:** Deterministic `0x00 || 0x01 || FF..FF || 0x00 || DigestInfo`. Careless parsers that ignore trailing bytes when $e=3$ fall to cube-root forgeries.
3. **RSA-PSS (Bellare–Rogaway, 1996):** Introduces a random `salt` and `MGF1`, giving a tight EUF-CMA reduction to the RSA problem.

## Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">

**Definition 1 (RSASSA-PKCS1-v1_5 — RFC 8017).** Construct $EM = \texttt{0x00} \parallel \texttt{0x01} \parallel \texttt{0xFF}\dots\texttt{0xFF} \parallel \texttt{0x00} \parallel T$ and sign $\sigma = EM^d \bmod n$. Verification must reconstruct $EM$ and compare all $k$ bytes against $\sigma^e \bmod n$.

</div>

<div class="textbook-definition" markdown="1">

**Definition 2 (RSASSA-PSS — RFC 8017).** Sample random `salt`, compute $H = \mathsf{Hash}(\texttt{0x00}^8 \parallel \mathsf{Hash}(M) \parallel salt)$, mask $DB = \texttt{0x00}\dots\texttt{0x01} \parallel salt$ with $\mathsf{MGF1}(H, k - hLen - 1)$, form $EM = maskedDB \parallel H \parallel \texttt{0xBC}$, and sign $\sigma = EM^d \bmod n$.

</div>

<div class="textbook-theorem" markdown="1">

**Theorem 1 (Tight EUF-CMA Security — Bellare, Rogaway 1996; Coron 2002).** In the Random Oracle Model, RSA-PSS is tightly EUF-CMA secure under the RSA assumption.

</div>

## Worked Examples and Computation

<div class="textbook-example" markdown="1">

**Example 1.** For $n = 3233, e = 17$, choosing $\sigma = 5$ gives $m = 5^{17} \bmod 3233 = 3070$, producing a valid textbook signature $(3070, 5)$ without knowing $d = 2753$.

</div>

## Applications

TLS 1.3 mandates **RSA-PSS** for handshake signatures (`CertificateVerify`), while JWT supports both `RS256` (PKCS#1 v1.5) and `PS256` (RSA-PSS).

## Exercises and Extensions

### Tier 1: Computational

Construct an existential forgery $(m, \sigma)$ for textbook RSA on $(n, e) = (3233, 17)$ using $\sigma = 2$.

<details markdown="1">
<summary>Answer</summary>

$m = 2^{17} \bmod 3233 = 1752$, so $(1752, 2)$ verifies.

</details>

### Tier 2: Conceptual

Why should a PKCS#1 v1.5 verifier reconstruct the full expected $EM$ instead of parsing ASN.1 fields from left to right?

<details markdown="1">
<summary>Answer</summary>

Full-block comparison rejects trailing garbage bytes and wrong `0xFF` padding lengths used in Bleichenbacher's $e=3$ forgery.

</details>

### Tier 3: Analytical & Proofs

Given valid textbook signatures $\sigma_1 = m_1^d \bmod n$ and $\sigma_2 = m_2^d \bmod n$, show how to forge a signature on $m_1 m_2 \bmod n$.

<details markdown="1">
<summary>Answer</summary>

Set $\sigma_3 = \sigma_1 \sigma_2 \bmod n$; then $\sigma_3^e \equiv \sigma_1^e \sigma_2^e \equiv m_1 m_2 \pmod n$.

</details>

### Tier 4: Comparative & Critical Thinking

Compare signing the same JWT twice under `RS256` versus `PS256`. What is the security benefit of `PS256`'s randomness?

<details markdown="1">
<summary>Answer</summary>

`RS256` is deterministic (identical signatures), while `PS256` uses a fresh random `salt`, enabling a tight ROM security reduction without $q_S$ degradation.

</details>

### Tier 5: Exploratory

Examine what happens in RFC 8017 if RSA-PSS is configured with `sLen = 0`.

**Additional Practice.** Sign and verify a message in Python using both PKCS#1 v1.5 and PSS modes in `cryptography`.

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- Textbook RSA signatures are existentially and multiplicatively forgeable.
- PKCS#1 v1.5 requires strict full-block $EM$ comparison to prevent $e=3$ parsing forgeries.
- RSA-PSS adds random salt and `MGF1` for tight EUF-CMA security and is required by TLS 1.3.

</div>

## References

- M. Bellare, P. Rogaway, *The Exact Security of Digital Signatures*, EUROCRYPT 1996.
- RFC 8017 & RFC 8446 (TLS 1.3).
