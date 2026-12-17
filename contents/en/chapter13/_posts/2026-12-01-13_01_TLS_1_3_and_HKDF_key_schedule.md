---
layout: post
title: "TLS 1.3: 1-RTT Handshake and HKDF Key Schedule"
chapter: '13'
order: 1
lang: en
categories:
- chapter13
excerpt: "TLS 1.3 (RFC 8446) 1-RTT handshake, removal of legacy ciphers and static RSA, and the three-stage HKDF key schedule bound to the handshake transcript."
---

<div class="textbook-objectives" markdown="1">

**Learning Objectives.** After this lesson, you will be able to:

- trace the **1-RTT TLS 1.3 handshake** from `ClientHello` to application data;
- describe the three stages of the **HKDF key schedule** (`Early`, `Handshake`, `Master`);
- explain why TLS 1.3 encrypts server certificates and binds keys to the transcript hash.

</div>

## Opening Problem

TLS 1.2 required 2-RTT handshakes, exposed certificates in plaintext, and retained brittle legacy ciphers. **TLS 1.3 (RFC 8446)** cuts latency to **1-RTT** while dramatically tightening security.

**Question:** How does TLS 1.3 eliminate a full round trip while binding every handshake message into the session keys?

## Intuition and Exploration

The client includes an ephemeral `key_share` (e.g., X25519) directly inside `ClientHello`. Upon receiving it, the server derives the shared secret immediately and encrypts `EncryptedExtensions`, `Certificate`, `CertificateVerify`, and `Finished` under handshake traffic keys. All secrets pass through a 3-stage **HKDF** schedule incorporating `Hash(transcript)`.

## Formal Definitions and Main Results

<div class="textbook-statement" markdown="1">

**TLS 1.3 Key Schedule:**
- `Early = HKDF-Extract(0, PSK)`
- `Handshake = HKDF-Extract(Derive(Early, "derived"), DHE)`
- `Master = HKDF-Extract(Derive(Handshake, "derived"), 0)`

Per-direction AEAD `key` and `iv` are expanded from traffic secrets via `HKDF-Expand-Label`.

</div>

## Worked Examples and Computation

<div class="textbook-example" markdown="1">

**Example 1.** Tampering with a single bit in `ClientHello` causes client and server to compute different `transcript_hash` values, yielding mismatched handshake keys and immediate `Finished` MAC failure.

</div>

## Applications

TLS 1.3 underpins modern HTTPS (HTTP/2, HTTP/3), APIs, DoH, and email transport, removing CBC, RC4, SHA-1, static RSA, and TLS compression.

## Exercises and Extensions

### Tier 1: Computational

In `TLS_AES_128_GCM_SHA256`, what are the lengths of the AEAD `key` and `iv`?

<details markdown="1">
<summary>Answer</summary>

`key` is $16$ bytes ($128$ bits) and `iv` is $12$ bytes ($96$ bits).

</details>

### Tier 2: Conceptual

Why does TLS 1.3 encrypt the server `Certificate` message?

<details markdown="1">
<summary>Answer</summary>

Because handshake keys are already established after `ServerHello`, protecting certificate identities from passive eavesdroppers.

</details>

### Tier 3: Analytical & Proofs

Why are both `CertificateVerify` and `Finished` necessary?

<details markdown="1">
<summary>Answer</summary>

`CertificateVerify` proves ownership of the certificate's private key, while `Finished` confirms both peers share the same ephemeral DHE secret and transcript.

</details>

### Tier 4: Comparative & Critical Thinking

What happens if the client's `key_share` guesses X25519 but the server only supports P-256?

<details markdown="1">
<summary>Answer</summary>

The server responds with `HelloRetryRequest`, adding one extra round trip (total 2-RTT).

</details>

### Tier 5: Exploratory

Run `test_tls13_key_schedule()` in `labs/chapter13/test_lab13.py` and test transcript sensitivity in Tab 1 of Lesson 8's interactive lab.

**Additional Practice.** Inspect a live TLS 1.3 handshake via `openssl s_client -connect cloudflare.com:443 -tls1_3`.

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- TLS 1.3 achieves 1-RTT by sending `key_share` in `ClientHello`.
- The 3-stage HKDF schedule binds traffic keys to the full handshake transcript.

</div>

## References

- E. Rescorla, RFC 8446 (TLS 1.3), 2018.
