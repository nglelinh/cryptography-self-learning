---
layout: post
title: "Chapter Interactive Library"
chapter: '15'
order: 8
lang: en
categories:
- chapter15
excerpt: "Interactive labs for Chapter 15: Regev LWE bit encryption with noise thresholds, 2D LLL basis reduction, and Grover security estimates."
---

This page collects the browser-based interactive labs and Python exercises for Chapter 15. Everything runs locally in your browser without sending data externally.

## Regev LWE, 2D LLL Reduction & Grover Impact

**Tab 1** simulates **Regev LWE** 1-bit encryption over $\mathbb{Z}_{97}$: raise $e_0 + e_2$ past $q/4 \approx 24$ to observe decryption failure firsthand.

**Tab 2** steps through **2D Gauss–Lagrange / LLL basis reduction** (preserving the lattice determinant) alongside an interactive **Grover** symmetric-key estimator.

{% include interactive-frame.html path="interactives/chapter15/pqc_lab.html" title="Interactive: LWE, 2D LLL Reduction & Grover" description="Experiment with Regev LWE noise limits, 2D LLL lattice reduction, and Grover impact on AES." height="700px" %}

## Python Labs (`labs/chapter15/`)

- `labs/chapter15/lab15_lwe_lll.py`: implements `lwe_keygen`, `lwe_encrypt_bit`, `lwe_decrypt_bit`, `lll_2d`, `vec_norm_sq`, `lattice_det_2d`.
- `labs/chapter15/lab15_pqc_bb84.py`: implements `poly_mul_negacyclic`, `compress`, `decompress`, `simulate_bb84`.
- `labs/chapter15/test_lab15.py`: automated test suite for all Chapter 15 implementations.
