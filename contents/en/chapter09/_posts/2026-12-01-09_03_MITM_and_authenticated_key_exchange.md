---
layout: post
title: "Man-in-the-Middle Attacks and Authenticated Key Exchange"
chapter: '09'
order: 3
lang: en
categories:
- chapter09
excerpt: "Why unauthenticated Diffie–Hellman collapses against active MITM attackers, how PKI signatures and transcript binding (SIGMA / TLS 1.3 AKE) defeat it, and passive vs. active security."
---

<div class="textbook-objectives" markdown="1">

**Learning Objectives.** After this lesson, you will be able to:

- trace a **Man-in-the-Middle (MITM)** attack against unauthenticated Diffie–Hellman step by step;
- explain how **digital signatures / PKI certificates** and **transcript hashing** build Authenticated Key Exchange (**AKE** / the **SIGMA** pattern in TLS 1.3);
- distinguish **passive** eavesdropping security from **active** network-attacker security.

</div>

## Opening Problem

Pure Diffie–Hellman resists a passive eavesdropper Eve. On the real internet, however, routers, public Wi-Fi, and ISPs can **intercept, drop, and modify** packets in flight! When Alice receives a value $B$, how does she know $B$ truly came from Bob rather than an active attacker Mallory?

**Question:** How does a Man-in-the-Middle (MITM) attack break unauthenticated Diffie–Hellman, and why is merely signing $g^b$ insufficient without **transcript binding**?

## Intuition and Exploration

Without mutual authentication:
- Alice sends $A = g^a$; Mallory intercepts it and forwards $M = g^m$ to Bob.
- Bob sends $B = g^b$; Mallory intercepts it and forwards $M = g^m$ to Alice.
- Alice derives $K_{AM} = g^{am}$ believing she talks to Bob; Bob derives $K_{MB} = g^{mb}$ believing he talks to Alice.
- Mallory holds **both** $K_{AM}$ and $K_{MB}$, decrypting, reading or altering messages, and re-encrypting them silently!

## Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">
**Definition 1 (Authenticated Key Exchange — AKE).** An AKE protocol guarantees:
1. **Correctness:** Honest parties finish with the identical session key $K$ and matching partner identities.
2. **Session-Key Security (CK / eCK):** Even against an active attacker controlling the network (dropping, injecting, replaying, or corrupting other sessions), the target session's key $K$ remains indistinguishable from uniform random bits.
</div>

<div class="textbook-statement" markdown="1">
**The SIGMA Pattern (Sign-and-MAC — Basis of IKEv2 and TLS 1.3).** To defeat both MITM and Unknown Key-Share attacks, Bob signs the **entire session transcript** $\mathsf{H}(A \parallel B \parallel \text{metadata})$ with his long-term key (never just $B$ alone!) and adds a MAC keyed from $g^{ab}$ proving possession of the session key.
</div>

## Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (The Danger of Context-Free Signatures).**
Suppose Bob merely signs his own public share $\sigma_B = \mathsf{Sign}_{sk_B}(B)$ and sends $(B, \sigma_B)$. Without binding Alice's identity or the full transcript $(A, B)$, Mallory can replay $(B, \sigma_B)$ or trick Bob into thinking he is talking to Mallory instead of Alice (**Unknown Key-Share Attack**).
In **TLS 1.3**, the server's `CertificateVerify` signs `SHA-256("TLS 1.3, server CertificateVerify" || Transcript-Hash(ClientHello || ServerHello || Certificate))`, cryptographically binding both client share $A$ and server share $B$!
</div>

## Applications

- **TLS 1.3 (HTTPS):** Authenticates ECDHE via X.509 certificates and `CertificateVerify` over the handshake transcript (plus optional client mTLS).
- **SSH (`ssh-ed25519`):** Signs the **exchange hash $H$** covering cookies, DH shares $A, B$, and host public key, paired with Trust On First Use (TOFU).
- **Out-of-Band Verification (Signal / WhatsApp Safety Numbers):** Users compare a 60-digit fingerprint / QR code of long-term identity keys to detect even a compromised server attempting MITM.

