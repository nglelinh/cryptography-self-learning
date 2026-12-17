---
layout: post
title: "SSH Architecture: KEX, Host Keys, and Authentication"
chapter: '13'
order: 5
lang: en
categories:
- chapter13
excerpt: "The three layers of SSHv2 (Transport, User Auth, Connection), TOFU trust with known_hosts vs. OpenSSH CA certificates, and the Terrapin (2023) prefix truncation attack."
---

<div class="textbook-objectives" markdown="1">

**Learning Objectives.** After this lesson, you will be able to:

- describe the 3 layers of **SSHv2** (Transport, User Auth, Connection);
- contrast **TOFU (`known_hosts`)** with Web PKI and **OpenSSH CA** certificates;
- explain how **Strict KEX** mitigates the **Terrapin (2023)** attack.

</div>

## Opening Problem

When you connect to a server over SSH for the first time, you trust its host fingerprint (`known_hosts`). **SSHv2** runs three layered protocols over a single TCP connection to authenticate servers, authenticate users, and multiplex shells and port forwards.

**Question:** Why does SSH use TOFU instead of X.509 CAs, and how did Terrapin exploit SSH's handshake boundary?

## Intuition and Exploration

1. **Transport (RFC 4253):** Negotiates ciphers, runs ECDHE/hybrid PQC KEX, authenticates the server Host Key, and establishes the encrypted channel.
2. **User Auth (RFC 4252):** Client proves identity by signing `session_id` with its private key (`Ed25519`).
3. **Connection (RFC 4254):** Multiplexes interactive shells, SFTP, and port forwards inside the tunnel.

## Formal Definitions and Main Results

<div class="textbook-statement" markdown="1">

**TOFU vs. Web PKI:** SSH pins host fingerprints on first connection (`~/.ssh/known_hosts`) or delegates trust to an **OpenSSH CA** issuing short-lived SSH certificates.

</div>

## Worked Examples and Computation

<div class="textbook-example" markdown="1">

**Example 1 (Terrapin — CVE-2023-48795).** Injecting an unencrypted `SSH_MSG_IGNORE` packet right before `NEWKEYS` shifts `seq_nr` by $1$, causing the peer to drop the first post-handshake `EXT_INFO` message. **Strict KEX** resets `seq_nr = 0` at `NEWKEYS` and forbids extraneous packets during KEX.

</div>

## Applications

Best practices in 2026: Ed25519 user keys, disabled password auth, **Strict KEX** (OpenSSH $\ge 9.6$), hybrid PQC KEX, and short-lived OpenSSH CA certificates.

## Exercises and Extensions

### Tier 1: Computational

Why must SSH `publickey` authentication sign the handshake `session_id`?

<details markdown="1">
<summary>Answer</summary>

To bind the user authentication signature to the exact encrypted session, preventing replay across connections.

</details>

### Tier 2: Conceptual

What is the main weakness of TOFU compared to Web PKI?

<details markdown="1">
<summary>Answer</summary>

Vulnerability to an active MITM attack during the very first connection if the user blindly accepts the fingerprint.

</details>

### Tier 3: Analytical & Proofs

How does Strict KEX defeat Terrapin?

<details markdown="1">
<summary>Answer</summary>

By forbidding unexpected packets during KEX and resetting sequence numbers to zero upon `NEWKEYS`.

</details>

### Tier 4: Comparative & Critical Thinking

Why are short-lived OpenSSH CA certificates superior to distributing static `authorized_keys` across $500$ servers?

<details markdown="1">
<summary>Answer</summary>

Servers trust a single CA key; certificates expire automatically after hours with no per-server key cleanup needed.

</details>

### Tier 5: Exploratory

List supported SSH algorithms locally using `ssh -Q kex` and `ssh -Q cipher`.

**Additional Practice.** Review why `ssh -A` (agent forwarding) is risky on untrusted bastion hosts.

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- SSHv2 separates Transport, User Auth, and Connection multiplexing.
- Strict KEX defends against Terrapin sequence-number manipulation.

</div>

## References

- RFC 4251–4254 (SSHv2).
- F. Bäumer et al., *Terrapin Attack*, USENIX Security 2024.
