---
layout: post
title: "X.509 Certificates and Public Key Infrastructure (PKI)"
chapter: '12'
order: 4
lang: en
categories:
- chapter12
excerpt: "Binding identities to public keys via X.509 v3 certificates, the 3-tier Root → Intermediate → Leaf trust hierarchy, SAN matching, and BasicConstraints."
---

<div class="textbook-objectives" markdown="1">

**Learning Objectives.** After this lesson, you will be able to:

- explain why **PKI** is required to bind domain names to public keys;
- identify core **X.509 v3** fields (`SAN`, `SPKI`, `Validity`, `BasicConstraints`, `EKU`);
- trace how browsers validate a 3-tier **certificate chain** against a local Trust Store.

</div>

## Opening Problem

Signatures verify that $sk$ signed $m$, but not *who owns $pk$*. Without PKI, an active MITM attacker can substitute their own keypair.

**Question:** How do X.509 certificates and CAs authenticate public keys across the Internet?

## Intuition and Exploration

A Certificate Authority (CA) signs a binding between a domain (`SAN`) and its public key (`SPKI`). To protect the offline **Root CA** stored in browser/OS **Trust Stores**, CAs delegate day-to-day issuance to **Intermediate CAs** (`CA=TRUE`), which sign **Leaf Certificates** (`CA=FALSE`).

## Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">

**Definition 1 (X.509 v3 Key Fields — RFC 5280).**
- **SAN (Subject Alternative Name):** Authoritative domain/IP list (wildcards match one label).
- **SPKI:** Algorithm and public key.
- **BasicConstraints:** `CA=TRUE/FALSE` and `pathLenConstraint`.
- **EKU:** Permitted uses (e.g., `serverAuth`).

</div>

## Worked Examples and Computation

<div class="textbook-example" markdown="1">

**Example 1.** Validating `https://example.com` checks: (1) `example.com` in Leaf `SAN`, `CA=FALSE`, within `Validity`; (2) Intermediate signature over Leaf; (3) Intermediate `CA=TRUE` signed by a Root CA present in the local Trust Store.

</div>

## Applications

X.509 PKI secures HTTPS (Web PKI), software code signing, IoT device identity, and service-to-service **mTLS** in Zero Trust architectures.

## Exercises and Extensions

### Tier 1: Computational

Does `SAN: DNS:*.shop.vn` match `api.shop.vn`? Does it match `a.b.shop.vn`?

<details markdown="1">
<summary>Answer</summary>

Yes for `api.shop.vn` (single label); no for `a.b.shop.vn` (two labels).

</details>

### Tier 2: Conceptual

Why do browsers reject a Root CA sent by the web server if it is not in the local Trust Store?

<details markdown="1">
<summary>Answer</summary>

Otherwise any MITM attacker could self-sign a fake Root CA and impersonate any domain.

</details>

### Tier 3: Analytical & Proofs

What happens if a TLS verifier forgets to check `BasicConstraints: CA=TRUE` on intermediate certificates?

<details markdown="1">
<summary>Answer</summary>

Any ordinary leaf certificate holder could sign fraudulent sub-certificates for any domain on the Internet.

</details>

### Tier 4: Comparative & Critical Thinking

Do DV, OV, and EV certificates provide different TLS encryption strength?

<details markdown="1">
<summary>Answer</summary>

No—the cryptographic handshake and symmetric cipher strength are identical; only the CA's identity-vetting process differs.

</details>

### Tier 5: Exploratory

Run `openssl s_client -connect example.com:443 -showcerts` to inspect a live certificate chain.

**Additional Practice.** Inspect your OS/browser Trust Store root certificates.

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- X.509 binds `SAN` identities to `SPKI` public keys via CA signatures.
- The 3-tier hierarchy (Root → Intermediate → Leaf) isolates offline root keys.
- Verifiers must check signatures, validity dates, `SAN`, and `BasicConstraints`.

</div>

## References

- RFC 5280, *Internet X.509 PKI Certificate and CRL Profile*.
- I. Ristić, *Bulletproof TLS and PKI*.
