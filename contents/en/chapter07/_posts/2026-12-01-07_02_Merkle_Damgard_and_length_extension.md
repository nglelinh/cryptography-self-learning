---
layout: post
title: "Merkle–Damgård Construction, SHA-256, and Length Extension"
chapter: '07'
order: 2
lang: en
categories:
- chapter07
excerpt: "Turning a fixed compression function into an arbitrary-length hash via Merkle–Damgård, collision-resistance preservation, and the length-extension attack breaking H(k || m)."
---

<div class="textbook-objectives" markdown="1">

**Learning Objectives.** After this lesson, you will be able to:

- describe the iterative Merkle–Damgård construction and SHA-256 length-padding rule (MD strengthening);
- state the Merkle–Damgård theorem: if the compression function $h$ is collision-resistant, then the hash $H$ is collision-resistant;
- execute a **Length Extension Attack** to forge a naive $\mathsf{SHA256}(k \parallel m)$ MAC without knowing $k$.

</div>

## Opening Problem

Every compression function inside SHA-256 takes exactly two fixed inputs: the current 256-bit chaining state and a single 512-bit message block. To hash multi-gigabyte files, SHA-256 uses the **Merkle–Damgård** architecture: processing 512-bit blocks sequentially and outputting the final 256-bit internal state directly as the digest! Yet this very decision—exposing the full internal state—creates a classic vulnerability whenever engineers roll a home-brewed MAC as `SHA256(key || message)`.

**Question:** Why does Merkle–Damgård preserve collision resistance from the compression function to arbitrary-length inputs, yet allow `SHA256(key || message)` to be forged immediately via a **length-extension attack**?

## Intuition and Exploration

Because the digest $t = \mathsf{SHA256}(k \parallel m)$ *is* the **entire internal state** of SHA-256 right after hashing $(k \parallel m \parallel \mathrm{pad})$, an attacker simply loads $t$ as the new `IV` into the SHA-256 compression function and continues hashing an appended suffix $m'$ (needing only to guess `len(k)` to compute the intermediate `pad` block)! The resulting output matches $\mathsf{SHA256}(k \parallel m \parallel \mathrm{pad} \parallel m')$ bit-for-bit without knowing a single bit of the secret key $k$!

## Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">
**Definition 1 (Merkle–Damgård Transform).** Let $h : \{0,1\}^n \times \{0,1\}^b \to \{0,1\}^n$ be a compression function (for SHA-256: $n = 256$, $b = 512$) with fixed initialization vector $\mathrm{IV} \in \{0,1\}^n$. Given message $m$:
1. Pad $m$ with a `1` bit, `0` bits, and the 64-bit length encoding $\langle \lvert m \rvert_{\text{bit}} \rangle_{64}$ at the end to form blocks $m_1, \dots, m_\ell \in \{0,1\}^b$ (**MD strengthening**).
2. Set $z_0 = \mathrm{IV}$ and compute $z_i = h(z_{i-1}, m_i)$ for $i = 1, \dots, \ell$.
3. Output $H(m) = z_\ell$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Merkle–Damgård 1989).** If the compression function $h$ is collision-resistant, then the hash function $H$ built via the Merkle–Damgård transform (with length padding in the final block) is **collision-resistant** on arbitrary-length inputs.
</div>

