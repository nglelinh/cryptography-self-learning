---
layout: post
title: "Hybrid Migration with X25519MLKEM768 and Comparison with QKD/BB84"
chapter: '15'
order: 7
lang: en
categories:
- chapter15
excerpt: "How X25519MLKEM768 hedges classical and post-quantum security in TLS 1.3, and why PQC outperforms QKD/BB84 for Internet-scale deployment."
---

<div class="textbook-objectives" markdown="1">

**Learning Objectives.** After this lesson, you will be able to:

- explain **hybrid key exchange** (`X25519MLKEM768`) in TLS 1.3;
- derive why an intercept-resend Eve causes **$\mathrm{QBER} \approx 25\%$** in **BB84**;
- compare **PQC** against **QKD/BB84** on infrastructure, authentication, and range.

</div>

## Opening Problem

Migrating solely to a brand-new post-quantum algorithm risks unknown bugs; staying solely on `X25519` leaves traffic exposed to HNDL. Running both together gives the best of both worlds.

## Intuition and Discovery

`X25519MLKEM768` derives the session secret as:

$$K = \mathrm{KDF}(K_{\mathrm{cl}} \| K_{\mathrm{pq}} \| \text{context}),$$

remaining secure as long as **at least one** of X25519 or ML-KEM-768 stays unbroken.

## Definitions and Main Results

In **BB84**, Alice transmits polarized photons in random rectilinear ($+$) or diagonal ($\times$) bases. An intercept-resend Eve guesses the wrong basis $50\%$ of the time, flipping Bob's sifted bit $50\%$ of those times — producing $\mathrm{QBER} = 0.5 \times 0.5 = 25\%$.

| Criterion | PQC (ML-KEM / ML-DSA) | QKD (BB84) |
| :--- | :--- | :--- |
| **Security basis** | Math assumptions | Quantum physics |
| **Deployment** | Software over existing IP | Dedicated fiber & photon detectors |
| **Authentication** | Built in (ML-DSA / PKI) | Still requires classical/PQC auth |
| **Range** | Global via routers | $\sim 100$ km without trusted relays |

## Worked Example

Simulating $400$ qubits yields $\sim 200$ sifted bits: $\mathrm{QBER} = 0\%$ without Eve and $\approx 25\%$ with an intercept-resend Eve.

## Applications

Major agencies (NSA, NCSC, BSI) recommend **PQC (and hybrid PQC)** over QKD for mainstream Internet security.

## Exercises and Extensions

### Tier 1: Computational

If Eve intercepts only $40\%$ of BB84 photons, what expected QBER appears on the sifted key?

<details markdown="1">
<summary>Hint / Solution</summary>
$0.40 \times 25\% = 10\%$.
</details>

### Tier 2: Proof / Application

Why does feeding $K_{\mathrm{cl}} \| K_{\mathrm{pq}}$ into a KDF remain secure if one component breaks?

<details markdown="1">
<summary>Hint / Solution</summary>
A strong KDF stays pseudorandom as long as at least one concatenated input retains full entropy.
</details>

### Tier 3: Analysis

Why does BB84 still require an **authenticated classical channel**?

<details markdown="1">
<summary>Hint / Solution</summary>
Without authentication, a MITM runs separate BB84 sessions with Alice and Bob with $0\%$ QBER.
</details>

### Tier 4: Practice / Coding

Run `simulate_bb84` in `labs/chapter15/lab15_pqc_bb84.py` (`test_bb84_qber`).

<details markdown="1">
<summary>Hint / Solution</summary>
Clean run yields `0.0`; Eve run yields roughly `0.25`.
</details>

### Tier 5: Exploratory

Explain which transcript context fields should be bound inside a hybrid KEM combiner KDF.

**Additional Practice.**

1. Describe one niche scenario suited to QKD.
2. Why can `X25519MLKEM768` cause TLS `ClientHello` messages to exceed $1500$ bytes?

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- **X25519MLKEM768** remains secure as long as either classical or PQ assumptions hold.
- **BB84** detects eavesdropping via $\mathrm{QBER} \approx 25\%$ but still requires authentication and dedicated hardware.
- **PQC** is the scalable path for global Internet migration.

</div>

## References

- Bennett, C. H., & Brassard, G. (1984). *Quantum Cryptography*. IEEE ICCSSP.
