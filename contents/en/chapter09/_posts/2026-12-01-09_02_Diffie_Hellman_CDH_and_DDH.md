---
layout: post
title: "Diffie–Hellman Key Exchange and the CDH, DDH Assumptions"
chapter: '09'
order: 2
lang: en
categories:
- chapter09
excerpt: "The Diffie–Hellman (1976) key exchange protocol, the DDH ⇒ CDH ⇒ DLP assumption hierarchy, and why shared secrets g^{ab} must pass through HKDF."
---

<div class="textbook-objectives" markdown="1">

**Learning Objectives.** After this lesson, you will be able to:

- describe the **Diffie–Hellman (DH)** key exchange protocol and verify its correctness;
- state the **CDH (Computational Diffie–Hellman)** and **DDH (Decisional Diffie–Hellman)** assumptions and prove $\text{DDH hard} \implies \text{CDH hard} \implies \text{DLP hard}$;
- explain why real protocols pass $g^{ab}$ through **HKDF** rather than using raw $g^{ab}$ directly as an AES key.

</div>

## Opening Problem

Before 1976, using a symmetric cipher required Alice and Bob to meet in person or dispatch a trusted courier to share a secret key $K$ in advance. Could two strangers communicating solely over an eavesdropped internet link establish a **shared secret** that Eve cannot compute?

**Question:** What mathematical trick allows **Diffie–Hellman** to agree on a shared secret over a public channel, and what assumptions stronger than DLP does its security require?

## Intuition and Exploration

Think of one-way paint mixing (easy to mix, hard to unmix):
1. Alice and Bob publicly agree on a base color $g$ (in a group $G$ of order $q$).
2. Alice picks secret $a$ and sends $A = g^a$ publicly to Bob.
3. Bob picks secret $b$ and sends $B = g^b$ publicly to Alice.
4. Alice raises Bob's $B$ to her secret $a$: $B^a = (g^b)^a = g^{ab}$.
5. Bob raises Alice's $A$ to his secret $b$: $A^b = (g^a)^b = g^{ab}$.
Both arrive at the **exact same secret $K = g^{ab}$**, while eavesdropper Eve only observes $g, g^a, g^b$!

## Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">
**Definition 1 (CDH and DDH Assumptions).** Given $(G, q, g)$ and independent uniform $a, b, c \leftarrow \mathbb{Z}_q$:
1. **CDH (Computational Diffie–Hellman):** Given $(g, g^a, g^b)$, no PPT algorithm can compute $g^{ab}$ with non-negligible probability.
2. **DDH (Decisional Diffie–Hellman):** No PPT algorithm can distinguish $(g, g^a, g^b, g^{ab})$ from $(g, g^a, g^b, g^c)$ with non-negligible advantage:
$$\Big\lvert \Pr[\mathcal{A}(g, g^a, g^b, g^{ab}) = 1] - \Pr[\mathcal{A}(g, g^a, g^b, g^c) = 1] \Big\rvert \le \operatorname{negl}(\lambda).$$
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Assumption Hierarchy).** In any cyclic group:
$$\text{DDH hard} \implies \text{CDH hard} \implies \text{DLP hard}.$$
(The converses do not hold in general: in pairing-friendly groups, CDH remains hard while DDH is broken instantly!)
</div>

<div class="textbook-proof" markdown="1">
**Proof (Reductions).**
- A DLP solver recovers $a$ from $g^a$ and computes $(g^b)^a = g^{ab}$, breaking CDH. Hence $\text{CDH hard} \implies \text{DLP hard}$.
- A CDH solver computes $z = g^{ab}$ from $(g^a, g^b)$, letting a DDH distinguisher check whether the 4th element equals $z$. Hence $\text{DDH hard} \implies \text{CDH hard}$.
</div>

## Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (Diffie–Hellman & Breaking DDH in Full $(\mathbb{Z}/p\mathbb{Z})^\times$).**
In `labs/chapter09/lab09_dh_elgamal.py`, take safe prime $p = 2039 = 2 \times 1019 + 1$ with full-group generator $g = 2$ (order $2038$):
- Because $g = 2$ has even order, the parities of $a$ and $b$ leak via the Legendre symbol $\left(\frac{g^a}{p}\right) = (-1)^a$! Thus DDH is **broken** in full $(\mathbb{Z}/p\mathbb{Z})^\times$: whenever both $a, b$ are odd, $g^{ab}$ has Legendre symbol $-1$, whereas a random $g^c$ gives $+1$ half the time!
- **Fix:** Use $g = 2^2 = 4$ of prime order $q = 1019$ (or in production, a 256–2048-bit prime-order subgroup), where DDH is believed hard!
</div>

## Applications

