---
layout: post
title: "Modern Applications: TLS 1.3, Bitcoin/Ethereum, SSH, and Signal"
chapter: '11'
order: 10
lang: en
categories:
- chapter11
excerpt: "ECC in production: X25519 and P-256 in TLS 1.3, secp256k1 in Bitcoin/Ethereum, Ed25519 in OpenSSH/Signal, BLS12-381 in Ethereum 2.0, and hybrid post-quantum X25519+ML-KEM."
---

<div class="textbook-objectives" markdown="1">

**Learning Objectives.** After this lesson, you will be able to:

- map production curves (`X25519`, `Ed25519`, `P-256`, `secp256k1`, `BLS12-381`) to their primary ecosystems;
- explain Ethereum's `ecrecover` public-key recovery from $(r, s, v)$;
- describe **Hybrid Post-Quantum** key exchange (`X25519MLKEM768`) in TLS 1.3 and OpenSSH.

</div>

## Opening Problem

Different ecosystems choose different elliptic curves based on hardware support, FIPS compliance, constant-time safety, or signature aggregation.

**Question:** Why does production cryptography deploy five distinct curves, and how is ECC transitioning to the post-quantum era?

## Intuition and Exploration

| Curve | Form | Field | Key Ecosystems | Why Chosen |
| :--- | :--- | :--- | :--- | :--- |
| **X25519** | Montgomery | $2^{255}-19$ | TLS 1.3, WireGuard, Signal | Constant-time, $32$ bytes, twist-secure |
| **Ed25519** | Twisted Edwards | $2^{255}-19$ | OpenSSH, Git, Solana | Complete addition, fast deterministic signing |
| **NIST P-256** | Short Weierstrass | $256$-bit | WebAuthn / Passkeys, FIPS TLS | Hardware TPM / Secure Enclave support |
| **secp256k1** | $y^2 = x^3 + 7$ | $256$-bit | Bitcoin, Ethereum | GLV endomorphism speedup, transparent constants |
| **BLS12-381** | Pairing-friendly | $381$-bit | Ethereum 2.0, zk-SNARKs | $48$-byte signature aggregation |

## Formal Definitions and Main Results

<div class="textbook-statement" markdown="1">

**Ethereum `ecrecover`:** Reconstructing $R = (r, y_R)$ from $(r, s, v)$ recovers the signer's public key $Q = r^{-1}([s]R - [z]G)$ without transmitting $Q$ in the transaction.

</div>

<div class="textbook-statement" markdown="1">

**Hybrid Key Exchange (`X25519MLKEM768`):** Derives $K = \mathsf{KDF}(ss_{\text{X25519}} \parallel ss_{\text{MLKEM}})$ so security holds as long as *either* ECDLP or MLWE remains unbroken.

</div>

## Worked Examples and Computation

<div class="textbook-example" markdown="1">

**Example 1.** Verify `ecrecover`: since $sk \equiv z + rd \pmod n$, $[s]R - [z]G = [sk - z]G = [rd]G$, so multiplying by $r^{-1} \bmod n$ returns $Q = [d]G$.

</div>

## Applications

Passkeys (FIDO2/WebAuthn) rely on hardware-backed P-256, Signal's X3DH uses X25519, and browsers now negotiate `X25519MLKEM768` by default in TLS 1.3.

## Exercises and Extensions

### Tier 1: Computational

Check why $r^{-1}([s]R - [z]G) = [d]G$ when $R = [k]G$ and $s = k^{-1}(z + rd) \bmod n$.

<details markdown="1">
<summary>Answer</summary>

$[s]R - [z]G = [sk - z]G = [rd]G$, and $r^{-1}[rd]G = [d]G$.

</details>

### Tier 2: Conceptual

Why is NIST P-256 more common in WebAuthn/Passkeys than `secp256k1` or `Ed25519`?

<details markdown="1">
<summary>Answer</summary>

FIPS-certified TPMs and Secure Enclaves have long provided dedicated hardware support for P-256.

</details>

### Tier 3: Analytical & Proofs

Why does `KDF(ss_X25519 || ss_MLKEM)` remain pseudorandom if either primitive stays secure?

<details markdown="1">
<summary>Answer</summary>

In the Random Oracle Model, high min-entropy in either input ensures pseudorandomness of the combined KDF output.

</details>

### Tier 4: Comparative & Critical Thinking

Why did Bitcoin Taproot (BIP-340) adopt Schnorr signatures on `secp256k1` alongside legacy ECDSA?

<details markdown="1">
<summary>Answer</summary>

Linearity of Schnorr signatures enables multi-party key/signature aggregation (MuSig2) and removes malleability.

</details>

### Tier 5: Exploratory

Inspect a live TLS 1.3 connection in browser DevTools to see whether `X25519` or `X25519MLKEM768` was negotiated.

**Additional Practice.** Run `python3 labs/chapter11/test_lab11.py`.

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- Production ECC spans X25519, Ed25519, P-256, `secp256k1`, and BLS12-381.
- Hybrid post-quantum key exchange (`X25519 + ML-KEM-768`) protects against both classical and future quantum adversaries.

</div>

## References

- RFC 8446 (TLS 1.3), BIP-340, NIST SP 800-186.
