---
layout: post
title: "Pohlig–Hellman and Small-Subgroup Attacks"
chapter: '09'
order: 6
lang: en
categories:
- chapter09
excerpt: "Pohlig–Hellman (1978) decomposing DLP over smooth group orders n = ∏ q_i^{e_i} via CRT, and small-subgroup attacks leaking static Diffie–Hellman secrets."
---

<div class="textbook-objectives" markdown="1">

**Learning Objectives.** After this lesson, you will be able to:

- describe the **Pohlig–Hellman** algorithm solving DLP in $O\big(\sum e_i (\log n + \sqrt{q_i})\big)$ when group order $n$ is smooth;
- extract $x \bmod q_i^{e_i}$ digit-by-digit and recombine via the **Chinese Remainder Theorem (CRT)**;
- explain **Small-Subgroup Attacks** against static Diffie–Hellman when subgroup membership is not validated.

</div>

## Opening Problem

Suppose an engineer picks a huge 2048-bit prime $p$, overlooking that $p - 1 = 2^5 \cdot 3^4 \cdot 5^2 \cdots$ factors completely into small primes (a smooth number)! Even though $p$ is gigantic, the group order splits into tiny pieces!

**Question:** How does **Pohlig–Hellman** exploit the factorization of group order $n = \prod q_i^{e_i}$ to shatter DLP, and how do active attackers exploit small subgroups to steal static Diffie–Hellman keys?

## Intuition and Exploration

If $n = \prod q_i^{e_i}$, we only need to find $x \bmod q_i^{e_i}$ for each prime power and recombine via **CRT (Lesson 08.04)**!
To find $x \bmod q_i$: raise both sides of $h = g^x$ to the power $n / q_i$:
$$h^{n/q_i} = (g^{n/q_i})^x!$$
The base $g_i = g^{n/q_i}$ has order **$q_i$** (tiny!). Running BSGS on order $q_i$ takes just $O(\sqrt{q_i})$ steps to reveal $x \bmod q_i$, and extracting base-$q_i$ digits recovers $x \bmod q_i^{e_i}$!

## Formal Definitions and Main Results

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Pohlig–Hellman 1978).** If $n = \operatorname{ord}(g)$ has prime factorization $n = \prod_{i=1}^r q_i^{e_i}$, then DLP $g^x = h$ can be solved in time
$$O\!\left(\sum_{i=1}^r e_i \big(\log n + \sqrt{q_i}\big)\right).$$
Thus DLP hardness depends only on the **largest prime factor** $q_{\max}$ of $n$, not on $\lvert n \rvert$!
</div>

<div class="textbook-statement" markdown="1">
**Small-Subgroup Attack (Lim–Lee 1997).** In static Diffie–Hellman ($A = g^a \bmod p$), if a server fails to verify $B^q \stackrel{?}{\equiv} 1 \pmod p$, an attacker sends $B$ from a small subgroup of order $r \mid (p-1)$. Whenever the server leaks a MAC or oracle response depending on $B^a \bmod p$, the attacker brute-forces $r$ candidates to learn $a \bmod r$, then recovers $a$ completely via CRT!
</div>

## Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (Solving DLP for $p = 2593$ where $p - 1 = 2^5 \cdot 3^4$).**
In `labs/chapter09/lab09_dlp_attacks.py`, take $p = 2593, g = 7$ ($p - 1 = 2592 = 32 \times 81$) and $h = 7^{1987} \bmod 2593$:
- Branch $q = 2, e = 5$: extracts bits $d_0 \dots d_4$ (using order-2 BSGS!) to get $x \equiv 1987 \equiv \mathbf{3} \pmod{32}$.
- Branch $q = 3, e = 4$: extracts base-3 digits (using order-3 BSGS!) to get $x \equiv 1987 \equiv \mathbf{43} \pmod{81}$.
- CRT on $x \equiv 3 \pmod{32}$ and $x \equiv 43 \pmod{81}$ immediately yields $x = \mathbf{1987}$ in a few dozen operations!
</div>

## Applications

- **Prime-Order Subgroups $q$ (DSA, Schnorr, ECDHE):** Always pick a large prime $q$ ($q \ge 2^{256}$) and validate received public shares ($1 < B < p-1$ and $B^q \equiv 1 \pmod p$).
- **X25519 (Curve25519) & Cofactor $8$:** Curve25519 has group order $8 \cdot q$ (cofactor $h = 8$). Rather than expensive subgroup checks, X25519 clears the lowest 3 bits of the secret key (*clamping*: `k &= ~7`) so $8 \mid k$, annihilating any order-$2, 4, 8$ components automatically!

## Exercises and Extensions

### Tier 1: Computational

