---
layout: post
title: "Modern applications: True entropy sources and key generation"
chapter: '02'
order: 8
lang: en
categories:
- chapter02
excerpt: "A key is only as secure as the entropy behind it: physical noise sources, the von Neumann extractor, min-entropy estimation and health tests from NIST SP 800-90B, and the Debian OpenSSL 2008 and shared-factor RSA 2012 incidents."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you should be able to:

- describe the path from a physical noise source to a key: raw source, conditioning, deterministic random bit generator;
- prove that the von Neumann extractor outputs uniform bits and compute its efficiency;
- estimate min-entropy with the most common value and compute the cutoffs of the two health tests in NIST SP 800-90B;
- explain real incidents caused by missing entropy.

</div>

## Opening Problem

Every cryptographic security proof begins with a deceptively casual line: *"Sample a uniform random key $k$."* Yet computers are deterministic machines—so where do truly random keys come from, and what fails when a booting device runs dry of entropy?

**Question:** How do we turn biased physical noise into cryptographically uniform bits (von Neumann extractor, min-entropy estimation, health tests), and what real-world disasters occurred when systems ran low on entropy?

## Intuition and Exploration

Physical noise (thermal resistor noise, ring-oscillator jitter, hardware interrupt timing) is genuinely unpredictable yet almost always *biased* and *correlated*. A hardware TRNG therefore uses a three-stage pipeline: raw noise harvesting $\to$ online health tests to catch hardware faults $\to$ randomness extraction/conditioning to compress min-entropy into uniform bits.

### From physical noise to keys

Lesson 02.01 showed that a 128-bit key has 128 bits of security only if chosen uniformly. Computers are deterministic, so randomness must come from the physical world:

- **thermal noise** in resistors, **shot noise** in diodes;
- **jitter** of ring oscillators: two free-running oscillators drift apart in phase randomly over time;
- **event timing**: hardware interrupts, mouse movement, disk latency;
- hardware instructions such as RDSEED and RDRAND on Intel and AMD CPUs.

Raw sources are usually **biased** and **correlated**. The standard architecture (NIST SP 800-90A/B/C) has three layers: an entropy source (with health tests) produces a few hundred bits of estimated min-entropy; a conditioning function compresses them; then a deterministic random bit generator (DRBG, Chapter 03) stretches the seed into a long bit stream.

## Formal Definitions and Main Results

### The von Neumann extractor

<div class="textbook-theorem" markdown="1">
**Proposition 1 (von Neumann 1951).** Take a sequence of independent bits, each equal to 1 with unknown probability $p \in (0, 1)$. Split it into pairs; pair 01 outputs 0, pair 10 outputs 1, pairs 00 and 11 are discarded. Then the output bits are independent and uniform, and each pair yields $2p(1-p)$ bits on average.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** $\Pr[01] = (1-p)p = p(1-p) = \Pr[10]$, so given that a pair is kept, the output is 0 or 1 with probability $1/2$. Different pairs use different input bits, so they are independent. A pair is kept with probability $2p(1-p)$.
</div>

<div class="textbook-example" markdown="1">
**Example 1 (lab).** $100{,}000$ input bits with $p = 0.7$. The estimated min-entropy per input bit is $0.507$ (true value $-\log_2 0.7 \approx 0.515$). The extractor outputs $21{,}058$ bits (theory $50{,}000 \cdot 0.42 = 21{,}000$), with a fraction of ones of $0.498$ and estimated min-entropy $0.969$ per bit.
</div>

The von Neumann extractor needs independence, which real sources rarely satisfy. In practice one uses cryptographic conditioning functions (hash functions, CBC-MAC as in SP 800-90B) with more entropy in than bits out.

### Estimating min-entropy

The attacker guesses the source's output, so the quantity to estimate is min-entropy (Lesson 02.01). The simplest estimator in SP 800-90B uses the most common value: with $L$ samples and fraction $\hat p$ of the most common value,

$$
p_u = \min\Big(1,\ \hat p + 2.576\sqrt{\frac{\hat p(1-\hat p)}{L - 1}}\Big), \qquad \hat H_\infty = -\log_2 p_u .
$$

The factor $2.576$ gives a 99% upper confidence bound: it is better to underestimate entropy than to overestimate it. The standard has several other estimators (collision, Markov, compression, prediction) and takes the minimum.

### Health tests

A source that was assessed well can still fail in operation: a dead component, temperature changes, outside interference. SP 800-90B requires two continuous tests, with false alarm probability $\alpha = 2^{-20}$ and $H$ the claimed min-entropy per sample:

