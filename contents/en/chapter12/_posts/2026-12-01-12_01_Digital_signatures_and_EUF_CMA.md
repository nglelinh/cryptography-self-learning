---
layout: post
title: "Digital Signatures, EUF-CMA Security, and Hash-and-Sign"
chapter: '12'
order: 1
lang: en
categories:
- chapter12
excerpt: "Formal definition of digital signatures (KeyGen, Sign, Verify), EUF-CMA and SUF-CMA security games, and the Hash-and-Sign paradigm."
---

<div class="textbook-objectives" markdown="1">

**Learning Objectives.** After this lesson, you will be able to:

- define a digital signature scheme $(\mathsf{KeyGen}, \mathsf{Sign}, \mathsf{Verify})$;
- state the **EUF-CMA** and **SUF-CMA** security games;
- prove why **Hash-and-Sign** requires a collision-resistant hash function and contrast signatures with MACs.

</div>

## Opening Problem

Symmetric MACs require sharing secret key $K$—making public software verification and non-repudiation impossible. Digital signatures split signing ($sk$) from public verification ($pk$).

**Question:** What security definition guarantees no adversary can forge a signature even after querying a signing oracle on arbitrary messages?

## Intuition and Exploration

In the **EUF-CMA** game, the adversary sees $pk$, queries $\mathsf{Sign}(sk, m_i)$ adaptively, and wins if it outputs any valid $(m^*, \sigma^*)$ with $m^* \notin \{m_1, \dots, m_q\}$. Under **Hash-and-Sign**, signing $H(m)$ extends fixed-length signatures to $\{0,1\}^*$ provided $H$ is collision-resistant.

## Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">

**Definition 1 (Digital Signature Scheme).** Tuple $(\mathsf{KeyGen}, \mathsf{Sign}, \mathsf{Verify})$ where $\mathsf{Verify}(pk, m, \mathsf{Sign}(sk, m)) = \texttt{True}$ with probability $1$.

</div>

<div class="textbook-definition" markdown="1">

**Definition 2 (EUF-CMA & SUF-CMA).** Adversary $\mathcal{A}$ queries $\mathcal{O}_{\mathsf{Sign}}$ on $Q = \{m_1, \dots, m_q\}$ and outputs $(m^*, \sigma^*)$ with $\mathsf{Verify}(pk, m^*, \sigma^*) = \texttt{True}$.
- **EUF-CMA:** $m^* \notin Q$.
- **SUF-CMA:** $(m^*, \sigma^*) \notin \{(m_i, \sigma_i)\}$.

</div>

<div class="textbook-theorem" markdown="1">

**Theorem 1 (Hash-and-Sign).** If $\Pi$ is EUF-CMA on $\{0,1\}^\ell$ and $H$ is collision-resistant, then $\mathsf{Sign}_H(sk, m) = \mathsf{Sign}(sk, H(m))$ is EUF-CMA on $\{0,1\}^*$.

</div>

## Worked Examples and Computation

<div class="textbook-example" markdown="1">

**Example 1 (2008 Rogue CA via MD5 Collision).** Sotirov et al. constructed a chosen-prefix MD5 collision between a benign domain certificate and a rogue Intermediate CA certificate; signing the benign one yielded a valid CA signature for the rogue one.

</div>

## Applications

Modern schemes target **SUF-CMA** (e.g., Ed25519, Low-$S$ ECDSA, RSA-PSS) to prevent transaction-ID malleability in blockchains and protocols.

## Exercises and Extensions

### Tier 1: Computational

If $(r, s)$ and $(r, -s \bmod n)$ both verify for $m$, can the scheme be EUF-CMA? Can it be SUF-CMA?

<details markdown="1">
<summary>Answer</summary>

It can still be EUF-CMA (no *new* message is forged), but it fails SUF-CMA because $(m_i, (r, -s \bmod n))$ is a fresh valid signature on an already-signed $m_i$.

</details>

### Tier 2: Conceptual

Compare Digital Signatures and MACs on key sharing, public verifiability, and non-repudiation.

<details markdown="1">
<summary>Answer</summary>

MACs require a shared secret key and lack public verifiability and non-repudiation; signatures use a public key $pk$ so anyone can verify and only $sk$ can sign.

</details>

### Tier 3: Analytical & Proofs

Prove Theorem 1: reduce an EUF-CMA forgery against $\Pi_H$ to either a collision in $H$ or an EUF-CMA forgery against $\Pi$.

<details markdown="1">
<summary>Answer</summary>

If $H(m^*) = H(m_i)$ for some $m_i \in Q$, then $(m^*, m_i)$ is a collision in $H$. Otherwise $(H(m^*), \sigma^*)$ is an EUF-CMA forgery for $\Pi$.

</details>

### Tier 4: Comparative & Critical Thinking

Why do modern protocols add domain-separation prefixes instead of signing raw hashes?

<details markdown="1">
<summary>Answer</summary>

Domain separation prevents cross-protocol attacks where a signature produced in one context is replayed in another.

</details>

### Tier 5: Exploratory

Read about the 2008 MD5 Rogue CA attack and which X.509 fields had to be predicted in advance.

**Additional Practice.** Review collision resistance in Chapter 07 alongside Theorem 1 above.

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- Digital signatures separate private signing ($sk$) from public verification ($pk$).
- EUF-CMA forbids forging on new messages; SUF-CMA forbids altering existing signatures too.
- Hash-and-Sign preserves EUF-CMA when $H$ is collision-resistant.

</div>

## References

- S. Goldwasser, S. Micali, R. Rivest, *A Digital Signature Scheme Secure Against Adaptive Chosen-Message Attacks*, 1988.
- A. Sotirov et al., *MD5 Considered Harmful Today*, 2008.
