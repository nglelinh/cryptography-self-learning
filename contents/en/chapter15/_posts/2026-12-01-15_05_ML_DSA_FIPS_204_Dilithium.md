---
layout: post
title: "ML-DSA (FIPS 204 / Dilithium)"
chapter: '15'
order: 5
lang: en
categories:
- chapter15
excerpt: "The NIST FIPS 204 digital signature standard (ML-DSA) using Module-LWE/SIS and Fiat–Shamir with Aborts."
---

<div class="textbook-objectives" markdown="1">

**Learning Objectives.** After this lesson, you will be able to:

- explain **Fiat–Shamir with Aborts** (rejection sampling) in lattice signatures;
- distinguish the roles of **Module-LWE** and **Module-SIS** in **ML-DSA (FIPS 204)**;
- compare **ML-DSA-44, 65, and 87** sizes with ECDSA P-256.

</div>

## Opening Problem

In lattice Schnorr-style signatures, $\mathbf{z} = \mathbf{y} + c\mathbf{s}$ leaks the small secret $\mathbf{s}$ statistically unless we carefully shape the output distribution.

## Intuition and Discovery

**Fiat–Shamir with Aborts** samples a mask $\mathbf{y}$ from a large box $[-\gamma_1, \gamma_1]$, computes $\mathbf{z} = \mathbf{y} + c\mathbf{s}$, and **rejects/restarts** whenever $\mathbf{z}$ lands near the border ($\|\mathbf{z}\|_\infty \ge \gamma_1 - \beta$). Accepted $\mathbf{z}$ values are strictly uniform and independent of $\mathbf{s}$.

## Definitions and Main Results

ML-DSA works over $R_q = \mathbb{Z}_{8\,380\,417}[X]/(X^{256}+1)$:

| Parameter Set | NIST Level | $(k \times \ell)$ | Public Key `pk` | Signature `sig` |
| :--- | :--- | :--- | :--- | :--- |
| **ML-DSA-44** | Level 2 | $4 \times 4$ | $1312$ B | $2420$ B |
| **ML-DSA-65** | Level 3 | $6 \times 5$ | $1952$ B | $3309$ B |
| **ML-DSA-87** | Level 5 | $8 \times 7$ | $2592$ B | $4627$ B |

## Worked Example

In 1D with $s \in \{-1, 0, 1\}$, $c \in \{-1, 1\}$ ($\beta = 1$), and $y \in [-10, 10]$ ($\gamma_1 = 10$), accepting only $|z| \le 9$ gives acceptance probability $19/21 \approx 90.5\%$ and hides $s$ completely.

## Applications

**ML-DSA-65** is the general-purpose post-quantum signature standard for X.509 certificates, TLS 1.3, code signing, and firmware updates.

## Exercises and Extensions

### Tier 1: Computational

With $\gamma_1 = 10$ and $\beta = 2$, what is the safe interval for $z$ and the acceptance probability?

<details markdown="1">
<summary>Hint / Solution</summary>
Safe interval $[-8, 8]$ ($17$ values out of $21$), probability $17/21 \approx 81.0\%$.
</details>

### Tier 2: Proof / Application

Why does ML-DSA rely on **both** Module-LWE and Module-SIS?

<details markdown="1">
<summary>Hint / Solution</summary>
Module-LWE hides the secret key inside the public key; Module-SIS ensures unforgeability.
</details>

### Tier 3: Analysis

Why do $3$-certificate X.509 chains and UDP DNSSEC face bandwidth pressure with ML-DSA-65?

<details markdown="1">
<summary>Hint / Solution</summary>
Public keys plus signatures grow to $\sim 5.2$ KB per certificate ($\sim 15.8$ KB for a 3-cert chain) vs. $\sim 128$ B for ECDSA.
</details>

### Tier 4: Practice / Coding

Simulate $100\,000$ 1D signatures ($s = 1, \gamma_1 = 10, \beta = 1$) in Python with and without rejection sampling.

<details markdown="1">
<summary>Hint / Solution</summary>
Without aborts, $z = \pm 11$ leaks $cs$; with aborts, $z$ is completely flat on $[-9, 9]$.
</details>

### Tier 5: Exploratory

Compare **ML-DSA** against **Falcon (FN-DSA)**: why are Falcon signatures smaller ($666$ B) yet much harder to implement safely in constant time?

**Additional Practice.**

1. Why is $q = 8\,380\,417$ chosen so $512 \mid (q - 1)$?
2. Give one scenario favoring **ML-DSA** over **SLH-DSA**.

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- **ML-DSA (FIPS 204)** uses **Fiat–Shamir with Aborts** so signatures leak zero information about $\mathbf{s}$.
- Security rests on **Module-LWE** and **Module-SIS**.
- **ML-DSA-65** (`sig = 3309` B) is fast and serves as NIST's primary general-purpose PQ signature.

</div>

## References

- NIST FIPS 204 (2024). *ML-DSA Standard*.
