---
layout: post
title: "Interactive Library"
chapter: '04'
order: 6
lang: en
categories:
- chapter04
excerpt: "Self-contained interactives for Chapter 04: step through LFSRs over GF(2), recover polynomials via Berlekamp–Massey from 2L bits, and measure ChaCha20 quarter-round diffusion."
---

This page collects the interactive explorations for Chapter 04. Everything runs locally in your browser without sending any data externally.

## LFSR, Berlekamp–Massey, and ChaCha20 Quarter-Round

**Tab 1** lets you pick a connection polynomial over $\mathbb{F}_2$ (primitive or non-primitive), set the initial state, measure the true period, and watch Berlekamp–Massey recover the exact polynomial from the first $2L$ bits.

**Tab 2** implements the RFC 8439 Section 2.1.1 ChaCha20 quarter-round, allowing you to flip 1 bit in input word `a` and immediately count how many of the 128 output bits change (avalanche diffusion).

{% include interactive-frame.html path="interactives/chapter04/stream_cipher_lab.html" title="Interactive: LFSR, Berlekamp–Massey, and ChaCha20 Quarter-Round" description="Explore LFSR generation, Berlekamp–Massey polynomial recovery, and ChaCha20 diffusion." height="760px" %}

<div class="textbook-example" markdown="1">
**Quick verification checkpoints.**

| Experiment | Input | Expected result |
|---|---|---|
| Primitive LFSR $$1 + D^3 + D^4$$ | state `1001` | Period 15; BM from 8 bits recovers $$L = 4$$, 100% match |
| Non-primitive LFSR $$1 + D^2 + D^4$$ | state `1001` | Period shorter than 15 (only 6) |
| ChaCha20 Quarter-Round (RFC 8439) | `11111111, 01020304, 9b8d6f43, 01234567` | `ea2a92f4, cb1cf8ce, 4581472e, 5881c4bb` |
</div>

## Exploration Questions

1. When selecting the non-primitive polynomial $1 + D^2 + D^4$, what period appears and why is it smaller than $2^4 - 1 = 15$?
2. For the degree-5 polynomial $1 + D^2 + D^5$, how many initial bits does Berlekamp–Massey need to recover the polynomial and predict 100% of subsequent bits?
3. In Tab 2, click "Lật 1 bit của a" after running the RFC 8439 vector. How many of the 128 output bits flip after a single quarter-round? What flip rate is expected after all 20 rounds of ChaCha20?

<details markdown="1">
<summary>Hints</summary>

1. The period is 6 because $1 + D^2 + D^4 = (1 + D + D^2)^2$ is reducible over $\mathbb{F}_2$.
2. Exactly $2L = 10$ bits are needed to uniquely determine the degree-5 connection polynomial.
3. Dozens of bits already flip after 1 quarter-round; after 20 full rounds, diffusion approaches the ideal $50\%$ ($\approx 256/512$ bits flipped across the full block).

</details>

## Companion Python Labs

- `labs/chapter04/lab04_lfsr_bm.py`: LFSR generation over $\mathbb{F}_2$, period computation, and Berlekamp–Massey recovery.
- `labs/chapter04/lab04_rc4_bias.py`: RC4 implementation (verified against RFC 6229) and empirical Mantin–Shamir second-byte bias measurement.
- `labs/chapter04/lab04_chacha20.py`: RFC 8439 ChaCha20 (Quarter-Round, Block, Encrypt) and `crib_drag` helper.
- `labs/chapter04/test_lab04.py`: automated test suite covering all Chapter 04 vectors and experiments (`pytest labs -q`).