<div class="textbook-definition" markdown="1">
**Definition 1.**

- **Repetition Count Test (RCT):** fail if a value repeats $C$ times in a row, with $C = 1 + \lceil 20 / H \rceil$. Reason: a value repeating $C - 1$ more times has probability at most $2^{-H(C-1)} \le 2^{-20}$.
- **Adaptive Proportion Test (APT):** in each window of $W$ samples (1024 for binary sources), count how often the first sample appears; fail if the count reaches $C = 1 + \mathrm{CRITBINOM}(W - 1, 2^{-H}, 1 - \alpha)$, the point that the binomial distribution exceeds with probability at most $\alpha$.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (lab).**

| Claimed min-entropy $$H$$ | RCT cutoff | APT cutoff ($$W = 1024$$) |
|---|---|---|
| 1 | 21 | 589 |
| 0.5 | 41 | 792 |

With $H = 0.5$: the $p = 0.7$ source passes both tests (the longest run of ones in $100{,}000$ bits is 27). Inserting 60 consecutive ones (a stuck source) makes the RCT fail. A source drifting to $p = 0.95$ makes the APT fail.
</div>

~~~python
from lab02_entropy_source import (biased_bits, von_neumann, mcv_min_entropy,
                                  rct_cutoff, apt_cutoff, repetition_count_test)

raw = biased_bits(100_000, 0.7, seed=1)
out = von_neumann(raw)
print(len(out), round(mcv_min_entropy(raw), 3), round(mcv_min_entropy(out), 3))  # 21058 0.507 0.969
print(rct_cutoff(0.5), apt_cutoff(0.5))                                         # 41 792
~~~

## Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (Efficiency of the von Neumann extractor).** Consider a biased coin with $\Pr[1] = p = 0.7$ and $\Pr[0] = 0.3$. Reading independent pairs: $\Pr[01] = 0.3 \times 0.7 = 0.21$ and $\Pr[10] = 0.7 \times 0.3 = 0.21$. Mapping `01` $\to 0$ and `10` $\to 1$ yields perfectly unbiased $50/50$ output bits at an average rate of $p(1-p) = 0.21$ output bits per input bit.
</div>

## Applications

### When entropy is missing: real incidents

- **Debian OpenSSL (2006–2008).** A patch meant to silence a memory-checking tool removed the line that fed entropy into OpenSSL's random number generator on Debian and Ubuntu. The seed was reduced to the process ID (at most 32,768 values), so for each key type and size only about 32,768 SSH and SSL keys could be generated. The bug lived for almost two years before it was announced in May 2008 (DSA-1571).
- **RSA keys with shared factors (2012).** Heninger, Durumeric, Wustrow and Halderman scanned the Internet and found that about 0.5% of TLS hosts' RSA keys could be factored because two different keys shared a prime. Most came from embedded devices generating keys right after first boot, before the random number generator had enough entropy. Computing greatest common divisors (Chapter 08) between keys is enough to find the factors.
- **Bitcoin on Android (2013).** A bug in Java's random number generator on Android made some wallets sign ECDSA transactions with repeated nonces, exposing private keys (the mechanism is studied in Chapter 11).

<div class="textbook-statement" markdown="1">
**Lesson.** No cipher can save a key with little entropy. In code, always take keys from the operating system's secure random generator (getrandom on Linux, the secrets module in Python), never random, the time or the PID as a seed. Lesson 03.08 shows how the Linux kernel manages entropy.
</div>

## Exercises and Extensions

### Tier 1: Computational

**Exercise 1.** Given an i.i.d. biased bit source with $\Pr[X = 1] = 0.8$, apply the von Neumann extractor to non-overlapping pairs. Compute the probability that a pair emits an output bit and the expected number of pairs needed to extract 128 uniform bits.

<details markdown="1">
<summary>Solution</summary>

A pair emits a bit with probability $\Pr[01] + \Pr[10] = 2(0.8)(0.2) = 0.32$. Extracting $128$ bits takes $128 / 0.32 = 400$ pairs ($800$ input bits) on average.

</details>

### Tier 2: Conceptual

**Exercise 2.** Why does the von Neumann extractor work for i.i.d. bits yet fail (producing biased output) if consecutive input bits have Markov correlation?

<details markdown="1">
<summary>Solution</summary>