<div class="textbook-proof" markdown="1">
**Proof Idea.** Suppose $m \ne m'$ satisfy $H(m) = H(m')$, so $z_\ell = z'_{\ell'}$. If $\lvert m \rvert \ne \lvert m' \rvert$, the length fields in $m_\ell$ and $m'_{\ell'}$ differ, giving $(z_{\ell-1}, m_\ell) \ne (z'_{\ell'-1}, m'_{\ell'})$ with identical output $h$—an immediate collision on $h$! If $\lvert m \rvert = \lvert m' \rvert$ ($\ell = \ell'$), walk backward from $\ell$ to $1$: the first index where $(z_{i-1}, m_i) \ne (z'_{i-1}, m'_i)$ while $z_i = z'_i$ yields a compression-function collision on $h$.
</div>

## Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (Forging `SHA256(key || "user=alice&role=user")` to `admin`).**
In `labs/chapter07/lab07_sha256_length_ext.py`, given a 19-byte secret key length (easily brute-forced in a few dozen tries) and `orig_tag = SHA256(key || "user=alice&role=user")`:
1. Compute the Merkle–Damgård padding for $19 + 20 = 39$ bytes: one `0x80` byte, $56 - 40 = 16$ `0x00` bytes, and the 8-byte bit length $312 = \text{0x138}$, forming a 25-byte `glue` (rounding up to 64 bytes).
2. Load `orig_tag` as `init_state` into `sha256_compress`, set `prior_len = 64`, and hash `b"&role=admin"`.
3. The output `forged_tag` matches `SHA256(key || forged_msg)` 100%, where `forged_msg = b"user=alice&role=user" + glue + b"&role=admin"`!
</div>

## Applications

- **Real-World API Vulnerabilities (Flickr 2009, Vimeo):** Flickr once authenticated API parameters using `MD5(secret || sorted_params)`, allowing attackers to append administrative parameters to any signed request.
- **How to Prevent It:** Never use `H(key || msg)` with Merkle–Damgård hashes (MD5, SHA-1, SHA-256, SHA-512). Always use **HMAC** (Lesson 07.04) or an inherently extension-resistant hash such as **SHA-3 / BLAKE2 / BLAKE3** (Lesson 07.03).

## Exercises and Extensions

### Tier 1: Computational

**Exercise 1.** Compute the exact byte length of the `sha256_pad` suffix for a combined message $k \parallel m$ of length: (a) 55 bytes; (b) 56 bytes; (c) 64 bytes.

<details markdown="1">
<summary>Solution</summary>

SHA-256 pads up to $56 \pmod{64}$ before appending the 8-byte length: (a) $55 \to 56$: $1 + 8 = 9$ padding bytes (64 total); (b) $56$ must wrap to the next block ($120$): $1 + 63 + 8 = 72$ padding bytes (128 total); (c) $64 \to 120$: $1 + 55 + 8 = 64$ padding bytes (128 total).

</details>

### Tier 2: Conceptual

**Exercise 2.** If we switch the naive MAC to **key-at-the-end**: `SHA256(msg || key)` instead of `SHA256(key || msg)`, does the length-extension attack still work? If not, is `H(msg || key)` completely secure?

<details markdown="1">
<summary>Solution</summary>

`H(msg || key)` stops length extension (because `key` comes after `msg`, so the attacker does not know the state after `key`). However, `H(msg || key)` is **still not fully secure**: if an attacker finds any collision $H(m_1) = H(m_2)$ (even on equal-length inputs), then $H(m_1 \parallel k) = H(m_2 \parallel k)$ immediately—which is why standards mandate **HMAC** rather than `H(m || k)`.

</details>

### Tier 3: Analytical & Proofs

**Exercise 3.** Explain why appending the length block $\langle \lvert m \rvert \rangle_{64}$ (**MD strengthening**) is *essential* in the Merkle–Damgård theorem: give a simple counterexample showing that without the length field, a collision-resistant $h$ can yield a non-collision-resistant $H$.

<details markdown="1">
<summary>Solution</summary>

If padding only appends `100...0` without the length field, two distinct-length messages such as $m_1 = \text{"A"}$ and $m_2 = \text{"A"} \parallel \text{0x80} \parallel \text{0x00}$... (where $m_1$ ends before padding while $m_2$ already contains the exact padding bytes) produce **identical** padded byte strings, giving $H(m_1) = H(m_2)$ with zero collision in $h$.

</details>

### Tier 4: Comparative & Critical Thinking

**Exercise 4.** Compare two SHA-2 variants—**SHA-256** and **SHA-512/256** (the first 256 bits of SHA-512): why is **SHA-512/256** both faster than SHA-256 on 64-bit CPUs and **immune to length-extension attacks**?

<details markdown="1">
<summary>Solution</summary>

SHA-512 uses 64-bit operations, running roughly 1.5× faster on modern 64-bit CPUs. Crucially, SHA-512/256 outputs only **half** of its 512-bit internal state (hiding 256 bits), so an attacker cannot recover the full 512-bit state needed to mount a length-extension attack!

</details>

### Tier 5: Exploratory

**Exercise 5.** Look up the **Davies–Meyer** compression structure ($h(H_{i-1}, m_i) = E_{m_i}(H_{i-1}) \oplus H_{i-1}$) used inside SHA-256 (with the dedicated block cipher SHACAL-2) and explain how the feed-forward $\oplus H_{i-1}$ prevents inverting the compression function.

**Additional Practice.**

**Exercise 6.** Run `test_sha256_and_length_extension()` in `labs/chapter07/test_lab07.py` and change `secret_key` to a different length to verify that an attacker still forges the tag by looping over a few dozen candidate `key_len` values.

<details markdown="1">
<summary>Solution</summary>

Because `key_len` is typically 8–64 bytes, a simple loop over candidate lengths succeeds as soon as the server accepts `forged_tag`.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- The Merkle–Damgård transform (with MD strengthening) preserves collision resistance from a fixed compression function to arbitrary-length messages.
- Because it outputs the entire final internal state, plain Merkle–Damgård hashes (MD5, SHA-1, SHA-256, SHA-512) are vulnerable to **length-extension attacks**.
- Never use `SHA256(key || msg)` as a MAC; use **HMAC** or **SHA-3 / BLAKE2 / BLAKE3**.

</div>

## References

- R. Merkle. "One Way Hash Functions and DES", *CRYPTO 1989*; I. Damgård. "A Design Principle for Hash Functions", *CRYPTO 1989*.
- J. Katz, Y. Lindell. *Introduction to Modern Cryptography*, 3rd ed., CRC Press, 2020, Chapter 6.
- NIST FIPS 180-4. *Secure Hash Standard (SHS)*, 2015.
