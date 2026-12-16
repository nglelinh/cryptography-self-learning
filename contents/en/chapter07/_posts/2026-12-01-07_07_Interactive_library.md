---
layout: post
title: "Interactive Library (Chapter 07)"
chapter: '07'
order: 7
lang: en
categories:
- chapter07
excerpt: "Interactive visualizer for the SHA-256 avalanche effect, birthday collision probability, and O(log N) domain-separated Merkle inclusion proofs."
---

This page collects the interactive visualizer and companion Python labs for Chapter 07.

## SHA-256 Avalanche, Birthday Bound, and Merkle Tree Lab

The interactive includes two tabs:

1. **SHA-256 Avalanche & Birthday Bound:** Modify a single character between two inputs to measure exact bit-level Hamming distance across 256 SHA-256 bits, and explore how collision probability spikes around $q \approx 2^{n/2}$.
2. **Merkle Tree & Inclusion Proof:** Edit the 4 leaves, pick a target leaf to inspect its $O(\log N)$ sibling proof path (highlighted in yellow), and test tampering to watch verification fail immediately.

{% include interactive-frame.html src="interactives/chapter07/hash_mac_merkle_lab.html" height="580" title="Hash Functions, Birthday & Merkle Tree Lab" %}

## Questions to Explore

1. In Tab 1, change a single character between `Input A` and `Input B` (e.g., `$100` to `$101`): roughly what percentage of the 256 bits flip?
2. In the Birthday estimator with $n = 64$ bits, compare $\log_2(q) = 28$, $32$, and $34$: how steeply does collision probability climb around $n/2 = 32$?
3. In Tab 2, when proving `Leaf 2`, which nodes appear as siblings in the inclusion proof, and why are leaves `L0` and `L1` not needed individually?

## Companion Python Labs

- `labs/chapter07/lab07_sha256_length_ext.py`: Pure-Python SHA-256 compression and length-extension attack against naive `SHA256(key || msg)`.
- `labs/chapter07/lab07_hmac_hkdf.py`: RFC 2104 HMAC-SHA256 and RFC 5869 HKDF-SHA256 from scratch.
- `labs/chapter07/lab07_merkle_tree.py`: Domain-separated (`0x00`/`0x01`) Merkle tree and inclusion proofs.
- `labs/chapter07/test_lab07.py`: Automated verification suite matching RFC 4231 and RFC 5869 test vectors.