The extractor relies on the symmetry $\Pr[X_1 = 0, X_2 = 1] = \Pr[X_1 = 1, X_2 = 0]$, which holds for i.i.d. bits. With asymmetric transition probabilities or non-stationary correlation, $\Pr[01]$ can differ from $\Pr[10]$, leaving the output biased.

</details>

### Tier 3: Analytical & Proofs

**Exercise 3.** In the **2008 Debian OpenSSL incident**, commenting out an entropy-mixing line shrank the PRNG seed space down to roughly how many possible values (driven by process IDs), and what was the cryptographic impact?

<details markdown="1">
<summary>Solution</summary>

Linux PIDs took only about $32{,}768$ ($2^{15}$) values, so all SSH and TLS keys generated over two years came from a tiny pool of $\sim 32{,}768$ keys per key type/size—allowing attackers to precompute every possible key and break them instantly.

</details>

### Tier 4: Comparative & Critical Thinking

**Exercise 4.** Why does NIST SP 800-90B mandate **continuous online health tests** (such as the Repetition Count Test and Adaptive Proportion Test) inside hardware TRNGs?

<details markdown="1">
<summary>Solution</summary>

Physical noise sources can degrade over time, get stuck at a constant value, or be manipulated externally (extreme temperature, voltage/EM fault injection). Continuous health tests detect failure immediately and halt output before weak keys are minted.

</details>

### Tier 5: Exploratory

**Exercise 5.** Read about the **Mining Your Ps and Qs (2012)** study that discovered tens of thousands of embedded devices sharing RSA prime factors due to boot-time entropy starvation, and explain how Linux's `getrandom()` syscall mitigates this.

**Additional Practice.**

**Exercise 1.** With $p = 0.9$, how many output bits does the von Neumann extractor keep per 1000 input bits? Compare with the min-entropy of the 1000 input bits.

<details markdown="1">
<summary>Answer</summary>

500 pairs, each kept with probability $2 \cdot 0.9 \cdot 0.1 = 0.18$: about 90 output bits. The min-entropy of the 1000 input bits is $1000 \cdot (-\log_2 0.9) \approx 152$ bits, so the extractor wastes about 40% of the entropy.

</details>

**Exercise 2.** Compute the RCT cutoff for an 8-bit-per-sample source with claimed min-entropy $H = 4$ bits per sample.

<details markdown="1">
<summary>Answer</summary>

$C = 1 + \lceil 20/4 \rceil = 6$: fail when a byte repeats 6 times in a row.

</details>

**Exercise 3.** With the Debian bug, how many trials does an attacker need to find the 2048-bit SSH key of an affected machine, given its architecture? Compare with brute-forcing AES-128.

<details markdown="1">
<summary>Answer</summary>

At most about 32,768 keys (a list can be generated in advance and looked up), about $2^{15}$, versus $2^{128}$ for AES-128. Real security equals the entropy of the seed, not the key length.

</details>

**Exercise 4.** Two RSA keys $n_1 = p q_1$ and $n_2 = p q_2$ share $p$. Why does computing $\gcd(n_1, n_2)$ break both? Roughly how many steps does Euclid's algorithm take on 2048-bit numbers?

<details markdown="1">
<summary>Answer</summary>

$\gcd(n_1, n_2) = p$ (when $q_1 \ne q_2$), then $q_i = n_i / p$. Euclid's algorithm takes a number of steps proportional to the number of digits, a few thousand divisions for 2048-bit numbers, running in milliseconds. Heninger and colleagues used a product-tree algorithm to compute GCDs for millions of keys at once.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- Every cryptographic key originates from physical noise processed through health tests and a randomness extractor to achieve uniformity.
- The von Neumann extractor debiases i.i.d. sources; NIST SP 800-90B standardizes min-entropy estimation and continuous health checks.
- Boot-time entropy starvation has caused major real-world failures including Debian OpenSSL (2008) and factorable embedded RSA keys.

</div>

## References

- NIST SP 800-90B. *Recommendation for the Entropy Sources Used for Random Bit Generation*, 2018.
- NIST SP 800-90A Rev. 1. *Recommendation for Random Number Generation Using Deterministic Random Bit Generators*, 2015.
- J. von Neumann. "Various Techniques Used in Connection with Random Digits". *National Bureau of Standards Applied Mathematics Series* 12, 1951.
- N. Heninger, Z. Durumeric, E. Wustrow, J. A. Halderman. "Mining Your Ps and Qs: Detection of Widespread Weak Keys in Network Devices". USENIX Security 2012.
- Debian Security Advisory DSA-1571-1, "openssl: predictable random number generator", 2008.
