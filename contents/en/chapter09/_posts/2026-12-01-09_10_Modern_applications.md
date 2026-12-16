---
layout: post
title: "Modern Applications: TLS 1.3 ECDHE, Signal X3DH, and Forward Secrecy"
chapter: '09'
order: 10
lang: en
categories:
- chapter09
excerpt: "How TLS 1.3 mandates ephemeral DH for Perfect Forward Secrecy, Signal's X3DH combining four DH exchanges for asynchronous E2EE, and the Double Ratchet."
---

<div class="textbook-objectives" markdown="1">

**Learning Objectives.** After this lesson, you will be able to:

- define **Perfect Forward Secrecy (PFS)** and explain why **TLS 1.3** mandates ephemeral Diffie–Hellman (`ECDHE` / `FFDHE`);
- analyze **Signal's X3DH (Extended Triple Diffie–Hellman)** combining up to four DH computations for authenticated, offline-capable key agreement;
- describe how the **Double Ratchet** continuously mixes fresh Diffie–Hellman entropy across messages.

</div>

## Opening Problem

For years, HTTPS servers used **static RSA key transport**: browsers encrypted a premaster secret under the server's long-term RSA public key. If that server private key was stolen or subpoenaed five years later, an eavesdropper who recorded all traffic over those five years could **retroactively decrypt every single past session**!

**Question:** Why is **Ephemeral Diffie–Hellman** immune to future long-term key compromise (**Forward Secrecy**), and how did Signal adapt Diffie–Hellman so users can message each other even when the recipient is offline?

## Intuition and Exploration

- **Forward Secrecy (PFS):** Every session generates fresh ephemeral DH secrets $(a, g^a)$ and $(b, g^b)$ that **live in RAM for seconds and are immediately erased**! The server's long-term key is used *only* to sign the handshake transcript (Lesson 09.03), never to wrap traffic keys. Even if the signing key leaks 5 years later, past sessions remain unbreakable!
- **Signal X3DH (Messaging Offline Recipients):** Bob pre-uploads a bundle of public keys to Signal's server: Identity Key $IK_B$, Signed Prekey $SPK_B$, and a batch of **One-Time Prekeys** $OPK_B$. Alice fetches Bob's bundle and executes **3–4 Diffie–Hellman exchanges simultaneously**!

## Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">
**Definition 1 (Perfect Forward Secrecy — PFS).** A key-exchange protocol provides **Forward Secrecy** if compromising all parties' long-term secret keys at time $T$ **does not** compromise any session keys established prior to time $T$.
</div>

<div class="textbook-statement" markdown="1">
**Signal X3DH Protocol (Four DH Computations).** Alice (identity $IK_A$, ephemeral $EK_A$) initiates a session with Bob's bundle $(IK_B, SPK_B, OPK_B)$:
1. $\mathrm{DH}_1 = \mathrm{DH}(IK_A, SPK_B)$ — authenticates Alice to Bob.
2. $\mathrm{DH}_2 = \mathrm{DH}(EK_A, IK_B)$ — authenticates Bob to Alice.
3. $\mathrm{DH}_3 = \mathrm{DH}(EK_A, SPK_B)$ — provides forward secrecy even if $OPK_B$ is exhausted.
4. $\mathrm{DH}_4 = \mathrm{DH}(EK_A, OPK_B)$ — strengthens forward secrecy (the server deletes $OPK_B$ immediately upon delivery!).
Master secret: $SK = \mathsf{HKDF}(\mathrm{DH}_1 \parallel \mathrm{DH}_2 \parallel \mathrm{DH}_3 \parallel \mathrm{DH}_4)$.
</div>

## Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (TLS 1.3 1-RTT Handshake with X25519).**
Unlike TLS 1.2's 2-RTT handshake, TLS 1.3 includes the client's DH share in the very first flight:
1. **Client $\to$ Server (`ClientHello`):** sends supported groups + **`key_share`** $A = g^a$ (typically X25519 or hybrid post-quantum `X25519MLKEM768`).
2. **Server $\to$ Client (`ServerHello` + Encrypted Extensions + `CertificateVerify`):** picks $b$, derives $K = \mathsf{HKDF}(A^b)$, sends $B = g^b$, and **immediately encrypts its certificate and `CertificateVerify` signature** under the newly derived handshake key! Application data starts after just **1 round trip (1-RTT)**!
</div>

## Applications

- **TLS 1.3 (RFC 8446):** Enforces 100% Forward Secrecy (completely removing non-PFS `TLS_RSA_*` suites).
- **Signal, WhatsApp, Google Messages (RCS E2EE):** Pairs **X3DH** (asynchronous session setup) with the **Double Ratchet** (continuously sending new ephemeral DH public keys on every turn to achieve both Forward Secrecy and **Post-Compromise Security**, healing automatically after a temporary key leak!).
- **WireGuard VPN:** Uses the **Noise_IK** pattern performing three DH operations (`es`, `ss`, `ee`) over Curve25519 in a single 1-RTT handshake.

