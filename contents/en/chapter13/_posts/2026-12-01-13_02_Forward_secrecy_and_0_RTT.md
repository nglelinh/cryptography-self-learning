---
layout: post
title: "Forward Secrecy and 0-RTT Early Data Risks"
chapter: '13'
order: 2
lang: en
categories:
- chapter13
excerpt: "How ephemeral ECDHE guarantees Forward Secrecy (PFS) in TLS 1.3, how PSK-based 0-RTT works, and why 0-RTT early data is vulnerable to replay attacks."
---

<div class="textbook-objectives" markdown="1">

**Learning Objectives.** After this lesson, you will be able to:

- define **Forward Secrecy (PFS)** and explain why ephemeral ECDHE achieves it;
- trace **0-RTT early data** using Pre-Shared Keys (PSK);
- explain why 0-RTT is **not replay-safe** and how `425 Too Early` mitigates it.

</div>

## Opening Problem

Attackers can record encrypted traffic today and steal a server's long-term key years later. **Forward Secrecy** keeps past traffic permanently unreadable—whereas **0-RTT** trades anti-replay guarantees for zero round-trip latency.

**Question:** What protects past sessions after a long-term key compromise, and why can 0-RTT data be replayed?

## Intuition and Exploration

In TLS 1.3, long-term certificate keys only **sign** `CertificateVerify`; session keys derive from ephemeral ECDHE shares wiped right after the session. In **0-RTT**, clients send encrypted HTTP requests alongside `ClientHello` using a cached **PSK** before receiving any fresh server nonce—allowing an attacker to capture and replay the entire flight!

## Formal Definitions and Main Results

<div class="textbook-statement" markdown="1">

| Property | 1-RTT Handshake | 0-RTT Early Data (PSK) |
| :--- | :--- | :--- |
| Latency | $1$ RTT | $0$ RTT |
| Forward Secrecy | Yes (ephemeral ECDHE) | Only with rapid ticket rotation |
| Anti-Replay | Yes (fresh server share) | **No** (application must enforce idempotency) |

</div>

## Worked Examples and Computation

<div class="textbook-example" markdown="1">

**Example 1.** Idempotent `GET /style.css` is safe over 0-RTT, whereas `POST /transfer` must be rejected with HTTP **`425 Too Early`** (RFC 8470) until 1-RTT completes.

</div>

## Applications

CDNs mitigate 0-RTT replays with single-use tickets, ticket-age checks, and local strike registers, while rejecting non-idempotent early requests.

## Exercises and Extensions

### Tier 1: Computational

If an attacker steals a TLS 1.3 server's long-term RSA-$2048$ signing key, how many past ECDHE sessions can they decrypt?

<details markdown="1">
<summary>Answer</summary>

Zero—the RSA key is only used for signing, not key transport.

</details>

### Tier 2: Conceptual

Why can't pure client-side cryptography prevent 0-RTT replays?

<details markdown="1">
<summary>Answer</summary>

The server has not contributed any fresh randomness before the 0-RTT flight arrives.

</details>

### Tier 3: Analytical & Proofs

Why do globally distributed anycast servers struggle to maintain a single exact strike register for 0-RTT?

<details markdown="1">
<summary>Answer</summary>

An attacker can replay the same 0-RTT packet to two distant PoPs simultaneously before global state replication completes.

</details>

### Tier 4: Comparative & Critical Thinking

Compare `psk_ke` vs. `psk_dhe_ke` session resumption modes in TLS 1.3.

<details markdown="1">
<summary>Answer</summary>

`psk_dhe_ke` mixes a fresh ECDHE exchange into the resumed handshake, preserving Forward Secrecy even if the server's ticket encryption key leaks.

</details>

### Tier 5: Exploratory

Read RFC 8470 on `Early-Data: 1` and HTTP `425 Too Early`.

**Additional Practice.** Review STEKey rotation best practices for Nginx / Caddy / HAProxy.

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- Ephemeral ECDHE guarantees Forward Secrecy in TLS 1.3.
- 0-RTT removes latency via PSK early data but lacks anti-replay protection.

</div>

## References

- RFC 8446 (TLS 1.3) & RFC 8470.
