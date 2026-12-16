---
layout: post
title: "Interactive Library (Chapter 06)"
chapter: '06'
order: 7
lang: en
categories:
- chapter06
excerpt: "Visual simulator comparing ECB pattern leakage against CBC/CTR, CTR nonce reuse, and CBC Padding Oracle attacks versus AEAD tag verification."
---

This page collects the interactive visualizer and companion Python labs for Chapter 06.

## ECB vs CBC vs CTR and Padding Oracle vs AEAD Lab

The interactive includes two tabs:

1. **ECB vs CBC vs CTR (Pattern Leak):** See directly how ECB preserves a 16$\times$16 block silhouette, how CBC and CTR hide it, and what happens when CTR reuses a nonce across two images.
2. **Padding Oracle vs AEAD:** Edit byte $C_0[15]$ of an unauthenticated CBC ciphertext, observe the server's PKCS#7 padding oracle, and click **Auto-Crack Last Byte** to recover the secret plaintext byte; then switch to AEAD to watch tampering fail before decryption.

{% include interactive-frame.html src="interactives/chapter06/modes_aead_lab.html" height="580" title="Modes of Operation & AEAD Lab" %}

## Questions to Explore

1. In Tab 1, switch from `ECB` to `CTR Nonce Reuse`: why does reusing a CTR nonce expose the XOR overlay of both images?
2. In Tab 2 under `Unauthenticated CBC`, click **Auto-Crack Last Byte**. Which `delta` forces the last byte of `P'1` to `0x01`, and how does that reveal `P1[15]`?
3. Switch to `AEAD_ETM` with any nonzero `delta`: why are zero bytes of `P'1` ever decrypted?

## Companion Python Labs

- `labs/chapter06/lab06_modes_ecb_cbc_ctr.py`: PKCS#7, ECB, CBC, and CTR built on AES-128.
- `labs/chapter06/lab06_padding_oracle.py`: Full multi-block CBC Padding Oracle attack using a 1-bit oracle.
- `labs/chapter06/lab06_gcm_ghash.py`: $\mathrm{GF}(2^{128})$ multiplication, GHASH, and AES-128-GCM.
- `labs/chapter06/test_lab06.py`: Automated verification suite matching NIST SP 800-38D test vectors.
