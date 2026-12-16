---
layout: post
title: "CTR Mode and Parallelism"
chapter: '06'
order: 3
lang: en
categories:
- chapter06
excerpt: "Counter mode turns a block cipher into a fully parallel, random-access stream cipher requiring no padding, no inverse cipher, and only a unique nonce."
---

<div class="textbook-objectives" markdown="1">

**Learning Objectives.** After this lesson, you will be able to:

- state the standard CTR equations (96-bit nonce + 32-bit counter) and explain its four engineering advantages over CBC;
- prove CTR's IND-CPA security via the PRP/PRF switching lemma;
- explain why CTR needs only **nonce uniqueness** (not unpredictability) and what breaks when a nonce repeats.

</div>

## Opening Problem

CBC mode achieves IND-CPA security, yet suffers three engineering bottlenecks at gigabit speeds: encryption cannot parallelize across blocks, PKCS#7 padding expands data, and random-access decryption at byte offset 1,000,000 is awkward.

**Question:** How can we turn a block cipher like AES into a **fully parallel, random-access** stream cipher that needs no $D_k$ hardware and still enjoys a tight IND-CPA proof?

## Intuition and Exploration

Instead of chaining ciphertexts, **Counter (CTR) mode** pairs a unique per-message **nonce** $N$ with an incrementing block index $i = 0, 1, 2, \dots$, encrypts each counter block $(N \parallel i)$ with $E_k$ to produce keystream $z_i = E_k(N \parallel i)$, and XORs it with the plaintext: $c_i = m_i \oplus z_i$.

Because the counter blocks $(N \parallel 0), (N \parallel 1), \dots$ are independent of the plaintext and of each other, CPUs can pipeline **every block in parallel** with AES-NI/AVX-512, truncate the final block without PKCS#7 padding, and seek directly to any offset in a multi-gigabyte file.

## Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">
**Definition 1 (Standard 96/32-bit CTR Mode).** Let $E_k : \{0,1\}^{128} \to \{0,1\}^{128}$ be a block cipher and split plaintext $m$ into $\ell$ blocks $m_0, \dots, m_{\ell-1}$ (the last block may be shorter than 16 bytes). Pick a unique **nonce** $N \in \{0,1\}^{96}$ for the message, and for $i = 0, \dots, \ell - 1$:

$$
z_i = E_k(N \parallel \langle i \rangle_{32}), \qquad c_i = m_i \oplus z_i\big[0 : \lvert m_i \rvert\big] .
$$

The ciphertext is $(N, c_0, \dots, c_{\ell-1})$. Decryption executes the **exact same operation** $m_i = c_i \oplus z_i[0 : \lvert c_i \rvert]$, never needing $D_k$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1 (IND-CPA Security of CTR).** If $E_k$ is a $(t, \varepsilon)$-secure PRP on $\{0,1\}^n$ and no counter block $(N \parallel i)$ ever repeats across $q$ queries totaling $Q \le q\ell$ blocks, then CTR mode is IND-CPA secure with advantage:

$$
\mathsf{Adv}^{\mathrm{CPA}}_{\mathrm{CTR}}(\mathcal{A}) \le \varepsilon + \frac{Q^2}{2^{n+1}} .
$$
</div>

<div class="textbook-proof" markdown="1">
**Proof Sketch.** Replace the PRP $E_k$ with a truly random function $f : \{0,1\}^n \to \{0,1\}^n$ via the PRP/PRF switching lemma (Lesson 03.03), incurring distinguishing loss at most $\varepsilon + Q^2 / 2^{n+1}$. Because every counter block $(N \parallel i)$ is distinct, the outputs $f(N \parallel i)$ are independent uniform random strings—making the ciphertext distribution identical to a **One-Time Pad** with adversary advantage $0$.
</div>

## Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (Random-Access Seek & 64 GiB Counter Limit).**
1. With a 96-bit nonce and 32-bit counter (as in AES-GCM), at most $2^{32}$ blocks can be encrypted under one nonce—roughly $2^{32} \times 16\text{ bytes} = 64\,\mathrm{GiB}$. Exceeding this wraps the counter to $0$ and **reuses keystream**.
2. To read byte $10{,}000$ of an AES-CTR encrypted video: since $10{,}000 = 625 \times 16$, simply set the counter to $625$, compute **one** AES call on $(N \parallel 625)$, and XOR immediately without touching the first 625 blocks.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (Why CTR Forbids Nonce Reuse).** Encrypting two plaintexts $m^{(1)}$ and $m^{(2)}$ under the same $(k, N)$ allows an eavesdropper to compute:

$$
c^{(1)} \oplus c^{(2)} = (m^{(1)} \oplus z) \oplus (m^{(2)} \oplus z) = m^{(1)} \oplus m^{(2)},
$$

