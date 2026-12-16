---
layout: post
title: "Chapter Interactive Library"
chapter: '08'
order: 8
lang: en
categories:
- chapter08
excerpt: "Self-contained interactive lab for Chapter 08: step-by-step Extended Euclid, binary Square-and-Multiply trace, CRT solver, Miller–Rabin, and Legendre square roots."
---

This page collects the interactive tools for Chapter 08. All calculations run locally in your browser using exact BigInt arithmetic.

## Modular Arithmetic: Euclid, CRT & Miller–Rabin

**Tab 1** computes $\gcd(a, m)$, Bézout coefficients, modular inverses $a^{-1} \bmod m$, and a bit-by-bit trace of Square-and-Multiply exponentiation.

**Tab 2** solves 3-modulus CRT systems, runs Miller–Rabin primality testing (catching Carmichael numbers like $561$), and computes Legendre symbols and square roots modulo $p$.

{% include interactive-frame.html path="interactives/chapter08/number_theory_lab.html" title="Interactive Lab: Extended Euclid, Fast Exponentiation, CRT, and Miller–Rabin" description="Practice Extended Euclid, bit-level fast exponentiation, CRT solving, and Miller–Rabin testing." height="680px" %}

## Questions to Explore

1. In Tab 1, enter `a = 17, m = 3120`: what is `17⁻¹ mod 3120`? What happens if you change `a = 15, m = 3120`?
2. In Tab 2, enter `n = 561` (the smallest Carmichael number): which base witness $a$ catches `561` as composite? Then try `n = 1000000007` and `a = 2` to compute the square root modulo $10^9 + 7$.

<details markdown="1">
<summary>Hints</summary>

1. `17⁻¹ mod 3120 = 2753`. For `a = 15`, $\gcd(15, 3120) = 15 \ne 1$, so no inverse exists.
2. Base `a = 2` immediately proves `561` composite. For `n = 1000000007` ($n \equiv 3 \pmod 4$) and `a = 2`, $\left(\frac{2}{10^9+7}\right) = +1$ and its square root is computed directly via $2^{(n+1)/4} \bmod n$.

</details>

## Companion Python Labs

- `labs/chapter08/lab08_euclid_crt.py`: `egcd`, `modinv`, `modexp`, and `crt`.
- `labs/chapter08/lab08_primality_qr.py`: `is_probable_prime` (Miller–Rabin), `legendre_symbol`, `jacobi_symbol`, and `tonelli_shanks`.
- `labs/chapter08/test_lab08.py`: automated Chapter 08 verification (`python3 labs/chapter08/test_lab08.py`).