## Exercises and Extensions

### Tier 1: Computational

**Exercise 1.** Using the parameters in Tab 1 of `dlog_dh_lab.html` ($p = 2039, g = 4, a = 317, b = 642$) with MITM enabled ($m = 555$), compute $K_{AM} = g^{am} \bmod p$ and $K_{MB} = g^{mb} \bmod p$.

<details markdown="1">
<summary>Solution</summary>

With $p = 2039, g = 4$: $A = 4^{317} \bmod 2039 = 558$, $B = 4^{642} \bmod 2039 = 577$, and $M = 4^{555} \bmod 2039 = 1712$. Thus $K_{AM} = 1712^{317} \bmod 2039 = 123$ and $K_{MB} = 1712^{642} \bmod 2039 = 99$.

</details>

### Tier 2: Conceptual

**Exercise 2.** Why does HTTPS (the browser padlock) stop MITM attacks on public café Wi-Fi, whereas unauthenticated Diffie–Hellman over plain HTTP fails?

<details markdown="1">
<summary>Solution</summary>

HTTPS authenticates the server's ECDHE parameters with a digital signature backed by a trusted CA-signed **X.509 certificate**. A rogue Wi-Fi router lacks the private key matching the domain's certificate and cannot forge `CertificateVerify`.

</details>

### Tier 3: Analytical & Proofs

**Exercise 3.** Describe an **Unknown Key-Share (UKS) Attack** if Bob signs $(A, B)$ without binding partner identities or confirming the key via MAC (as in SIGMA).

<details markdown="1">
<summary>Solution</summary>

Mallory intercepts Alice's $A = g^a$ and forwards it unchanged to Bob while claiming "I am Mallory." Bob computes $K = A^b = g^{ab}$ believing he shares $K$ with Mallory, while Alice believes she shares $K$ with Bob—breaking identity binding in financial or access-control protocols.

</details>

### Tier 4: Comparative & Critical Thinking

**Exercise 4.** Compare **centralized PKI / CA certificates** (HTTPS) with **TOFU + Safety Numbers** (SSH / Signal). Which scales better to arbitrary websites, and which protects even against a compromised central authority?

<details markdown="1">
<summary>Solution</summary>

PKI/CAs let browsers verify millions of unfamiliar websites immediately using pre-installed Root CAs (great usability, though trusting many CAs). TOFU + Safety Numbers require no trusted third-party CA: comparing Safety Numbers out-of-band catches even a malicious server or CA.

</details>

### Tier 5: Exploratory

**Exercise 5.** Look up **PAKE (Password-Authenticated Key Exchange)** protocols such as **OPAQUE** and **SPAKE2**, which let two parties sharing only a short password establish a strong DH key immune to both MITM and offline dictionary attacks.

**Additional Practice.**

**Exercise 6.** Open Tab 1 of `dlog_dh_lab.html` (Lesson 09.08), switch the channel mode to `Mallory đứng giữa (MITM)`, and verify that $K_{AM} \ne K_{MB}$ while Mallory holds both.

<details markdown="1">
<summary>Solution</summary>

Alice and Bob derive distinct keys ($K_{AM} \ne K_{MB}$), while Mallory computes both via $A^m$ and $B^m$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- Unauthenticated Diffie–Hellman is vulnerable to **Man-in-the-Middle (MITM)** attacks.
- Modern AKE protocols (like **SIGMA** in TLS 1.3) sign the entire **transcript hash** with long-term keys and bind PKI certificates.
- Complementary defenses include **TOFU / Safety Numbers** and **PAKE**.

</div>

## References

- H. Krawczyk. "SIGMA: The 'SIGn-and-MAc' Approach to Authenticated Diffie–Hellman and Its Use in the IKE Protocols", *CRYPTO 2003*.
- RFC 8446. *The Transport Layer Security (TLS) Protocol Version 1.3*, 2018.
