---
layout: post
title: "Signal Protocol (Part 2): Double Ratchet & Post-Compromise Security"
chapter: '13'
order: 4
lang: en
categories:
- chapter13
excerpt: "How Signal's Double Ratchet pairs a symmetric-key KDF chain (Forward Secrecy) with a Diffie–Hellman ratchet (Post-Compromise Security) and handles out-of-order messages."
---

<div class="textbook-objectives" markdown="1">

**Learning Objectives.** After this lesson, you will be able to:

- distinguish the **Symmetric-Key Ratchet** from the **DH Ratchet**;
- explain **Post-Compromise Security (PCS)**—healing after key theft;
- describe how `MKSKIPPED` handles out-of-order messages safely.

</div>

## Opening Problem

Using a single static session key from X3DH exposes both past and future messages if a phone is compromised once. Signal's **Double Ratchet** protects both directions of time.

**Question:** How do two ratchets simultaneously achieve Forward Secrecy and Post-Compromise Security?

## Intuition and Exploration

1. **Symmetric-Key Ratchet:** Each message advances chain key `CK` one-way via HMAC to produce a per-message key `MK` and next `CK`, deleting old keys (Forward Secrecy).
2. **DH Ratchet:** Every turn-taking reply carries a fresh ephemeral X25519 public key mixed into root key `RK`, injecting fresh entropy that locks out passive attackers who previously stole state (PCS).

## Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">

**Definition 1 (Double Ratchet KDFs):**
- $\mathsf{KDF\_CK}(CK) \to (CK', MK)$ with `HMAC(CK, 0x02)` and `HMAC(CK, 0x01)`.
- $\mathsf{KDF\_RK}(RK, dh\_out) \to (RK', CK)$ via HKDF.

</div>

## Worked Examples and Computation

<div class="textbook-example" markdown="1">

**Example 1.** When message `#3` arrives before `#1` and `#2`, Bob advances the chain $3$ steps, caches `MK_1, MK_2` in `MKSKIPPED`, decrypts `#3`, and later consumes and deletes `MK_1, MK_2` as delayed packets arrive.

</div>

## Applications

The Double Ratchet secures billions of daily messages across Signal, WhatsApp, Messenger, Google Messages (RCS), and Matrix (Olm).

## Exercises and Extensions

### Tier 1: Computational

If Alice sends $5$ consecutive messages before Bob replies, how many times do the Symmetric and DH ratchets advance?

<details markdown="1">
<summary>Answer</summary>

Symmetric ratchet advances $5$ times; DH ratchet advances $0$ times until Bob replies.

</details>

### Tier 2: Conceptual

Why can't a Symmetric-Key Ratchet alone achieve Post-Compromise Security?

<details markdown="1">
<summary>Answer</summary>

Because advancing `CK` is deterministic—an attacker holding the current `CK` can compute all future message keys.

</details>

### Tier 3: Analytical & Proofs

Can a DH Ratchet heal against an *active* MITM attacker who already knows `RK` and keeps replacing DH keys?

<details markdown="1">
<summary>Answer</summary>

No—PCS guarantees healing against a *passive* eavesdropper after a one-time state compromise.

</details>

### Tier 4: Comparative & Critical Thinking

Why doesn't pairwise Double Ratchet scale efficiently to $10,000$-member group chats?

<details markdown="1">
<summary>Answer</summary>

Encrypting pairwise costs $O(N)$ per message; large groups use **MLS (RFC 9420)** TreeKEM for $O(\log N)$ updates.

</details>

### Tier 5: Exploratory

Step through Tab 2 of Lesson 8's interactive lab to see `CK` advance independently from `RK` during DH ratcheting.

**Additional Practice.** Run `test_double_ratchet_and_pcs()` in `labs/chapter13/test_lab13.py`.

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- Symmetric ratcheting provides Forward Secrecy; DH ratcheting provides Post-Compromise Security.
- Bounded `MKSKIPPED` caches decrypt delayed or out-of-order messages safely.

</div>

## References

- T. Perrin, M. Marlinspike, *The Double Ratchet Algorithm*, 2016.
