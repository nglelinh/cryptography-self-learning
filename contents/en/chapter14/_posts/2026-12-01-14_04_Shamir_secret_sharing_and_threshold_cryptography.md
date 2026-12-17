---
layout: post
title: "Shamir Secret Sharing and Threshold Cryptography"
chapter: '14'
order: 4
lang: en
categories:
- chapter14
excerpt: "Shamir's (t, n) threshold scheme via polynomial interpolation over GF(p), information-theoretic secrecy, and threshold cryptography."
---

<div class="textbook-objectives" markdown="1">

**Learning Objectives.** After this lesson, you will be able to:

- construct **Shamir's $(t, n)$ threshold secret sharing** over $\mathbb{F}_p$;
- recover the secret from any $t$ shares using **Lagrange interpolation** at $x = 0$;
- prove **perfect secrecy** against any coalition holding at most $t - 1$ shares.

</div>

## Opening Problem

Storing a root private key on one server creates a single point of failure; copying it to five servers multiplies theft risk by five. How can we split a secret into $n = 5$ shares so **any $t = 3$ reconstruct it**, while $2$ shares reveal nothing at all?

## Intuition and Discovery

Two points fix a line; three points fix a parabola. Given only two points on a parabola, infinitely many parabolas fit them, hitting the $y$-axis $x = 0$ at every possible value. Working over a finite field $\mathbb{F}_p$ makes this intuition exact and information-theoretically secure.

## Definitions and Main Results

For a prime $p > n$ and secret $s \in \mathbb{F}_p$:

- **Share:** sample random $a_1, \dots, a_{t-1} \xleftarrow{\$} \mathbb{F}_p$ and define $f(x) = s + \sum_{k=1}^{t-1} a_k x^k \pmod p$. Distribute $(i, f(i))$ for $i = 1, \dots, n$.
- **Reconstruct:** given any $t$ distinct shares $\{(x_i, y_i)\}_{i \in S}$:

$$s = f(0) = \sum_{i \in S} y_i L_i(0) \pmod p, \qquad L_i(0) = \prod_{j \in S, j \ne i} \frac{-x_j}{x_i - x_j} \pmod p.$$

**Perfect secrecy:** for any $t - 1$ shares and any candidate $s' \in \mathbb{F}_p$, there is a unique degree-$(t-1)$ polynomial passing through $(0, s')$ and those $t - 1$ points, so every $s'$ remains equally likely.

## Worked Example

Over $\mathbb{F}_{97}$ with $(t=3, n=5)$, secret $s = 42$, and $f(x) = 42 + 19x + 73x^2 \pmod{97}$, the shares are $(1, 37), (2, 82), (3, 79), (4, 28), (5, 27)$. Combining shares $1, 3, 4$:

- $L_1(0) = 2$, $L_3(0) = -2 \equiv 95$, $L_4(0) = 1$.
- $s = (37 \cdot 2 + 79 \cdot 95 + 28 \cdot 1) \bmod 97 = 7607 \bmod 97 = 42$.

## Applications

Shamir secret sharing underpins key backups (SLIP-39) and **threshold signature schemes (TSS)** such as FROST (Schnorr) and GG20 (ECDSA), where the private key is never reassembled on a single machine.

## Exercises and Extensions

### Tier 1: Computational

Over $\mathbb{F}_{97}$, recover $f(0)$ from shares $(1, 37), (2, 82), (5, 27)$.

<details markdown="1">
<summary>Hint / Solution</summary>
$L_1(0) \equiv 51$, $L_2(0) \equiv 63$, $L_5(0) \equiv 81 \pmod{97}$. Then $37\cdot 51 + 82\cdot 63 + 27\cdot 81 \equiv 42 \pmod{97}$.
</details>

### Tier 2: Proof / Application

Prove Shamir sharing is **additively homomorphic**: adding corresponding shares of $s$ and $t$ produces valid shares of $s + t$.

<details markdown="1">
<summary>Hint / Solution</summary>
$h(x) = f(x) + g(x)$ has degree $\le t - 1$, $h(0) = s + t$, and $h(i) = f(i) + g(i)$.
</details>

### Tier 3: Analysis

How does **Feldman's Verifiable Secret Sharing (VSS)** detect a cheating dealer or corrupted share?

<details markdown="1">
<summary>Hint / Solution</summary>
The dealer publishes $C_k = g^{a_k} \bmod p$; each party checks $g^{y_i} \stackrel{?}{=} \prod_{k=0}^{t-1} C_k^{i^k} \pmod p$.
</details>

### Tier 4: Practice / Coding

Test Tab 1 of `interactives/chapter14/advanced_crypto_lab.html` and `labs/chapter14/lab14_shamir_pedersen.py` with $3$ shares versus $2$ shares.

<details markdown="1">
<summary>Hint / Solution</summary>
Any $3$-subset recovers $42$; choosing only $2$ shares yields a different $y$-intercept.
</details>

### Tier 5: Exploratory

Explain **proactive secret sharing**: how adding shares of a random polynomial with $h(0) = 0$ refreshes shares without changing the secret.

**Additional Practice.**

1. Why must $p > n$ and $x_i \ne 0$ be distinct?
2. Contrast **multisig** with **threshold signatures** in signature size and privacy.

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- **Shamir $(t, n)$** encodes the secret as $f(0) = s$ of a random degree-$(t-1)$ polynomial over $\mathbb{F}_p$.
- Any $t$ shares recover $s$ via Lagrange interpolation; fewer than $t$ reveal zero information.
- Its linearity enables threshold signatures and secure MPC.

</div>

## References

- Shamir, A. (1979). *How to Share a Secret*. CACM, 22(11).
- Feldman, P. (1987). *Non-interactive Verifiable Secret Sharing*. FOCS.