**Exercise 1.** Given $p = 29$ ($p - 1 = 28 = 4 \times 7$), $g = 2$ (order $28$), and $h = 2^x \equiv 18 \pmod{29}$, use Pohlig–Hellman to find $x \bmod 4$ and $x \bmod 7$, then combine via CRT.

<details markdown="1">
<summary>Solution</summary>

- Modulo $4$: $g_1 = 2^7 \equiv 12 \pmod{29}$ (order 4) and $h_1 = 18^7 \equiv 17 \pmod{29}$. Checking $12^0=1, 12^1=12, 12^2=28, 12^3=17 \implies x \equiv 3 \pmod 4$.
- Modulo $7$: $g_2 = 2^4 = 16 \pmod{29}$ (order 7) and $h_2 = 18^4 \equiv 25 \pmod{29}$. Checking $16^1=16, 16^2=24, 16^3=7, 16^4=25 \implies x \equiv 4 \pmod 7$.
- CRT: $x \equiv 3 \pmod 4$ and $x \equiv 4 \pmod 7 \implies x = \mathbf{11}$ ($2^{11} = 2048 \equiv 18 \pmod{29}$).

</details>

### Tier 2: Conceptual

**Exercise 2.** Why is Pohlig–Hellman completely ineffective against a **Safe Prime ($p = 2q + 1$)** with large prime $q$?

<details markdown="1">
<summary>Solution</summary>

Because $p - 1 = 2q$ has only one tiny prime factor ($2$) and one giant prime factor ($q$)! Pohlig–Hellman reveals only 1 bit ($x \bmod 2$), leaving $x \bmod q$ requiring $\Omega(\sqrt{q})$ work!

</details>

### Tier 3: Analytical & Proofs

**Exercise 3.** Prove that at step $k$ of Pohlig–Hellman for prime power $q^e$, if $x_k = \sum_{j=0}^{k-1} d_j q^j$ is already known, then $(h \cdot g^{-x_k})^{n / q^{k+1}} = (g^{n/q})^{d_k}$.

<details markdown="1">
<summary>Solution</summary>

Write $x = x_k + d_k q^k + q^{k+1} y$. Then $h \cdot g^{-x_k} = g^{d_k q^k + q^{k+1} y}$. Raising to $n / q^{k+1}$ gives:
$$(h \cdot g^{-x_k})^{n/q^{k+1}} = g^{d_k \frac{n}{q} + n y} = (g^{n/q})^{d_k} \cdot (g^n)^y = (g^{n/q})^{d_k}$$
since $g^n = 1$!

</details>

### Tier 4: Comparative & Critical Thinking

**Exercise 4.** Compare two defenses against small-subgroup attacks: (a) **explicitly checking** $B^q \equiv 1 \pmod p$ on every received share, and (b) X25519's **clamping** (clearing 3 low secret bits). When is clamping enough, and when is explicit validation mandatory?

<details markdown="1">
<summary>Solution</summary>

Clamping only neutralizes tiny cofactors (like $h = 8$ on Curve25519) without needing an expensive $B^q$ check. In $(\mathbb{Z}/p\mathbb{Z})^\times$ where $p - 1 = 2 q r$ may have many medium prime factors in $r$, clamping is insufficient and **explicit validation** $B^q \equiv 1 \pmod p$ (or a safe prime $p = 2q + 1$) is mandatory.

</details>

### Tier 5: Exploratory

**Exercise 5.** Look up **Invalid Curve Attacks** in Bluetooth Low Energy / TLS (the elliptic-curve analogue of small-subgroup attacks when implementations skip checking that a received point actually lies on the curve).

**Additional Practice.**

**Exercise 6.** Run `test_pohlig_hellman()` in `labs/chapter09/test_lab09.py` to verify that `pohlig_hellman_prime_powers` recovers `secret = 1987` modulo $p = 2593$.

<details markdown="1">
<summary>Solution</summary>

`pohlig_hellman_prime_powers(g, h, 2593, [(2, 5), (3, 4)])` returns `1987`.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- **Pohlig–Hellman** solves DLP per prime power $q_i^{e_i}$ of the group order $n$ and recombines via CRT: hardness is governed by $q_{\max}$, not $n$.
- To defeat Pohlig–Hellman and small-subgroup attacks, use large prime-order subgroups (or safe primes) and validate received shares.

</div>

## References

- S. Pohlig, M. Hellman. "An Improved Algorithm for Computing Logarithms over GF(p) and Its Cryptographic Significance", *IEEE Trans. Info. Theory*, 1978.
- C. H. Lim, P. J. Lee. "A Key Recovery Attack on Discrete Log-based Schemes Using a Prime Order Subgroup", *CRYPTO 1997*.
