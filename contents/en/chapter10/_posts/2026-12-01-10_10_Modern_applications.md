---
layout: post
title: "Modern Applications: X.509/CA, SSH, JWT, and RSA-KEM"
chapter: '10'
order: 10
lang: en
categories:
- chapter10
excerpt: "RSA in modern infrastructure: X.509 Certificate Authorities, OpenSSH, JWT (RS256/PS256), and padding-free RSA-KEM hybrid encryption."
---

<div class="textbook-objectives" markdown="1">

**Learning Objectives.** After this lesson, you will be able to:

- explain RSA's role in **X.509 / Certificate Authority (CA)** hierarchies;
- distinguish RSA usage in **OpenSSH**, **JWT (`RS256` vs `PS256`)**, and hybrid encryption;
- describe **RSA-KEM (RFC 5990)** and why hashing a random $r$ eliminates padding oracles.

</div>

## Opening Problem

Although Ed25519 and ECDSA offer smaller keys and faster signing, RSA still anchors billions of X.509 Root CAs, OpenSSH servers, and OIDC/JWT identity providers—chiefly because verification with $e = 65537$ is blazingly fast. Yet modern best practices use RSA very differently than in the 1990s.

**Question:** Where does RSA fit in modern cryptography, and how does **RSA-KEM** simplify RSA encryption?

## Intuition and Exploration

1. **X.509 / CA:** Root and intermediate CAs rely on RSA-$2048$/$4096$ so clients verify chains in microseconds.
2. **JWT (`RS256`/`PS256`) & OpenSSH:** Identity providers sign tokens with RSA and publish JWKS; OpenSSH replaced SHA-1 `ssh-rsa` with `rsa-sha2-256`/`512`.
3. **RSA-KEM:** Pick random $r \in \{0,\dots,n-1\}$, send $c = r^e \bmod n$, and derive $K = \mathsf{KDF}(r)$ for AEAD (AES-GCM). With no padding format to validate, padding oracles vanish.

## Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">

**Definition 1 (RSA-KEM — RFC 5990).**
- **$\mathsf{Encaps}(n, e)$:** Sample $r \xleftarrow{\$} \{0, \dots, n-1\}$, output $c = r^e \bmod n$ and $K = \mathsf{KDF}(r)$.
- **$\mathsf{Decaps}(sk, c)$:** Compute $r = c^d \bmod n$ (via CRT-RSA) and output $K = \mathsf{KDF}(r)$.

</div>

<div class="textbook-theorem" markdown="1">

**Theorem 1 (IND-CCA2 Security of RSA-KEM).** In the Random Oracle Model, under the RSA assumption, RSA-KEM paired with an AEAD cipher is tightly IND-CCA2 secure.

</div>

## Worked Examples and Computation

<div class="textbook-example" markdown="1">

**Example 1 (Hybrid RSA-KEM + AES-256-GCM).** Alice samples $r$, sends $c_{\text{kem}} = r^e \bmod n$, derives $K = \mathsf{HKDF\text{-}SHA256}(r)$, and encrypts the payload with AES-256-GCM. Bob recovers $r$ via CRT-RSA, derives $K$, and verifies the GCM tag.

</div>

## Applications

| System | Role of RSA | Recommended Standard |
| :--- | :--- | :--- |
| **X.509 / Web PKI** | CA certificate signing | RSA-$2048$/$4096$, SHA-256/384, PSS preferred |
| **OAuth 2.0 / JWT** | Asymmetric token signing | `PS256` (RSA-PSS + SHA-256) with JWKS rotation |
| **OpenSSH** | Host & user authentication | `rsa-sha2-256` / `rsa-sha2-512` |
| **Hybrid Encryption** | Symmetric key encapsulation | RSA-KEM or RSA-OAEP-256 + AES-GCM |

## Exercises and Extensions

### Tier 1: Computational

How many $2048$-bit modular multiplications does verifying an RSA-$2048$ signature with $e = 65537$ require?

<details markdown="1">
<summary>Answer</summary>

$16$ squarings plus $1$ multiplication = **$17$ modular multiplications**.

</details>

### Tier 2: Conceptual

Why is RSA-KEM immune to Bleichenbacher- and Manger-style padding oracles?

<details markdown="1">
<summary>Answer</summary>

There is no padding format check: every $c$ maps through $\mathsf{KDF}(r)$ to a key $K$, and AEAD tag verification rejects tampered payloads atomically.

</details>

### Tier 3: Analytical & Proofs

What goes wrong if a developer skips $\mathsf{KDF}(r)$ and uses the low $256$ bits of $r$ directly as an AES key?

<details markdown="1">
<summary>Answer</summary>

Multiplying $c$ by $2^e \bmod n$ shifts $r \mapsto 2r \bmod n$, creating related-key leakage. Hashing via $\mathsf{KDF}$ destroys this algebraic relation.

</details>

### Tier 4: Comparative & Critical Thinking

For a greenfield API authentication service in 2026, compare RSA-$2048$ (`PS256`) vs. Ed25519 (`EdDSA`).

<details markdown="1">
<summary>Answer</summary>

Ed25519 offers $32$-byte public keys, $64$-byte signatures, and much faster signing; RSA-$2048$ only leads in verification speed and legacy HSM compatibility.

</details>

### Tier 5: Exploratory

Research hybrid post-quantum certificates and key exchange (e.g., X25519 + ML-KEM) to mitigate "Harvest Now, Decrypt Later" threats.

**Additional Practice.** Implement `rsa_kem_encaps(n, e)` and `rsa_kem_decaps(n, d, c)` in Python using `hashlib.sha256`.

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- RSA remains widely deployed in X.509 CAs, JWT (`RS256`/`PS256`), and OpenSSH (`rsa-sha2-256/512`).
- RSA-KEM simplifies hybrid encryption by hashing a random $r$ via $\mathsf{KDF}(r)$ for tight IND-CCA2 security.
- Greenfield systems favor Ed25519/ECDSA today while preparing for post-quantum standards.

</div>

## References

- RFC 5990, *Use of the RSA-KEM Key Transport Algorithm in CMS*.
- RFC 7518, *JSON Web Algorithms (JWA)*.
- D. Boneh, V. Shoup, *A Graduate Course in Applied Cryptography*, Chapters 10 & 11.
