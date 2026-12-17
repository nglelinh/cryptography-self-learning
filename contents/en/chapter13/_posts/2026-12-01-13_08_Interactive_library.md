---
layout: post
title: "Chapter Interactive Library"
chapter: '13'
order: 8
lang: en
categories:
- chapter13
excerpt: "Chapter 13 interactive lab: run the 3-stage TLS 1.3 HKDF key schedule and step through Signal's Double Ratchet in the browser."
---

This page gathers the interactive browser simulations and Python labs for Chapter 13. Everything runs locally in your browser.

## TLS 1.3 Key Schedule & Signal Double Ratchet

**Tab 1** computes the 3-stage **TLS 1.3 HKDF key schedule** using Web Crypto HMAC-SHA256. Change a single character in the handshake transcript to watch traffic secrets diverge.

**Tab 2** steps through Signal's **Double Ratchet**: advance the symmetric KDF chain per message, then trigger a **DH Ratchet** step to see both `RK` and `CK` refresh (PCS).

{% include interactive-frame.html path="interactives/chapter13/protocols_lab.html" title="Interactive Lab: TLS 1.3 Key Schedule & Signal Double Ratchet" description="Explore TLS 1.3 HKDF derivation and Signal's Double Ratchet." height="660px" %}

## Python Practice Labs (`labs/chapter13/`)

- `labs/chapter13/lab13_tls13_kdf.py`: `hkdf_extract`, `hkdf_expand_label`, `derive_secret`, `tls13_key_schedule`.
- `labs/chapter13/lab13_double_ratchet.py`: `kdf_rk`, `kdf_ck`, `RatchetParty`.
- `labs/chapter13/test_lab13.py`: automated test suite for Chapter 13.
