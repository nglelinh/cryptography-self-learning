---
layout: post
title: "Modern Applications"
chapter: '15'
order: 10
lang: en
categories:
- chapter15
excerpt: "Real-world PQC deployments in TLS 1.3, Signal PQXDH, Apple iMessage PQ3, OpenSSH, CNSA 2.0, and a 4-step migration checklist."
---

<div class="textbook-objectives" markdown="1">

**Learning Objectives.** After this lesson, you will be able to:

- identify major production PQC deployments (**TLS 1.3, Signal PQXDH, iMessage PQ3, OpenSSH**);
- draft a risk-prioritized **4-step PQC migration roadmap**;
- build a basic **Cryptographic Bill of Materials (CBOM)**.

</div>

## Opening Problem

Post-quantum cryptography is already live: browsers, CDNs, and messaging apps negotiate hybrid PQ keys billions of times per day. Where should engineering teams start migrating their own systems?

## Intuition and Discovery

Prioritize by **data confidentiality lifetime**: protect long-lived traffic against HNDL with hybrid KEMs first, upgrade symmetric keys to 256 bits, then migrate signatures and PKI.

## Definitions and Main Results

| System | PQC Mechanism | Protection |
| :--- | :--- | :--- |
| **TLS 1.3 (Chrome, Cloudflare)** | `X25519MLKEM768` | Hybrid KEM against HNDL |
| **Signal** | **PQXDH** | X25519 + ML-KEM-1024 |
| **Apple iMessage** | **PQ3** | P-256 + ML-KEM-1024 + rekeying |
| **OpenSSH** | `mlkem768x25519-sha256` | Hybrid SSH KEX |
| **CNSA 2.0** | ML-KEM-1024, ML-DSA-87, AES-256 | National-security roadmap |

**4-step roadmap:** (1) CBOM inventory, (2) enable hybrid KEM, (3) standardize on AES-256 / SHA-256/384, (4) migrate signatures & PKI to ML-DSA / SLH-DSA.

## Worked Example

Adding `mlkem768x25519-sha256` to SSH adds roughly **$2.3$ KB** once during handshake, while subsequent `AES-256-GCM` bulk encryption incurs zero extra overhead.

## Applications

This chapter closes the full course arc — from classical ciphers through symmetric/asymmetric cryptography, protocols, and advanced primitives to the post-quantum frontier.

## Exercises and Extensions

### Tier 1: Computational

Between (a) a public static website and (b) a VPN carrying long-lived customer records, which should migrate to hybrid KEM first?

<details markdown="1">
<summary>Hint / Solution</summary>
**(b)** — long-lived sensitive records face immediate HNDL exposure.
</details>

### Tier 2: Proof / Application

Why does **Apple iMessage PQ3** perform periodic ML-KEM rekeying beyond initial handshake?

<details markdown="1">
<summary>Hint / Solution</summary>
To achieve post-compromise recovery even against a quantum adversary.
</details>

### Tier 3: Analysis

Why do low-cost IoT microcontrollers struggle with `ML-DSA-65` and `SLH-DSA-128s`?

<details markdown="1">
<summary>Hint / Solution</summary>
Tight RAM/Flash budgets for multi-KB signatures and polynomial buffers, plus long field lifetimes without OTA updates.
</details>

### Tier 4: Practice / Coding

Draft a sample CBOM for a small web app (TLS, JWT, DB encryption, password hashing, code signing) and assign PQ replacements.

<details markdown="1">
<summary>Hint / Solution</summary>
TLS $\to$ `X25519MLKEM768`; JWT/Code signing $\to$ `ML-DSA-65`; DB $\to$ `AES-256-GCM`; Passwords $\to$ `Argon2id`.
</details>

### Tier 5: Exploratory

Compare **pure PQC** (CNSA 2.0) versus **hybrid PQC** (IETF/ENISA) migration strategies.

**Additional Practice.**

1. Why does `Argon2id` require minimal changes for the quantum era?
2. Pick three advanced cryptography topics you want to explore next.

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- **X25519MLKEM768**, **PQXDH**, **PQ3**, and **OpenSSH hybrid** are deployed at global scale today.
- Migration order: **CBOM $\to$ hybrid KEM $\to$ AES-256/SHA-384 $\to$ ML-DSA/SLH-DSA PKI**.
- Congratulations on completing **Chapter 15** and the entire cryptography self-learning course!

</div>

## References

- Kret, E., & Schmidt, R. (2023). *The PQXDH Key Agreement Protocol*. Signal.
- Apple SEAR (2024). *iMessage with PQ3*.