repeating the two-time pad disaster of Lessons 02.03 and 04.05.
</div>

## Applications

- **Engine of Modern AEAD:** CTR mode is the encryption core inside **AES-GCM** (TLS 1.3, QUIC, IPsec) and **AES-CCM** (WPA2/WPA3, Bluetooth LE).
- **Hardware Throughput:** On modern x86-64 CPUs with pipelined **AES-NI** instructions (4–8 blocks in flight simultaneously), AES-CTR achieves **10–20 GB/s** per core—many times faster than serial CBC.

## Exercises and Extensions

### Tier 1: Computational

**Exercise 1.** A $1{,}000$-byte file is encrypted with AES-128-CTR and a 12-byte nonce prepended. (a) How many `AES_Encrypt` calls are required? (b) What is the total ciphertext length in bytes?

<details markdown="1">
<summary>Solution</summary>

(a) $\lceil 1000 / 16 \rceil = 63$ calls (the last block uses only $1000 - 62 \times 16 = 8$ keystream bytes). (b) With no padding, total length is $12 + 1000 = 1{,}012$ bytes.

</details>

### Tier 2: Conceptual

**Exercise 2.** Why must CBC's IV be **unpredictable** (uniform random), whereas CTR's nonce/counter can be a **public deterministic counter** $0, 1, 2, \dots$?

<details markdown="1">
<summary>Solution</summary>

In CBC, the adversary's plaintext $m$ is XORed with $\mathrm{IV}$ *before* $E_k$, allowing a known IV to be canceled. In CTR, $m$ is XORed *after* $E_k$ ($c = m \oplus E_k(\text{ctr})$), so the adversary cannot manipulate $E_k$'s input; as long as $(N \parallel i)$ never repeats, the PRP output stays pseudorandom even if $(N \parallel i)$ is public and predictable.

</details>

### Tier 3: Analytical & Proofs

**Exercise 3.** Suppose a system uses AES-CTR with a **fresh random 96-bit nonce** per packet under a single key. Using the birthday bound, estimate the number of packets $q$ at which nonce-collision probability reaches $2^{-32}$.

<details markdown="1">
<summary>Solution</summary>

Over $2^{96}$ nonces, collision probability is $\approx q^2 / 2^{97}$. Setting $q^2 / 2^{97} \le 2^{-32}$ yields $q^2 \le 2^{65}$, or $q \approx 2^{32.5} \approx 6 \times 10^9$ packets. This is why NIST SP 800-38D caps random 96-bit IVs at $2^{32}$ invocations or recommends deterministic counters.

</details>

### Tier 4: Comparative & Critical Thinking

**Exercise 4.** Compare CTR against CBC across four criteria: (a) encryption parallelism; (b) padding requirement; (c) need for inverse cipher $D_k$; (d) resistance to targeted bit-flipping without a MAC.

<details markdown="1">
<summary>Solution</summary>

(a) CTR parallelizes both ways; CBC only parallelizes decryption. (b) CTR needs no padding; CBC requires PKCS#7. (c) CTR needs only $E_k$; CBC needs both $E_k$ and $D_k$. (d) **Neither provides integrity**: CTR even allows pinpoint bit-flipping ($c_i \oplus \Delta \Rightarrow m_i \oplus \Delta$), so both must be paired with a MAC / AEAD.

</details>

### Tier 5: Exploratory

**Exercise 5.** Explore why **XChaCha20** (192-bit nonce) and **AES-GCM-SIV** extend nonce size or derive synthetic nonces from plaintexts to eliminate birthday-collision hazards in distributed multi-server deployments.

**Additional Practice.**

**Exercise 6.** Use `aes128_ctr_crypt` in `labs/chapter06/lab06_modes_ecb_cbc_ctr.py` to verify that decrypting only bytes `32:48` directly with `init_counter=2` recovers `msg[32:48]` without touching the first 32 bytes.

<details markdown="1">
<summary>Solution</summary>

`aes128_ctr_crypt(key, nonce, ct[32:48], init_counter=2)` returns `msg[32:48]` directly.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- CTR mode encrypts unique counter blocks $(N \parallel i)$ to produce a keystream, offering full parallelism, random-access seek, no padding, and no need for $D_k$.
- CTR achieves IND-CPA security whenever every $(N \parallel i)$ is unique—counters may be public and sequential.
- Nonces must never repeat under the same key, and CTR must always be paired with authentication (AEAD) to prevent bit-flipping.

</div>

## References

- NIST SP 800-38A. *Recommendation for Block Cipher Modes of Operation*, 2001.
- M. Bellare, A. Desai, E. Jokipii, P. Rogaway. "A Concrete Security Treatment of Symmetric Encryption", *FOCS 1997*.
- J. Katz, Y. Lindell. *Introduction to Modern Cryptography*, 3rd ed., CRC Press, 2020, Chapter 3.
