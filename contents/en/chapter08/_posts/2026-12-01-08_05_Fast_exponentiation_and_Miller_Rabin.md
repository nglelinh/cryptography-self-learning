---
layout: post
title: "Fast Exponentiation and Miller–Rabin Primality Testing"
chapter: '08'
order: 5
lang: en
categories:
- chapter08
excerpt: "Square-and-Multiply modular exponentiation in O(log e), probabilistic Miller–Rabin primality testing, defeating Carmichael numbers, and prime density."
---

<div class="textbook-objectives" markdown="1">

**Learning Objectives.** After this lesson, you will be able to:

- implement **Square-and-Multiply** to compute $a^e \bmod n$ in $O(\log e)$ multiplications;
- explain why the naive Fermat test fails on **Carmichael numbers** and how **Miller–Rabin** catches them by factoring $n - 1 = 2^s d$;
- bound the error probability at $\le 4^{-k}$ after $k$ Miller–Rabin rounds and estimate prime density $\approx 1/\ln N$ for 1024-bit prime generation.

</div>

## Opening Problem

Every RSA-2048 key requires two 1024-bit primes $p, q$ (around $10^{308}$). We cannot test primality by trial division up to $\sqrt{p} \approx 10^{154}$, nor can we compute $a^{p-1} \bmod p$ by multiplying $a$ by itself $10^{308}$ times! How does a laptop find a 1024-bit prime in under a tenth of a second?

**Question:** Which two foundational algorithms compute $a^e \bmod n$ in a few hundred steps and separate genuine primes from all composites (including Carmichael numbers) with error below $2^{-80}$?

## Intuition and Exploration

- **Fast Exponentiation:** Write the exponent $e$ in binary (e.g., $13 = 1101_2 = 8 + 4 + 1$). Instead of 13 multiplications, repeatedly square $a^1, a^2, a^4, a^8$ and multiply in the powers where the bit is `1`! For a 2048-bit exponent, this takes at most 2048 squarings and 2048 multiplications.
- **Miller–Rabin:** If $n$ is an odd prime, $x^2 \equiv 1 \pmod n$ has **only two trivial roots**: $\pm 1$. Writing $n - 1 = 2^s d$ and squaring $a^d$ up to $s$ times, if we ever encounter $x \not\equiv \pm 1 \pmod n$ with $x^2 \equiv 1 \pmod n$, we have caught a nontrivial square root of $1$—irrefutable proof that $n$ is composite!

## Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">
**Definition 1 (Miller–Rabin Witness).** Let $n > 2$ be odd with $n - 1 = 2^s d$ ($d$ odd). A base $a \in \{2, \dots, n-2\}$ is a **composite witness** for $n$ if both conditions hold:
1. $a^d \not\equiv 1 \pmod n$, **and**
2. $a^{2^r d} \not\equiv -1 \pmod n$ for all $r \in \{0, 1, \dots, s - 1\}$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Rabin 1980).** For **any** odd composite $n > 2$ (including Carmichael numbers), at least $\mathbf{3/4}$ of all bases $a \in \{1, \dots, n-1\}$ are composite witnesses. Hence, passing $k$ independent random rounds bounds the false-prime probability by $(1/4)^k = 4^{-k}$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Prime Number Theorem).** The number of primes $\le N$ is asymptotically $N / \ln N$. A random odd 1024-bit integer is prime with probability roughly $2 / (1024 \ln 2) \approx 1 / 355$, meaning only ~355 odd candidates need testing on average!
</div>

## Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (Catching Carmichael Number $n = 561$ with Miller–Rabin).**
For $n = 561 = 3 \times 11 \times 17$: the Fermat test is always fooled since $a^{560} \equiv 1 \pmod{561}$ for every $\gcd(a, 561)=1$.
Write $561 - 1 = 560 = 2^4 \times 35$ ($s = 4, d = 35$). Test $a = 2$:
- $2^{35} \bmod 561 = 263 \not\equiv \pm 1$.
- Square 1 ($r=1$): $263^2 \bmod 561 = 166 \not\equiv -1$.
- Square 2 ($r=2$): $166^2 \bmod 561 = 67 \not\equiv -1$.
- Square 3 ($r=3$): $67^2 \bmod 561 = \mathbf{1}$ (yet its predecessor was $67 \not\equiv -1$)!
We caught a nontrivial square root $67^2 \equiv 1 \pmod{561}$ ($\gcd(67-1, 561) = 33$): **561 is proven composite** on the very first witness $a = 2$!
</div>

