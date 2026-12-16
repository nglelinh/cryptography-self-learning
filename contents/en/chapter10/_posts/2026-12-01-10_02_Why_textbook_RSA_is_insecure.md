---
layout: post
title: "Why Textbook RSA is Insecure"
chapter: '10'
order: 2
lang: en
categories:
- chapter10
excerpt: "Fatal flaws of unpadded textbook RSA: determinism, multiplicative malleability, small messages, and meet-in-the-middle attacks."
---

<div class="textbook-objectives" markdown="1">

**Learning Objectives.** After this lesson, you will be able to:

- explain why **textbook RSA** ($c = m^e \bmod n$) fails **IND-CPA** and **IND-CCA** security;
- demonstrate and exploit **multiplicative malleability** of unpadded RSA;
- identify practical attacks including small-message root extraction ($m^e < n$), meet-in-the-middle factoring of $m$, and Jacobi symbol leakage.

</div>

## Opening Problem

Many newcomers write `c = pow(m, e, n)` and `m = pow(c, d, n)`, assuming a $2048$-bit modulus makes the ciphertext invulnerable. In reality, **textbook RSA** collapses even without factoring $n$: encrypting low-entropy plaintexts or leaving ciphertexts unpadded allows an eavesdropper or active attacker to test guesses or algebraically transform ciphertexts.

**Question:** Which algebraic properties of $c = m^e \bmod n$ leak information even while $d$ stays secret?

## Intuition and Exploration

Four structural weaknesses doom textbook RSA:

1. **Determinism:** Encrypting the same $m$ under $(n, e)$ always yields the same $c$, breaking **IND-CPA** immediately.
2. **Multiplicative Homomorphism:** $(m_1^e)(m_2^e) \equiv (m_1 m_2)^e \pmod n$ allows active malleability attacks.
3. **Small Plaintexts ($m^e < n$):** When $e = 3$ and $m < n^{1/3}$, no modular reduction happens, so $m = \sqrt[3]{c}$ over $\mathbb{Z}$.
4. **Partial Leakage:** Since $e$ is odd, $\left(\frac{c}{n}\right) = \left(\frac{m}{n}\right)$ leaks the Jacobi symbol of $m$.

## Formal Definitions and Main Results

<div class="textbook-statement" markdown="1">

**Property 1 (IND-CPA Failure).** Any deterministic public-key encryption scheme is insecure under IND-CPA: the adversary submits $m_0 \neq m_1$, receives $c^* = \mathsf{Enc}(pk, m_b)$, computes $\mathsf{Enc}(pk, m_0)$ itself, and checks equality.

</div>

<div class="textbook-statement" markdown="1">

**Property 2 (Multiplicative Malleability & CCA2 Break).** Given $c = m^e \bmod n$, choose $r \in (\mathbb{Z}/n\mathbb{Z})^\times$ and submit $c' = c \cdot r^e \bmod n \neq c$ to the decryption oracle. The oracle returns $m' = m \cdot r \bmod n$, yielding $m = m' \cdot r^{-1} \bmod n$.

</div>

<div class="textbook-theorem" markdown="1">

**Theorem 1 (Meet-in-the-Middle — Boneh, Joux, Nguyen).** If $m < 2^B$ factors as $m = m_1 \cdot m_2$ with $m_1, m_2 \le 2^{B/2}$, then

$$
c \cdot m_2^{-e} \equiv m_1^e \pmod n
$$

recovers $m$ in $O(2^{B/2})$ time and space via a hash table of $m_1^e \bmod n$.

</div>

## Worked Examples and Computation

<div class="textbook-example" markdown="1">

**Example 1 (Malleability Attack).** Using $n = 3233, e = 17, d = 2753$ and ciphertext $c_1 = 2790$ ($m_1 = 65$), Mallory picks $r = 2$, computes $2^{17} \bmod 3233 = 1752$, and queries $c' = (2790 \cdot 1752) \bmod 3233 = 3199$. The oracle returns $m' = 130$, and Mallory recovers $m_1 = 130 \cdot 2^{-1} \bmod 3233 = 65$.

</div>

<div class="textbook-example" markdown="1">

**Example 2 (Small Plaintext with $e = 3$).** With $n = 3233, e = 3, m = 10$, we get $c = 10^3 = 1000 < 3233$, so integer cube root $\sqrt[3]{1000} = 10$ immediately reveals $m$.

</div>

## Applications

These attacks explain why modern standards mandate **randomized padding** such as **RSA-OAEP** (RFC 8017) or replace direct RSA encryption with **RSA-KEM**, where $c = r^e \bmod n$ encapsulates a random $r$ and a key derivation function produces a symmetric key $K = \mathsf{KDF}(r)$ for AEAD (AES-GCM / ChaCha20-Poly1305).

## Exercises and Extensions

### Tier 1: Computational

For $n = 3233, e = 17$ and $c = 2790$, compute a modified ciphertext $c'$ that decrypts to $3m \bmod n$.

<details markdown="1">
<summary>Answer</summary>

$3^{17} \bmod 3233 = 1211$, so $c' = (2790 \cdot 1211) \bmod 3233 = 205$.

</details>

### Tier 2: Conceptual

Why does textbook RSA completely fail if used to encrypt a binary vote $m \in \{0, 1\}$?

<details markdown="1">
<summary>Answer</summary>

Because $0^e \bmod n = 0$ and $1^e \bmod n = 1$ for every key $(n, e)$, revealing the vote directly.

</details>

### Tier 3: Analytical & Proofs

Prove that for odd $e$ and odd primes $p, q$ ($n = pq$), $\left(\frac{c}{n}\right) = \left(\frac{m}{n}\right)$ whenever $c \equiv m^e \pmod n$.

<details markdown="1">
<summary>Answer</summary>

By multiplicativity of the Jacobi symbol, $\left(\frac{m^e}{n}\right) = \left(\frac{m}{n}\right)^e = \left(\frac{m}{n}\right)$ since $\left(\frac{m}{n}\right) \in \{-1, 0, 1\}$ and $e$ is odd.

</details>

### Tier 4: Comparative & Critical Thinking

Would prepending a fixed constant header before $m$ fix textbook RSA? Why or why not?

<details markdown="1">
<summary>Answer</summary>

No: encryption remains deterministic (failing IND-CPA) and deterministic/weak padding remains vulnerable to oracle and Coppersmith attacks.

</details>

### Tier 5: Exploratory

Estimate the probability that a random $56$-bit key $m$ splits into $m = m_1 m_2$ with $m_1, m_2 \le 2^{30}$, and test it experimentally.

**Additional Practice.** Use Tab 1 of the interactive lab in Lesson 8 to verify multiplicative malleability on custom $(m_1, m_2)$ pairs.

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- Textbook RSA is deterministic and therefore cannot achieve IND-CPA security.
- Multiplicative malleability $(m_1 m_2)^e \equiv m_1^e m_2^e \pmod n$ breaks IND-CCA2.
- Small messages ($m^e < n$), meet-in-the-middle attacks, and Jacobi leakage require randomized padding (OAEP) or RSA-KEM.

</div>

## References

- D. Boneh, A. Joux, P. Q. Nguyen, *Why Textbook ElGamal and RSA Encryption Are Insecure*, ASIACRYPT 2000.
- J. Katz, Y. Lindell, *Introduction to Modern Cryptography*, Chapter 12.
