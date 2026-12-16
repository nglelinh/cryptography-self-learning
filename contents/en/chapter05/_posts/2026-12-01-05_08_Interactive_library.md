---
layout: post
title: "Interactive Library"
chapter: '05'
order: 8
lang: en
categories:
- chapter05
excerpt: "Self-contained interactives for Chapter 05: GF(2^8) finite-field arithmetic, AES S-box construction, and round-by-round 4×4 state inspection for FIPS 197 AES-128."
---

This page collects the interactive tools for Chapter 05. Everything runs locally in your browser without sending data externally.

## GF(2^8) Arithmetic and Round-by-Round AES-128

**Tab 1** computes addition, multiplication modulo $x^8 + x^4 + x^3 + x + 1$, inversion $a^{-1} = a^{254}$, and the AES S-box for any hex byte.

**Tab 2** runs full FIPS 197 AES-128: enter any 16-byte key and plaintext and drag the slider from round 0 to round 10 to inspect the $4 \times 4$ state matrix after each round.

{% include interactive-frame.html path="interactives/chapter05/aes_gf256_lab.html" title="Interactive: GF(2^8) Arithmetic and Round-by-Round AES-128" description="Explore GF(2^8) multiplication/inversion and watch the AES-128 state evolve across 10 rounds." height="680px" %}

<div class="textbook-example" markdown="1">
**Quick verification checkpoints (FIPS 197).**

| Computation | Input | Official result |
|---|---|---|
| $$\mathrm{GF}(2^8)$$ product | `a = 57`, `b = 83` | `0xc1` |
| Inverse & S-box | `a = 53` | `a⁻¹ = 0xca`, `S-box(53) = 0xed` |
| AES-128 Appendix B (round 10) | `key = 2b7e...4f3c`, `pt = 3243...0734` | `3925841d02dc09fbdc118597196a0b32` |
</div>

## Exploration Questions

1. In Tab 1, enter `a = 00`. What are `a⁻¹` and `S-box(00)`, and why is `S-box(00) != 00`?
2. In Tab 2, change the last hex digit of the plaintext from `4` to `5` (flipping 1 bit). How many of the 16 state bytes differ after Round 1 and after Round 2?

<details markdown="1">
<summary>Hints</summary>

1. `0⁻¹` is mapped to `00`, but the affine transformation plus `0x63` gives `S-box(00) = 0x63`, eliminating the $0 \mapsto 0$ fixed point.
2. After Round 1, 4 bytes in one column differ (`MixColumns`); by Round 2, `ShiftRows` spreads them across all 4 columns and `MixColumns` diffuses the change to all 16 bytes.

</details>

## Companion Python Labs

- `labs/chapter05/lab05_gf256.py`: $\mathrm{GF}(2^8)$ arithmetic, `xtime`, inversion, and AES S-box generation.
- `labs/chapter05/lab05_aes_from_scratch.py`: full from-scratch AES-128 encryption and decryption verified against FIPS 197 Appendices B and C.1.
- `labs/chapter05/lab05_diff_toy.py`: $16 \times 16$ DDT computation and toy differential last-round key recovery.
- `labs/chapter05/test_lab05.py`: automated Chapter 05 test suite (`pytest labs -q`).
