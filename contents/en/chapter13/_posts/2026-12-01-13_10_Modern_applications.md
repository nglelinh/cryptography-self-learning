---
layout: post
title: "Modern Applications: QUIC/HTTP/3, MLS, and Hybrid PQC Protocols"
chapter: '13'
order: 10
lang: en
categories:
- chapter13
excerpt: "Next-generation secure protocols: QUIC/HTTP/3 integrating TLS 1.3 over UDP, MLS (RFC 9420) TreeKEM for O(log N) group messaging, and hybrid post-quantum deployments."
---

<div class="textbook-objectives" markdown="1">

**Learning Objectives.** After this lesson, you will be able to:

- explain how **QUIC / HTTP/3** embeds TLS 1.3 over UDP with Connection Migration;
- describe **MLS (RFC 9420)** and how **TreeKEM** achieves $O(\log N)$ group key updates;
- summarize production **Hybrid Post-Quantum** deployments in TLS 1.3, SSH, and Signal.

</div>

## Opening Problem

Modern secure protocols tackle three new scaling frontiers: mobile-friendly encrypted transport (**QUIC/HTTP/3**), massive end-to-end encrypted groups (**MLS**), and post-quantum transition (**Hybrid PQC**).

**Question:** How do next-generation protocols generalize TLS 1.3 and Double Ratchet ideas?

## Intuition and Exploration

1. **QUIC / HTTP/3 (RFC 9000/9001):** Embeds TLS 1.3 directly over UDP, encrypts packet headers, eliminates TCP head-of-line blocking, and supports IP-independent **Connection IDs**.
2. **MLS (RFC 9420):** Arranges $N$ group members in a binary **Ratchet Tree (TreeKEM)** so adding/removing a member updates only $\log_2 N$ nodes.
3. **Hybrid PQC:** `X25519MLKEM768` in TLS 1.3, `mlkem768x25519` in OpenSSH, and `PQXDH` in Signal.

## Formal Definitions and Main Results

<div class="textbook-statement" markdown="1">

| Protocol | Group Update Cost | Key Feature |
| :--- | :--- | :--- |
| Pairwise Double Ratchet | $O(N)$ | Best for 1-to-1 chats |
| **MLS TreeKEM (RFC 9420)** | **$O(\log N)$** | Scales to $50,000+$ members |

</div>

## Worked Examples and Computation

<div class="textbook-example" markdown="1">

**Example 1.** Removing one member from an MLS group of $N = 2^{16} = 65,536$ members requires encrypting to at most $\log_2(65536) = 16$ copath nodes—over $4,000\times$ cheaper than pairwise rekeying.

</div>

## Applications

QUIC powers a large share of web traffic; MLS underpins enterprise E2EE (Webex, Wire, Google Messages RCS interoperability).

## Exercises and Extensions

### Tier 1: Computational

In an MLS group of $N = 1024$ members, how many copath nodes must an update path encrypt to at most?

<details markdown="1">
<summary>Answer</summary>

$\log_2(1024) = 10$ nodes.

</details>

### Tier 2: Conceptual

Why does switching from Wi-Fi to 5G not break a QUIC connection?

<details markdown="1">
<summary>Answer</summary>

QUIC identifies sessions by a **Connection ID** rather than the `(IP, port)` 4-tuple.

</details>

### Tier 3: Analytical & Proofs

Why does `X25519MLKEM768` enlarge `ClientHello` by roughly $1.2$ KB?

<details markdown="1">
<summary>Answer</summary>

The ML-KEM-768 public key alone is $1,184$ bytes plus $32$ bytes for X25519.

</details>

### Tier 4: Comparative & Critical Thinking

Why doesn't TLS 1.3 perform a Signal-style DH ratchet on every single HTTP request?

<details markdown="1">
<summary>Answer</summary>

HTTPS sessions are short-lived and latency-sensitive, whereas chat sessions span months on endpoints prone to transient compromise.

</details>

### Tier 5: Exploratory

Read about **ECH (Encrypted Client Hello)** encrypting SNI inside TLS 1.3.

**Additional Practice.** Run `python3 labs/chapter13/test_lab13.py`.

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- QUIC/HTTP/3 embeds TLS 1.3 over UDP with Connection Migration.
- MLS (RFC 9420) achieves $O(\log N)$ group E2EE updates via TreeKEM.
- TLS 1.3, SSH, and Signal are transitioning to hybrid post-quantum key agreement.

</div>

## References

- RFC 9000 / 9001 (QUIC), RFC 9420 (MLS).