- **Symmetric Key Extraction via HKDF:** $g^{ab}$ is uniform over a group $\langle g \rangle$, *not* over $\{0,1\}^{256}$. TLS 1.3 and Signal therefore feed $g^{ab}$ into **HKDF-Extract** (Lesson 07.05) to derive uniform AES-256 keys.
- **Pairing-Based Groups:** In BLS12-381, a bilinear map $e(g^a, g^b) = e(g, g)^{ab}$ lets anyone check $e(g^a, g^b) \stackrel{?}{=} e(g, g^c)$ to **break DDH in $O(1)$**, while enabling Identity-Based Encryption and short BLS signatures!

## Exercises and Extensions

### Tier 1: Computational

**Exercise 1.** Alice and Bob choose $p = 23$, $g = 5$. Alice picks $a = 6$ and Bob picks $b = 15$. Compute the public values $A, B$ and the shared secret $K$.

<details markdown="1">
<summary>Solution</summary>

$A = 5^6 \bmod 23 = 8$; $B = 5^{15} \bmod 23 = 19$. Shared key: $K = B^a = 19^6 \bmod 23 = \mathbf{2}$ (and $A^b = 8^{15} \bmod 23 = \mathbf{2}$).

</details>

### Tier 2: Conceptual

**Exercise 2.** Suppose an adversary holds a **CDH oracle** (computes $g^{ab}$ from $g^a, g^b$) without breaking DLP. If Alice reuses a static public key $A = g^a$ and Bob sends fresh $B_i = g^{b_i}$ per session, can the adversary decrypt every session?

<details markdown="1">
<summary>Solution</summary>

Yes! For each session $i$, the adversary simply queries the CDH oracle on $(A, B_i)$ to obtain the session key $K_i = g^{a b_i}$ without ever needing Alice's static secret $a$.

</details>

### Tier 3: Analytical & Proofs

**Exercise 3.** Prove that in $(\mathbb{Z}/p\mathbb{Z})^\times$ ($p > 2$ prime) with full generator $g$ of order $p - 1$, **DDH fails** by constructing a distinguisher between $(g, g^a, g^b, g^{ab})$ and $(g, g^a, g^b, g^c)$ with advantage $1/2$.

<details markdown="1">
<summary>Solution</summary>

Because $g$ has even order $p-1$, $\left(\frac{g^x}{p}\right) = (-1)^x$. Compute $s_a = \left(\frac{g^a}{p}\right)$, $s_b = \left(\frac{g^b}{p}\right)$, and $s_z = \left(\frac{z}{p}\right)$ via Euler's criterion. For a real DDH tuple $z = g^{ab}$, $s_z = -1 \iff s_a = s_b = -1$ ($100\%$ deterministic match!). For a random $z = g^c$, $s_z$ is $\pm 1$ with probability $1/2$ independently, giving distinguishing advantage $1 - 1/2 = 1/2$.

</details>

### Tier 4: Comparative & Critical Thinking

**Exercise 4.** What can go wrong if an implementation takes the raw low 128 bits of $g^{ab} \bmod p$ directly as an AES-128 key instead of hashing through `HKDF(g^{ab})`?

<details markdown="1">
<summary>Solution</summary>

$g^{ab} \bmod p$ is uniform over $\langle g \rangle \subset \mathbb{Z}_p^\times$, **not** over $\{0,1\}^{128}$ (bits can be biased or restricted depending on $p$ and subgroup structure). `HKDF` extracts uniform pseudorandom key material.

</details>

### Tier 5: Exploratory

**Exercise 5.** Look up **Joux's 1-Round Tripartite Diffie–Hellman (2000)** using a bilinear pairing $e(g^a, g^b)^c = e(g, g)^{abc}$ to establish a shared key among three parties in a single broadcast round.

**Additional Practice.**

**Exercise 6.** Run `test_dh_and_elgamal()` in `labs/chapter09/test_lab09.py` to verify that Alice and Bob derive the exact same shared secret modulo $p = 2000000011$.

<details markdown="1">
<summary>Solution</summary>

`dh_shared_secret(b_pk, a_sk, p) == dh_shared_secret(a_pk, b_sk, p)` holds identically.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- **Diffie–Hellman** establishes a shared secret $K = g^{ab}$ over a public channel with no prior shared key.
- Assumption hierarchy: $\text{DDH hard} \implies \text{CDH hard} \implies \text{DLP hard}$.
- Always run Diffie–Hellman in a prime-order-$q$ subgroup (avoiding Legendre leakage) and pass $g^{ab}$ through **HKDF**.

</div>

## References

- W. Diffie, M. Hellman. "New Directions in Cryptography", *IEEE Trans. Information Theory*, 1976.
- J. Katz, Y. Lindell. *Introduction to Modern Cryptography*, 3rd ed., CRC Press, 2020, Chapters 9–11.
