---
layout: post
title: "Chapter Interactive Library"
chapter: '14'
order: 8
lang: en
categories:
- chapter14
excerpt: "Interactive labs for Chapter 14: Shamir (t, n) secret sharing over GF(97), Paillier additive homomorphic encryption, and Pedersen commitments."
---

This page collects the browser-based interactive labs and Python exercises for Chapter 14. Everything runs locally in your browser without sending data externally.

## Shamir Secret Sharing, Paillier HE & Pedersen Commitment

**Tab 1** generates a random degree-$(t-1)$ polynomial over $\mathbb{F}_{97}$, creates $n$ shares, and lets you select any subset to test **Lagrange interpolation at $x = 0$**.

**Tab 2** demonstrates **Paillier** additive homomorphism and scalar multiplication alongside **Pedersen commitment** binding verification.

{% include interactive-frame.html path="interactives/chapter14/advanced_crypto_lab.html" title="Interactive: Shamir Secret Sharing, Paillier & Pedersen" description="Experiment with Shamir secret sharing, Lagrange interpolation, Paillier homomorphic addition, and Pedersen commitments in the browser." height="720px" %}

## Python Labs (`labs/chapter14/`)

- `labs/chapter14/lab14_shamir_pedersen.py`: implements `split_secret`, `lagrange_coeff`, `reconstruct_secret`, `pedersen_commit`, `pedersen_verify`, `sigma_prove_dlog`, `sigma_verify_dlog`, `sigma_extract_witness`.
- `labs/chapter14/lab14_paillier_ot.py`: implements `paillier_keygen`, `paillier_encrypt`, `paillier_decrypt`, `paillier_add_ciphertexts`, `paillier_mul_plaintext`, `simple_dh_ot_demo`.
- `labs/chapter14/test_lab14.py`: automated test suite covering all Chapter 14 implementations.
