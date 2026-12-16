---
layout: post
title: "Chapter Interactive Library"
chapter: '10'
order: 8
lang: en
categories:
- chapter10
excerpt: "Chapter 10 interactive lab: CRT-RSA, textbook RSA multiplicative malleability, Wiener's continued-fraction attack, and Håstad's e=3 broadcast attack."
---

This page gathers the interactive browser simulations and Python labs for Chapter 10. Everything runs locally in your browser.

## CRT-RSA, Malleability, Wiener & Håstad Attacks

**Tab 1** computes RSA keys, steps through **CRT-RSA** decryption ($d_p, d_q, q_{\mathrm{inv}}, m_p, m_q, h$), and demonstrates textbook RSA's **multiplicative malleability** $c_1 \cdot c_2 \equiv (m_1 m_2)^e \pmod n$.

**Tab 2** runs **Wiener's small-$d$ continued-fraction attack** on $(n, e)$ and **Håstad's $e=3$ broadcast attack** via CRT and exact integer cube root extraction.

{% include interactive-frame.html path="interactives/chapter10/rsa_oaep_attacks_lab.html" title="Interactive Lab: CRT-RSA, Malleability, Wiener & Håstad" description="Explore CRT-RSA, textbook RSA malleability, Wiener's attack, and Håstad's broadcast attack." height="700px" %}

## Python Practice Labs (`labs/chapter10/`)

- `labs/chapter10/lab10_rsa_oaep.py`: `crt_rsa_decrypt`, `mgf1_sha256`, `oaep_encode`, `oaep_decode`, `rsa_oaep_encrypt`, `rsa_oaep_decrypt`.
- `labs/chapter10/lab10_rsa_attacks.py`: `pollard_rho_factor`, `hastad_broadcast_attack`, `wiener_attack`.
- `labs/chapter10/test_lab10.py`: automated test suite for Chapter 10.
