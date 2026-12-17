---
layout: post
title: "Partially Homomorphic Encryption: Paillier and Applications"
chapter: '14'
order: 6
lang: en
categories:
- chapter14
excerpt: "The Paillier public-key cryptosystem over Z/n²Z enabling additive homomorphism and scalar multiplication without decryption."
---

<div class="textbook-objectives" markdown="1">

**Learning Objectives.** After this lesson, you will be able to:

- execute **Paillier** key generation, encryption, and decryption over $\mathbb{Z}_{n^2}^*$;
- prove **additive homomorphism** and **plaintext scalar multiplication**;
- apply Paillier to **e-voting** and privacy-preserving aggregation.

</div>

## Opening Problem

In electronic voting, a tallying server must sum encrypted ballots $m_1 + \dots + m_k$ without ever reading individual votes. Textbook RSA only multiplies plaintexts and lacks IND-CPA security. **Paillier (1999)** provides IND-CPA security together with exact additive homomorphism.

## Intuition and Discovery

Working modulo $n^2$ with $g = n + 1$, the binomial expansion gives:

$$(1 + n)^m \equiv 1 + mn \pmod{n^2}.$$

Exponentiation turns into linear addition in the $n$-digit, while the factor $r^n \bmod n^2$ randomizes every ciphertext.

## Definitions and Main Results

Given distinct odd primes $p, q$, let $n = pq$, $\lambda = \mathrm{lcm}(p-1, q-1)$, $g = n + 1$, $L(u) = (u - 1)/n$, and $\mu = L(g^\lambda \bmod n^2)^{-1} \bmod n$:

- **Encrypt:** $c = g^m r^n \bmod n^2$ for random $r \in \mathbb{Z}_n^*$.
- **Decrypt:** $m = L(c^\lambda \bmod n^2)\cdot \mu \bmod n$.
- **Homomorphisms:** $c_1 c_2 \bmod n^2 = \mathrm{Enc}(m_1 + m_2 \bmod n)$ and $c_1^k \bmod n^2 = \mathrm{Enc}(k m_1 \bmod n)$.

## Worked Example

For $p = 61, q = 53$ ($n = 3233, g = 3234, \lambda = 780$), encrypting $m_1 = 123$ ($r_1 = 17$) and $m_2 = 456$ ($r_2 = 29$) gives $\mathrm{Dec}(c_1 c_2 \bmod n^2) = 579$ and $\mathrm{Dec}(c_1^7 \bmod n^2) = 861$.

## Applications

Paillier underpins homomorphic e-voting, secure federated-learning aggregation, and 2PC/MPC ECDSA wallets (e.g., Lindell17).

## Exercises and Extensions

### Tier 1: Computational

Prove $(n + 1)^m \equiv 1 + mn \pmod{n^2}$ via the binomial theorem for all $m \ge 0$.

<details markdown="1">
<summary>Hint / Solution</summary>
Every term with exponent $k \ge 2$ is divisible by $n^2$ and vanishes modulo $n^2$.
</details>

### Tier 2: Proof / Application

Show why $c_1 \cdot c_2^{-1} \bmod n^2$ encrypts $m_1 - m_2 \bmod n$.

<details markdown="1">
<summary>Hint / Solution</summary>
$c_2^{-1} \equiv g^{-m_2} (r_2^{-1})^n \pmod{n^2}$, so multiplying yields $g^{m_1-m_2}(r_1 r_2^{-1})^n \bmod n^2$.
</details>

### Tier 3: Analysis

Which IND-CPA scheme is **multiplicatively** homomorphic instead of additively homomorphic?

<details markdown="1">
<summary>Hint / Solution</summary>
Standard **ElGamal** multiplies plaintexts component-wise.
</details>

### Tier 4: Practice / Coding

Verify addition and scalar multiplication using `labs/chapter14/lab14_paillier_ot.py` and `test_lab14.py`.

<details markdown="1">
<summary>Hint / Solution</summary>
All Paillier unit tests pass in `test_paillier_homomorphism`.
</details>

### Tier 5: Exploratory

Compare the **Decisional Composite Residuosity (DCR)** assumption with RSA and integer factoring.

**Additional Practice.**

1. Why should a server re-randomize a homomorphic result by multiplying by $r'^n \bmod n^2$?
2. Why does a $2048$-bit Paillier modulus produce $4096$-bit ciphertexts?

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- Paillier encrypts $m \in \mathbb{Z}_n$ as $c = g^m r^n \bmod n^2$ under the DCR assumption.
- It supports **additive homomorphism** ($c_1 c_2 \mapsto m_1 + m_2$) and **scalar multiplication** ($c^k \mapsto km$).
- It cannot multiply two ciphertexts — motivating FHE.

</div>

## References

- Paillier, P. (1999). *Public-Key Cryptosystems Based on Composite Degree Residuosity Classes*. EUROCRYPT.
