---
layout: post
title: "Chapter Interactive Library"
chapter: '09'
order: 8
lang: en
categories:
- chapter09
excerpt: "Self-contained interactive lab for Chapter 09: simulate Diffie–Hellman key exchange, toggle Mallory's MITM attack, and solve discrete logarithms with Baby-Step Giant-Step."
---

This page collects the interactive tools for Chapter 09. All code runs locally in your browser.

## Diffie–Hellman, MITM & Baby-Step Giant-Step

**Tab 1** simulates Diffie–Hellman between Alice and Bob; switch the channel mode to **Mallory MITM** to see how an active attacker splits the session into $K_{AM}$ and $K_{MB}$.

**Tab 2** runs **Baby-Step Giant-Step** for $g^x \equiv h \pmod p$, displaying the table size $m = \lceil\sqrt{p-1}\rceil$ and the exact matching $(i, j)$ indices.

{% include interactive-frame.html path="interactives/chapter09/dlog_dh_lab.html" title="Interactive Lab: Diffie–Hellman, MITM, and Baby-Step Giant-Step" description="Practice DH key exchange, simulate MITM attacks, and solve DLP via BSGS." height="660px" %}

## Questions to Explore

1. In Tab 1 ($p = 2039, g = 4, a = 317, b = 642$), when switching to MITM, what keys do Alice and Bob derive, and why don't they notice Mallory?
2. In Tab 2 ($p = 2039, g = 4, h = 1823$), how many baby steps are stored and what value of $x$ is found?

<details markdown="1">
<summary>Hints</summary>

1. Direct channel yields $K = 191$ for both. Under MITM, Alice gets $K_{AM} = 123$ and Bob gets $K_{MB} = 99$—neither notices because $A$ and $B$ are unauthenticated.
2. BSGS stores $\lceil\sqrt{2038}\rceil = 46$ baby steps and recovers $x = 731$ ($4^{731} \bmod 2039 = 1823$).

</details>

## Companion Python Labs

- `labs/chapter09/lab09_dh_elgamal.py`: Diffie–Hellman key exchange and ElGamal encryption/decryption.
- `labs/chapter09/lab09_dlp_attacks.py`: `baby_step_giant_step`, `pollard_rho_dlog`, and `pohlig_hellman_prime_powers`.
- `labs/chapter09/test_lab09.py`: automated Chapter 09 tests (`python3 labs/chapter09/test_lab09.py`).