## Exercises and Extensions

### Tier 1: Computational

**Exercise 1.** In Signal X3DH using Curve25519 (32-byte public keys), what is the total byte size of Bob's three public keys ($IK_B, SPK_B, OPK_B$) fetched by Alice (excluding the signature on $SPK_B$)?

<details markdown="1">
<summary>Solution</summary>

$3 \times 32 = 96$ bytes (plus the 64-byte Ed25519 signature on $SPK_B$, just $160$ bytes total!).

</details>

### Tier 2: Conceptual

**Exercise 2.** In TLS 1.3, why does stealing the server's long-term RSA/ECDSA certificate private key a year later fail to decrypt HTTPS traffic recorded last year?

<details markdown="1">
<summary>Solution</summary>

The certificate key is used *only* to sign `CertificateVerify` during authentication; traffic keys come from ephemeral DH secrets $(a, b)$ erased right after the handshake. Without $a$ or $b$, even the server itself cannot recompute $g^{ab}$ from recorded traffic.

</details>

### Tier 3: Analytical & Proofs

**Exercise 3.** In Signal X3DH, explain the distinct role of $\mathrm{DH}_1$ and $\mathrm{DH}_4$: what security property weakens if $\mathrm{DH}_1$ is omitted, or if $\mathrm{DH}_4$ is omitted?

<details markdown="1">
<summary>Solution</summary>

- Omitting $\mathrm{DH}_1 = \mathrm{DH}(IK_A, SPK_B)$ removes cryptographic sender authentication linking the session to Alice's identity key $IK_A$.
- Omitting $\mathrm{DH}_4 = \mathrm{DH}(EK_A, OPK_B)$ (when one-time prekeys are depleted) still leaves PFS via $\mathrm{DH}_3 = \mathrm{DH}(EK_A, SPK_B)$ until $SPK_B$ rotates, but loses the immediate single-use key erasure of $OPK_B$.

</details>

### Tier 4: Comparative & Critical Thinking

**Exercise 4.** Contrast **Forward Secrecy (past protection)** with **Post-Compromise Security (future healing)** in Signal's **Double Ratchet**. Which property does the Symmetric Ratchet (KDF chain) provide, and why is the **DH Ratchet** essential?

<details markdown="1">
<summary>Solution</summary>

A Symmetric Ratchet ($K_{i+1} = \mathsf{KDF}(K_i)$) provides **Forward Secrecy** (compromised $K_i$ cannot invert to $K_{i-1}$), yet an attacker holding $K_i$ can compute all future keys $K_{i+1}, K_{i+2}, \dots$! Only by mixing fresh **DH Ratchet** entropy ($g^{a_{\text{new}} b_{\text{new}}}$) on each reply can the session lock the attacker back out and achieve **Post-Compromise Security**!

</details>

### Tier 5: Exploratory

**Exercise 5.** Look up **PQXDH (Post-Quantum Extended Diffie–Hellman)**, deployed by Signal in late 2023, which combines Curve25519 X3DH with **ML-KEM-1024** to defend against *"Harvest Now, Decrypt Later"* quantum threats.

**Additional Practice.**

**Exercise 6.** Map each component of a modern TLS 1.3 cipher suite (`X25519` + `Ed25519`/`ECDSA` + `HKDF` + `AES-GCM`/`ChaCha20-Poly1305`) to the corresponding chapter in this course.

<details markdown="1">
<summary>Solution</summary>

`X25519` (ECDHE, Chapters 09–10), `HKDF` (Chapter 07), `AES-GCM` / `ChaCha20-Poly1305` (Chapters 04–06), and `Ed25519`/`ECDSA` transcript signatures (Lesson 09.03 & Chapter 10).

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- **Perfect Forward Secrecy (PFS)** protects past traffic even after long-term key compromise by erasing ephemeral DH secrets $(a, b)$ immediately.
- **TLS 1.3** achieves 100% PFS in 1-RTT via ECDHE + HKDF + `CertificateVerify`.
- **Signal X3DH & Double Ratchet** combine asynchronous DH handshakes with continuous DH key rotation for both PFS and Post-Compromise Security.

</div>

## References

- M. Marlinspike, T. Perrin. *The X3DH Key Agreement Protocol* & *The Double Ratchet Algorithm*, Signal Specifications, 2016.
- RFC 8446. *The Transport Layer Security (TLS) Protocol Version 1.3*, 2018.
