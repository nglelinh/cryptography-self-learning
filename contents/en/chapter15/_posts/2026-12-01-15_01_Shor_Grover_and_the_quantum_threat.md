---
layout: post
title: "Shor's Algorithm, Grover's Algorithm, and the Quantum Threat"
chapter: '15'
order: 1
lang: en
categories:
- chapter15
excerpt: "How Shor breaks RSA/DH/ECC in polynomial time, how Grover halves symmetric key security, and the urgency of Harvest Now, Decrypt Later."
---

<div class="textbook-objectives" markdown="1">

**Learning Objectives.** After this lesson, you will be able to:

- explain why **Shor's algorithm (1994)** breaks RSA, Diffie–Hellman, and ECC;
- quantify the quadratic speedup of **Grover's algorithm (1996)** on AES and SHA;
- assess the **Harvest Now, Decrypt Later (HNDL)** threat model.

</div>

## Opening Problem

HTTPS, code signing, and banking authentication all rest on factoring or discrete logarithms. A sufficiently large quantum computer collapses those problems from billions of years to hours, yet leaves AES-256 standing.

## Intuition and Discovery

Quantum computers exploit **interference**, not brute-force parallelism:

- **Shor's algorithm** uses the Quantum Fourier Transform to find periods in polynomial time $O((\log n)^3)$, destroying RSA, DH, and ECC.
- **Grover's algorithm** accelerates unstructured search quadratically from $O(N)$ to $O(\sqrt{N})$, effectively halving symmetric key bit-strength.

## Definitions and Main Results

| Primitive | Classical Security | Quantum Attack | Post-Quantum Security |
| :--- | :--- | :--- | :--- |
| **RSA-2048 / 3072** | $112$–$128$ bit | **Shor** | **Broken ($0$ bit)** |
| **DH / ECDH / ECDSA** | $128$ bit | **Shor** | **Broken ($0$ bit)** |
| **AES-128** | $128$ bit | **Grover** | $\sim 64$ bit (weak) |
| **AES-256** | $256$ bit | **Grover** | $\sim 128$ bit (secure) |
| **SHA-256** | $256$ / $128$ bit | Grover / BHT | $\sim 128$ bit preimage |

**HNDL:** adversaries can record RSA/ECDH-encrypted traffic today and decrypt it years later once cryptographically relevant quantum computers arrive.

## Worked Example

Grover drops ideal AES-128 brute-force queries from $2^{128}$ to $\sqrt{2^{128}} = 2^{64}$, whereas AES-256 remains at $2^{128}$ quantum queries.

## Applications

These estimates drive global migration roadmaps (e.g., CNSA 2.0): retain **AES-256 / SHA-384** and replace all **RSA, DH, ECDH, ECDSA, and EdDSA** with PQC.

## Exercises and Extensions

### Tier 1: Computational

What minimum symmetric key length gives $96$ bits of ideal post-quantum security against Grover?

<details markdown="1">
<summary>Hint / Solution</summary>
Since $k \mapsto k/2$, we need $k \ge 192$ bits (**AES-192** or recommended **AES-256**).
</details>

### Tier 2: Proof / Application

Why do digital signatures face less immediate HNDL pressure than key exchange?

<details markdown="1">
<summary>Hint / Solution</summary>
A signature forged 15 years later cannot retroactively spoof a completed past TLS handshake (except long-lived root CAs and firmware).
</details>

### Tier 3: Analysis

When splitting a Grover search across $P$ quantum computers, how does runtime scale?

<details markdown="1">
<summary>Hint / Solution</summary>
By $\sqrt{P}$, not $P$, making practical AES-128 quantum attacks much harder than naive $2^{64}$ estimates.
</details>

### Tier 4: Practice / Coding

Test the Grover calculator on Tab 2 of `interactives/chapter15/pqc_lab.html` for AES-128, AES-192, and AES-256.

<details markdown="1">
<summary>Hint / Solution</summary>
AES-128 yields $64$ bits (warning); AES-256 yields $128$ bits (secure).
</details>

### Tier 5: Exploratory

Why does ECC-256 actually require fewer logical qubits to break with Shor's algorithm than RSA-2048?

**Additional Practice.**

1. Explain the memory bottleneck of the BHT quantum collision-finding algorithm.
2. Name two datasets whose confidentiality horizon exceeds $15$ years.

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- **Shor (1994)** breaks RSA, DH, and ECC in polynomial time.
- **Grover (1996)** halves symmetric security $\implies$ deploy **AES-256** and **SHA-256/384**.
- **HNDL** makes migrating key exchange the top immediate priority.

</div>

## References

- Shor, P. W. (1994). *Algorithms for Quantum Computation*. FOCS.
- Grover, L. K. (1996). *A Fast Quantum Mechanical Algorithm for Database Search*. STOC.
