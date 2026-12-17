---
layout: post
title: "Chapter Interactive Library"
chapter: '12'
order: 8
lang: en
categories:
- chapter12
excerpt: "Chapter 12 interactive lab: Fiat–Shamir Schnorr signatures with key extraction on repeated r, and post-quantum Winternitz OTS (WOTS) hash-based signatures."
---

This page gathers the interactive browser simulations and Python labs for Chapter 12. Everything runs locally in your browser.

## Schnorr Signatures (Fiat–Shamir) & Winternitz OTS

**Tab 1** signs and verifies **Schnorr signatures** ($e = H(r \parallel y \parallel m)$) and demonstrates Special Soundness key extraction when $r$ repeats.

**Tab 2** runs **Winternitz OTS ($w = 16$, SHA-256)** in Web Crypto: inspect the base-16 digits and checksum chains, verify valid messages, and watch tampered messages fail.

{% include interactive-frame.html path="interactives/chapter12/signatures_pki_lab.html" title="Interactive Lab: Schnorr Signatures & WOTS" description="Explore Fiat–Shamir Schnorr signatures and post-quantum Winternitz OTS in your browser." height="660px" %}

## Python Practice Labs (`labs/chapter12/`)

- `labs/chapter12/lab12_schnorr.py`: `schnorr_keygen`, `schnorr_sign`, `schnorr_verify`, `schnorr_batch_verify`, `extract_key_from_reused_k`.
- `labs/chapter12/lab12_hash_sigs.py`: `lamport_keygen/sign/verify` and `wots_keygen/sign/verify`.
- `labs/chapter12/test_lab12.py`: automated test suite for Chapter 12.
