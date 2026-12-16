---
layout: post
title: "Chapter Interactive Library"
chapter: '11'
order: 8
lang: en
categories:
- chapter11
excerpt: "Chapter 11 interactive lab: enumerate E(F_p) points, verify Hasse's bound, simulate ECDH, and reproduce the PS3 repeated-nonce ECDSA key recovery."
---

This page gathers the interactive browser simulations and Python labs for Chapter 11. Everything runs locally in your browser.

## E(F_p) Points, ECDH & PS3 ECDSA Nonce Reuse

**Tab 1** enumerates points on $E(\mathbb{F}_p)$, verifies **Hasse's bound**, and simulates **ECDH**.

**Tab 2** reproduces the **PS3 ECDSA attack**: signing two messages with the same nonce $k$ yields $r_1 = r_2$ and recovers both $k$ and $d$.

{% include interactive-frame.html path="interactives/chapter11/ecc_lab.html" title="Interactive Lab: Elliptic Curves, ECDH & PS3 ECDSA Attack" description="Explore E(F_p), Hasse's theorem, ECDH, and ECDSA repeated-nonce key recovery." height="680px" %}

## Python Practice Labs (`labs/chapter11/`)

- `labs/chapter11/lab11_ecc_core.py`: `is_on_curve`, `point_add`, `scalar_mult`, `montgomery_ladder_x`.
- `labs/chapter11/lab11_ecdsa_eddsa.py`: `ecdsa_sign`, `ecdsa_verify`, `recover_key_from_reused_nonce`, `edwards_add`, `edwards_scalar_mult`.
- `labs/chapter11/test_lab11.py`: automated test suite for Chapter 11.
