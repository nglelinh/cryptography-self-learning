---
layout: post
title: "Side-Channel Attacks: Timing and Cache"
chapter: '05'
order: 7
lang: en
categories:
- chapter05
excerpt: "Even a mathematically unbroken cipher like AES leaks its key through CPU cache-timing attacks on T-table implementations; constant-time programming rules, bit-slicing, and hardware AES-NI."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson, you will be able to:

- distinguish black-box mathematical cryptanalysis from **side-channel attacks** measuring timing, cache state, power, or emanations;
- explain how **cache-timing attacks** (Bernstein 2005; Osvik–Shamir–Tromer 2006) recover keys from T-table AES implementations;
- state the three rules of **constant-time programming**: no secret-dependent branches, no secret-dependent memory indexing, and no variable-latency instructions on secrets;
- explain the two primary defenses for AES: **bit-slicing** and hardware **AES-NI** instructions.

</div>

## Opening Problem

Suppose AES-128 is mathematically unbreakable: no differential or linear trail defeats 10 rounds. Yet in 2005, Daniel J. Bernstein recovered the full AES-128 key from a remote OpenSSL network server purely by measuring its **response times** — without ever reading server memory!

**Question:** How can a seemingly harmless table lookup `T0[p_0 ^ k_0]` leak secret AES key bytes through a CPU's cache?

## Intuition and Exploration

To accelerate pure-software AES, classic implementations merge `SubBytes`, `ShiftRows`, and `MixColumns` into four 1 KiB lookup tables (**T-tables**, 256 four-byte entries each). In Round 1, the CPU performs memory loads:

$$T_0\big[p_0 \oplus k_0\big], \quad T_1\big[p_1 \oplus k_1\big], \dots$$

The CPU's L1 cache is partitioned into 64-byte **cache lines** (16 entries of $T_0$ per line). Accessing `T0[idx]` loads the line indexed by `idx >> 4` (the upper 4 bits of $p_0 \oplus k_0$) into L1 (~4 cycles on a cache hit vs. ~40–200 cycles on a miss). A co-resident attacker (Prime+Probe, Flush+Reload) or remote timing observer measures latency correlations across $p_0$ values, exposing the upper bits of $k_0$ and, via Round 2, the full key.

## Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">
**Definition 1 (Side-Channel Attack).** A side-channel attack extracts secret keys from physical or microarchitectural leakage emitted during execution (timing, CPU cache state, power consumption / DPA, acoustic or electromagnetic emanations) rather than breaking the cipher's abstract mathematics.
</div>

<div class="textbook-statement" markdown="1">
**Three golden rules of constant-time cryptography:**

1. **No secret-dependent control flow (`if`, `while`).**
2. **No secret-dependent memory indexing (`T[secret]`).**
3. **No variable-latency instructions on secrets** (such as integer division on some CPUs), and always compare MAC tags in constant time (accumulating XOR differences rather than returning early).
</div>

## Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (Constant-time vs. early-exit comparison).** If a server checks a 16-byte MAC tag with a loop returning immediately on the first mismatch (`a[i] != b[i]`), execution time scales with the number of matching prefix bytes. Instead of $256^{16} = 2^{128}$ guesses, an attacker recovers the tag byte by byte in $256 \times 16 = 4096$ trials.

A constant-time check (as in Python's `hmac.compare_digest`):

```python
def constant_time_eq(a: bytes, b: bytes) -> bool:
    if len(a) != len(b):
        return False
    diff = 0
    for x, y in zip(a, b):
        diff |= (x ^ y)
    return diff == 0
```

Every equal-length pair executes all 16 XOR and OR operations identically.
</div>

## Applications

- **Bit-slicing (Käsper–Schwabe 2009):** computes the AES S-box using pure Boolean gates (AND/XOR/NOT) across 128/256-bit SIMD registers — **zero table lookups**, immune to cache-timing.
- **Hardware AES-NI (Intel/AMD) and ARMv8 Crypto:** executes each AES round in a single constant-time silicon instruction (`AESENC`), removing T-tables completely.
- **Multi-tenant clouds:** cross-VM Prime+Probe and Flush+Reload attacks on shared L3 caches prompted OpenSSL, BoringSSL, and libsodium to retire T-table AES as default.

## Exercises and Extensions

### Tier 1: Computational

**Exercise 1.** A 256-byte S-box table spans 64-byte cache lines. How many cache lines does it occupy, and how many bits of key byte $k$ leak when an attacker learns which cache line `SBOX[p ^ k]` accessed?

<details markdown="1">
<summary>Answer</summary>

$256 / 64 = 4$ cache lines. Learning 1 of 4 lines reveals $\log_2 4 = 2$ high bits of $p \oplus k$ (and hence of $k$).

</details>

### Tier 2: Conceptual

**Exercise 2.** Why is **ChaCha20** (Chapter 04) naturally immune to cache-timing attacks without dedicated hardware instructions like AES-NI?

<details markdown="1">
<summary>Answer</summary>

ChaCha20 uses only register-based ARX operations (32-bit add, XOR, constant-distance rotate) with zero secret-dependent memory lookups.

</details>

### Tier 3: Analytical & Proofs

**Exercise 3.** In Example 1, explain why even a $5$-nanosecond per-byte timing gap buried under $500$-nanosecond network jitter still leaks the MAC tag if the attacker can repeat queries.

<details markdown="1">
<summary>Answer</summary>

Averaging $N$ independent noisy measurements shrinks the standard error of the mean by $1/\sqrt{N}$. With $N \approx 10^5$ trials, the noise standard error drops to $\approx 1.6\text{ ns} < 5\text{ ns}$, exposing the true byte cleanly.

</details>

### Tier 4: Comparative & Critical Thinking

**Exercise 4.** Optimizing compilers (GCC/Clang `-O2`) sometimes rewrite branchless C bit-tricks back into conditional branches, silently breaking constant-time guarantees. Name two engineering practices used to verify constant-time behavior.

<details markdown="1">
<summary>Answer</summary>

Inspect the compiled assembly (checking for secret-dependent `jz/jnz` branches), rely on vetted constant-time library primitives (`CRYPTO_memcmp`, `sodium_memcmp`), and run statistical timing verification tools such as `dudect` (Welch's $t$-test).

</details>

### Tier 5: Exploratory

**Exercise 5.** Study **Differential Power Analysis (DPA — Kocher, Jaffe, Jun 1999)** on smart cards and how Boolean **masking** ($x = x_1 \oplus x_2$) protects hardware circuits against power side channels.

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- Mathematical security is insufficient: T-table AES implementations leak keys through CPU cache timing.
- Cryptographic code must be **constant-time**: no secret-dependent branches or memory lookups.
- Practical AES defenses are hardware **AES-NI** instructions and **bit-sliced** implementations.

</div>

## References

- D. J. Bernstein. "Cache-timing attacks on AES", 2005.
- D. A. Osvik, A. Shamir, E. Tromer. "Cache Attacks and Countermeasures: The Case of AES". *CT-RSA 2006*, LNCS 3860, Springer, 2006.
- P. Kocher, J. Jaffe, B. Jun. "Differential Power Analysis". *CRYPTO 1999*, LNCS 1666, Springer, 1999.
