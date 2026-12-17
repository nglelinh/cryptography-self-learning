---
layout: post
title: "Modern Applications: Web PKI, Sigstore, Code Signing & SLH-DSA"
chapter: '12'
order: 10
lang: en
categories:
- chapter12
excerpt: "Modern signature and PKI ecosystems: mTLS (SPIFFE), keyless software signing with Sigstore (Fulcio + Rekor), and post-quantum migration to ML-DSA and SLH-DSA."
---

<div class="textbook-objectives" markdown="1">

**Learning Objectives.** After this lesson, you will be able to:

- explain **Sigstore (Fulcio + Rekor)** keyless software signing;
- distinguish **Web PKI / mTLS**, **Code Signing**, and **Document Signing**;
- outline the post-quantum migration to **NIST FIPS 204 (ML-DSA)** and **FIPS 205 (SLH-DSA)**.

</div>

## Opening Problem

Managing long-lived GPG keys for open-source releases is error-prone. **Sigstore** replaces static signing keys with ephemeral $10$-minute X.509 certificates tied to OIDC identity and an immutable Merkle transparency log.

**Question:** How does Sigstore verify software years after an ephemeral certificate expires?

## Intuition and Exploration

1. **Sigstore (Fulcio + Rekor):** Generate an ephemeral keypair in RAM, authenticate via OIDC to receive a $10$-minute Fulcio X.509 certificate, sign the artifact, record the signature + certificate in the **Rekor** Merkle log, and discard the private key.
2. **mTLS (SPIFFE / SPIRE):** Microservices authenticate mutually using short-lived, automatically rotated X.509 SVIDs.
3. **Post-Quantum Signatures:** Firmware adopts **LMS/XMSS**; general PKI transitions to **ML-DSA (FIPS 204)** and **SLH-DSA (FIPS 205)**.

## Formal Definitions and Main Results

<div class="textbook-statement" markdown="1">

| Domain | Current Standard | Post-Quantum Standard |
| :--- | :--- | :--- |
| **Web PKI / TLS** | ECDSA, RSA-PSS, Ed25519 + CT | **ML-DSA (FIPS 204)**, **SLH-DSA (FIPS 205)** |
| **Software Supply Chain** | **Sigstore** (Fulcio + Rekor) | ML-DSA / SLH-DSA in Rekor |
| **Firmware Secure Boot** | RSA-PSS, ECDSA | **LMS / XMSS** or **SLH-DSA** |

</div>

## Worked Examples and Computation

<div class="textbook-example" markdown="1">

**Example 1.** A container signed at `10:01` under a `10:00`–`10:10` Fulcio certificate remains verifiable in 2028 because Rekor's Merkle Inclusion Proof cryptographically timestamps the signature inside the $10$-minute validity window.

</div>

## Applications

PyPI, npm, Homebrew, Kubernetes, and GitHub Artifact Attestations use Sigstore to secure software supply chains.

## Exercises and Extensions

### Tier 1: Computational

What happens if Sigstore issues $10$-minute certificates *without* a public timestamping log like Rekor?

<details markdown="1">
<summary>Answer</summary>

Verifiers could not prove a signature was created during the $10$-minute validity window, causing verification to fail once the certificate expires.

</details>

### Tier 2: Conceptual

How does Sigstore's keyless signing eliminate long-term private key theft?

<details markdown="1">
<summary>Answer</summary>

The ephemeral private key lives only in RAM for seconds and is discarded immediately after logging to Rekor.

</details>

### Tier 3: Analytical & Proofs

Why did hardware vendors adopt stateful **LMS/XMSS** for Secure Boot early?

<details markdown="1">
<summary>Answer</summary>

Device bootloaders only *verify* using tiny SHA-256 code, while factory HSMs easily manage monotonic state counters.

</details>

### Tier 4: Comparative & Critical Thinking

Compare **ML-DSA (FIPS 204)** vs. **SLH-DSA (FIPS 205)** for TLS handshake certificates.

<details markdown="1">
<summary>Answer</summary>

ML-DSA-65 is much smaller ($\sim 5.2$ KB combined key+sig) for frequent TLS handshakes, whereas SLH-DSA ($7.8$–$30$ KB) serves as a conservative hash-only fallback for Root CAs and software signing.

</details>

### Tier 5: Exploratory

Explore **SPIFFE / SPIRE** short-lived X.509 SVIDs for Kubernetes mTLS.

**Additional Practice.** Run `python3 labs/chapter12/test_lab12.py`.

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- Sigstore combines OIDC, $10$-minute X.509 certificates, and Rekor Merkle logs for keyless signing.
- Modern PKI is migrating toward **ML-DSA (FIPS 204)** and **SLH-DSA (FIPS 205)**.

</div>

## References

- Z. Newman et al., *Sigstore: Software Signing for Everybody*, ACM CCS 2022.
- NIST FIPS 204 & FIPS 205, 2024.
