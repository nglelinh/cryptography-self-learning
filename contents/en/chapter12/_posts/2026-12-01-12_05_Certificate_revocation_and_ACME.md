---
layout: post
title: "Certificate Revocation (CRL, OCSP) and Automated ACME"
chapter: '12'
order: 5
lang: en
categories:
- chapter12
excerpt: "Handling compromised keys via CRLs, OCSP, OCSP Stapling, browser CRLite Bloom-filter cascades, and automated short-lived certificates with ACME (Let's Encrypt)."
---

<div class="textbook-objectives" markdown="1">

**Learning Objectives.** After this lesson, you will be able to:

- compare **CRL**, live **OCSP**, **OCSP Stapling**, and **CRLite**;
- explain why live OCSP suffers from privacy leaks and soft-fail bypasses;
- describe **ACME (RFC 8555)** challenges (`HTTP-01`, `DNS-01`) and short-lived certificate automation.

</div>

## Opening Problem

When a server's private key leaks (e.g., Heartbleed in 2014), the CA's signature on the X.509 certificate remains mathematically valid until `notAfter`. How do browsers learn the certificate was **revoked**?

**Question:** Why did live revocation checks fail in practice, and how do OCSP Stapling, CRLite, and ACME fix the problem?

## Intuition and Exploration

1. **CRL:** Periodic CA revocation lists that bloat to tens of megabytes during mass incidents.
2. **Live OCSP:** Queries the CA in real time—leaking browsing history and collapsing under network-blocking **soft-fail** defaults.
3. **OCSP Stapling & CRLite:** The server staples a signed OCSP response to the TLS handshake, while CRLite compresses all Web PKI revocations into a $1$–$2$ MB **Bloom filter cascade** pushed to browsers.
4. **ACME (Let's Encrypt):** Automates $90$-day (and shorter) certificates via `HTTP-01` and `DNS-01` challenges.

## Formal Definitions and Main Results

<div class="textbook-statement" markdown="1">

| Mechanism | Privacy | MITM / Soft-fail resistance |
| :--- | :--- | :--- |
| **CRL** | Good | Moderate (large downloads) |
| **Live OCSP** | Poor (CA sees visits) | Poor (browsers soft-fail) |
| **OCSP Stapling** | Good | Strong with `Must-Staple` |
| **CRLite** | Excellent (local) | Excellent (0 ms local check) |

</div>

## Worked Examples and Computation

<div class="textbook-example" markdown="1">

**Example 1.** With a $90$-day ACME certificate renewed at $2/3$ lifetime, `certbot` renews automatically every $60$ days, leaving a $30$-day buffer for transient outages.

</div>

## Applications

Let's Encrypt + ACME pushed global HTTPS adoption past $95\%$ and powers automated rotation in Caddy, Traefik, and Kubernetes `cert-manager`.

## Exercises and Extensions

### Tier 1: Computational

If an ACME client renews at $2/3$ of a $90$-day lifetime, how often does renewal run?

<details markdown="1">
<summary>Answer</summary>

Every $60$ days.

</details>

### Tier 2: Conceptual

Why did major browsers largely abandon live OCSP queries for ordinary DV certificates?

<details markdown="1">
<summary>Answer</summary>

Live OCSP leaks user browsing history to CAs and fails open (soft-fail) when attackers block OCSP traffic.

</details>

### Tier 3: Analytical & Proofs

Why can `DNS-01` issue wildcard certificates (`*.example.com`) while `HTTP-01` cannot?

<details markdown="1">
<summary>Answer</summary>

`DNS-01` proves control over the domain's authoritative DNS zone (`_acme-challenge`), whereas `HTTP-01` only proves control of a single host's HTTP path.

</details>

### Tier 4: Comparative & Critical Thinking

Analyze the security/operations trade-off of shortening max TLS certificate lifetimes from $398$ days down to $47$ days by 2029.

<details markdown="1">
<summary>Answer</summary>

Shorter lifetimes shrink key-compromise exposure and reduce reliance on revocation, at the cost of requiring full ACME automation across all servers.

</details>

### Tier 5: Exploratory

Read about **CRLite**'s cascading Bloom filters achieving $0$ false positives/negatives in $\sim 2$ MB.

**Additional Practice.** Check OCSP stapling on a live server with `openssl s_client -connect cloudflare.com:443 -status`.

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- Live OCSP leaks privacy and suffers from soft-fail bypasses.
- OCSP Stapling and CRLite deliver private, fast revocation checking.
- ACME automates short-lived certificates without manual intervention.

</div>

## References

- RFC 6960, RFC 6066, RFC 8555 (ACME).
- J. Larisch et al., *CRLite*, IEEE S&P 2017.