## Applications

- **RSA & Diffie–Hellman Parameter Generation:** Trial-divide by small primes ($\le 1000$) to discard ~85% of composites instantly, then run $k = 40$ to $64$ rounds of Miller–Rabin ($\implies$ error $\le 2^{-80}$ or $2^{-128}$).
- **Constant-Time Exponentiation (Montgomery Ladder):** To prevent leaking secret exponent bits $d_i$ via timing or power analysis (SPA/DPA), production code executes both square and multiply at every bit and selects via constant-time bitmasks.

## Exercises and Extensions

### Tier 1: Computational

**Exercise 1.** Trace Square-and-Multiply step by step to compute $4^{13} \bmod 497$ using $13 = (1101)_2$.

<details markdown="1">
<summary>Solution</summary>

Initialize `res = 1`. Bit `1`: `1^2 * 4 = 4`; Bit `1`: `4^2 * 4 = 64`; Bit `0`: `64^2 = 4096 ≡ 120 (mod 497)`; Bit `1`: `120^2 * 4 = 57600 ≡ 445 (mod 497)`. Result: `445`.

</details>

### Tier 2: Conceptual

**Exercise 2.** What is the minimum number of independent Miller–Rabin rounds $k$ required to push the composite false-positive probability below $2^{-128}$?

<details markdown="1">
<summary>Solution</summary>

Since $(1/4)^k = 2^{-2k} \le 2^{-128}$, we need $2k \ge 128 \implies k \ge 64$ rounds.

</details>

### Tier 3: Analytical & Proofs

**Exercise 3.** Prove that if $n$ is an odd prime, the only solutions to $x^2 \equiv 1 \pmod n$ are $x \equiv 1$ and $x \equiv -1 \pmod n$.

<details markdown="1">
<summary>Solution</summary>

$x^2 \equiv 1 \pmod n \iff n \mid (x - 1)(x + 1)$. Since $n$ is prime, $n$ must divide at least one factor: $n \mid (x - 1) \implies x \equiv 1$ or $n \mid (x + 1) \implies x \equiv -1 \pmod n$.

</details>

### Tier 4: Comparative & Critical Thinking

**Exercise 4.** Even though the deterministic polynomial-time **AKS primality test (2002)** has $0\%$ error, why do real-world cryptographic libraries (OpenSSL, BoringSSL, libsodium) still use **Miller–Rabin**?

<details markdown="1">
<summary>Solution</summary>

AKS has large hidden constants and $\tilde{O}(\log^6 n)$ runtime—far too slow for 2048-bit numbers—whereas 64 rounds of Miller–Rabin run in milliseconds with error $\le 2^{-128}$ (far lower than hardware cosmic-ray bit-flip odds!).

</details>

### Tier 5: Exploratory

**Exercise 5.** Look up the **Baillie–PSW primality test** (combining base-2 Miller–Rabin with a strong Lucas probable-prime test): no composite counterexample has ever been found!

**Additional Practice.**

**Exercise 6.** Run `test_miller_rabin_and_carmichael()` in `labs/chapter08/test_lab08.py` to verify that `is_probable_prime` rejects all 7 classic Carmichael numbers and accepts the Mersenne primes $2^{61}-1$ and $2^{89}-1$.

<details markdown="1">
<summary>Solution</summary>

All 7 Carmichael numbers return `False`, while $2^{61}-1$ and $2^{89}-1$ return `True`.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- Square-and-Multiply computes $a^e \bmod n$ in $O(\log e)$ operations.
- Miller–Rabin factors $n - 1 = 2^s d$ to detect nontrivial square roots of $1$, achieving error $\le 4^{-k}$ on all composites (including Carmichael numbers).
- By the Prime Number Theorem ($1/\ln N$ density), finding a 1024-bit prime takes only a few hundred random trials.

</div>

## References

- M. Rabin. "Probabilistic Algorithm for Testing Primality", *Journal of Number Theory*, 1980.
- J. Katz, Y. Lindell. *Introduction to Modern Cryptography*, 3rd ed., CRC Press, 2020, Chapter 9.
