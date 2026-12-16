---
layout: post
title: "Cryptographically secure random number generators (CSPRNG) and real incidents"
chapter: '03'
order: 5
lang: en
categories:
- chapter03
excerpt: "Ordinary random number generators (LCG, Mersenne Twister, java.util.Random) can be predicted from a few outputs; what a CSPRNG needs: pseudorandomness, backtracking resistance, reseeding; HMAC_DRBG; and the Netscape 1995, Dual_EC_DRBG and Juniper 2015 incidents."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you should be able to:

- recover the parameters and predict the output of a linear congruential generator, of java.util.Random and of the Mersenne Twister;
- list the requirements of a cryptographically secure random number generator: pseudorandomness, backtracking resistance, reseeding;
- describe HMAC_DRBG from NIST SP 800-90A;
- analyse real incidents and derive rules for using random number generators in code.

</div>

## Opening Problem

Almost every programming language ships with a blazing-fast `rand()` or `random.random()` function whose histograms look perfectly flat. Yet using it for AES keys, password-reset tokens, or ECDSA nonces is a recipe for catastrophe: observing a handful of outputs lets an attacker reconstruct the full internal state and predict every future output.

**Question:** Why do LCGs and the Mersenne Twister collapse completely against adversaries, what two state-compromise properties (backtracking resistance and prediction resistance) must a CSPRNG like `HMAC_DRBG` satisfy, and what lessons do incidents like `Dual_EC_DRBG` teach?

## Intuition and Exploration

LCGs and the Mersenne Twister were designed for Monte Carlo simulations with purely linear state updates—solving a linear system exposes their entire state. A real CSPRNG uses one-way cryptographic primitives (such as HMAC-SHA256 or ChaCha20), erases old state immediately (backtracking resistance), and mixes fresh entropy (reseeding) to recover after compromise.

## Formal Definitions and Main Results

### Linear congruential generators

<div class="textbook-definition" markdown="1">
**Definition 1 (LCG).** With modulus $m$, multiplier $a$, increment $c$ and seed $x_0$: $x_{i+1} = (a x_i + c) \bmod m$.
</div>

LCGs are fast and statistically acceptable for simulation, but completely linear.

<div class="textbook-theorem" markdown="1">
**Proposition 1.** Given $m$ and three consecutive outputs $x_0, x_1, x_2$ with $x_1 - x_0$ invertible modulo $m$:

$a = (x_2 - x_1)(x_1 - x_0)^{-1} \bmod m, \qquad c = x_1 - a x_0 \bmod m.$

Without $m$: let $t_i = x_{i+1} - x_i$ and $u_i = t_{i+2} t_i - t_{i+1}^2$; every $u_i$ is divisible by $m$, so the $\gcd$ of a few $u_i$ is usually exactly $m$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** $x_2 - x_1 = a(x_1 - x_0) \pmod m$; multiplying both sides by the inverse of $x_1 - x_0$ gives $a$, and $c$ follows from $x_1 = a x_0 + c$. For the second part: $t_{i+1} \equiv a t_i$, so $t_{i+2} t_i - t_{i+1}^2 \equiv a^2 t_i^2 - a^2 t_i^2 = 0 \pmod m$.
</div>

<div class="textbook-example" markdown="1">
**Example 1 (lab).** An LCG with $m = 2^{31}$, $a = 1\,103\,515\,245$, $c = 12\,345$ (the constants of the sample rand function in the C standard). From 8 outputs, the lab recovers $(a, c)$ exactly and predicts the next 3 outputs $523\,310\,796$, $715\,197\,717$, $734\,865\,450$. For MINSTD ($m = 2^{31} - 1$, $a = 48\,271$, $c = 0$), 10 outputs give back $m = 2\,147\,483\,647$ using only gcd.
</div>

**java.util.Random** is a 48-bit LCG ($a = \texttt{0x5DEECE66D}$, $c = 11$, $m = 2^{48}$), but each nextInt() returns only the top 32 bits of the state. Given two consecutive values, only the 16 low bits are unknown: try all $2^{16} = 65\,536$ possibilities and keep the states that produce the second value. Lab: with new Random(42), the first two values $-1\,170\,105\,035$ and $234\,785\,527$ match exactly 1 state, which then predicts the next two values $-1\,360\,544\,799$ and $205\,897\,768$.

### The Mersenne Twister

Python's random module, and many other languages, use the Mersenne Twister MT19937: a state of 624 32-bit words, period $2^{19937} - 1$, and it passes most statistical tests. But each output is one state word passed through an invertible transformation (tempering), and the state update is linear over $\mathrm{GF}(2)$.

<div class="textbook-example" markdown="1">
**Example 2 (lab).** Observe 624 consecutive outputs of random.getrandbits(32), invert the tempering to get the 624 state words back, and load them into a copy. The copy predicts the next 1000 outputs correctly, and random.random() too.
</div>

~~~python
import random
from lab03_csprng import clone_mt19937

victim = random.Random()              # seeded from the operating system
seen = [victim.getrandbits(32) for _ in range(624)]
clone = clone_mt19937(seen)
print(clone.random() == victim.random())   # True
~~~

<div class="textbook-statement" markdown="1">
**Rule.** Good statistics do not mean security. Do not use random, Math.random, java.util.Random or rand for keys, tokens, temporary passwords or nonces. In Python use the secrets module or os.urandom; in Java use SecureRandom.
</div>

### What a CSPRNG needs

A CSPRNG has an internal state $S$, seeded from an entropy source (Lesson 02.08), and produces output on request. Besides pseudorandomness (Lesson 03.02), it needs two properties about state compromise:

<div class="textbook-definition" markdown="1">
**Definition 2.**

- **Backtracking resistance** (forward security): an adversary who learns the state at time $t$ cannot compute outputs produced before $t$.
- **Prediction resistance**: after the state leaks, adding enough fresh entropy makes later outputs unpredictable again.
</div>

LCGs and the Mersenne Twister have neither: knowing the state means knowing both past and future, because the update is invertible.

### HMAC_DRBG

NIST SP 800-90A standardizes three DRBGs: Hash_DRBG, HMAC_DRBG and CTR_DRBG. HMAC_DRBG has state $(K, V)$, 32 bytes each with SHA-256:

- **Update(data $d$):** $K \leftarrow \mathrm{HMAC}_K(V \,\|\, \texttt{00} \,\|\, d)$, $V \leftarrow \mathrm{HMAC}_K(V)$; if $d$ is non-empty, repeat with byte $\texttt{01}$.
- **Instantiate:** $K = \texttt{00}\dots$, $V = \texttt{01}\dots$, then Update(entropy, nonce, personalization string).
- **Generate:** repeat $V \leftarrow \mathrm{HMAC}_K(V)$ and concatenate the $V$ values up to the requested length; finish with an Update.
- **Reseed:** Update(fresh entropy).

The Update at the end of each Generate is the backtracking-resistance mechanism: the new state is an HMAC image of the old one, which cannot be inverted if HMAC is a PRF. The lab implementation reproduces the first NIST CAVP test vector for HMAC_DRBG with SHA-256 (128 bytes starting e528e9ab f2dece54...).

## Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (Breaking an LCG from 3 consecutive outputs).** Consider $x_{n+1} = (a x_n + c) \bmod m$ with known $m = 97$ and consecutive outputs $x_0 = 10, x_1 = 37, x_2 = 21$. Differences give $d_0 = x_1 - x_0 = 27$ and $d_1 = x_2 - x_1 \equiv -16 \equiv 81 \pmod{97}$. Since $d_1 \equiv a d_0 \pmod{97}$, we immediately get $a \equiv 81 \cdot 27^{-1} \equiv 3 \pmod{97}$ and $c \equiv x_1 - 3x_0 \equiv 7 \pmod{97}$, predicting $x_3 = (3 \cdot 21 + 7) \bmod 97 = 70$.
</div>

## Applications

### Real incidents

- **Netscape (1995).** Goldberg and Wagner found that the Netscape browser derived SSL keys from a seed made of the time of day, the process ID and the parent process ID. An attacker on the same machine, or one who could guess the time, only had to search a small space; session keys were found within minutes.
- **Dual_EC_DRBG (2006–2014).** A DRBG based on elliptic curves was included in SP 800-90A in 2006. In 2007, Shumow and Ferguson showed that anyone knowing a secret relation between the two constant points $P$ and $Q$ in the standard could recover the state from about 32 bytes of output. After documents published in 2013, NIST advised against its use and removed Dual_EC_DRBG from SP 800-90A Rev. 1 (2015).
- **Juniper ScreenOS (2015).** Juniper announced unauthorized code in its ScreenOS firewall operating system. Later analysis (Checkoway et al., 2016) showed that the Dual_EC_DRBG point $Q$ in the product had been replaced, letting whoever held the matching secret decrypt VPN traffic.

<div class="textbook-statement" markdown="1">
**Lessons.** (1) Use the operating system's CSPRNG; do not write your own. (2) Constants in a standard need an explainable origin ("nothing up my sleeve"), otherwise they may be a back door. (3) A DRBG is only as secure as the entropy it is seeded with and the secrecy of its state.
</div>

## Exercises and Extensions

### Tier 1: Computational

**Exercise 1.** The Mersenne Twister (`MT19937` in Python's `random` module) holds a state of $624$ 32-bit words. How many consecutive 32-bit outputs suffice to invert its tempering step and predict $100\%$ of all future outputs?

<details markdown="1">
<summary>Solution</summary>

Exactly **$624$ consecutive 32-bit outputs** (about $2.5\,\mathrm{KB}$), because the tempering map is an invertible linear bijection over $\mathrm{GF}(2)^{32}$.

</details>

### Tier 2: Conceptual

**Exercise 2.** Distinguish the two state-compromise security goals of a CSPRNG: **backtracking resistance (forward security)** and **prediction resistance**.

<details markdown="1">
<summary>Solution</summary>

**Backtracking resistance** ensures that if the current state leaks, an attacker still cannot recover *past* outputs (achieved via one-way state updates after every output). **Prediction resistance** ensures that after a state compromise, reseeding with fresh entropy prevents predicting *future* outputs.

</details>

### Tier 3: Analytical & Proofs

**Exercise 3.** In the **Dual_EC_DRBG** backdoor, the specification used two elliptic-curve points $P$ and $Q$. If the designer secretly chose $P = e Q$ (knowing $e$), briefly explain how observing a single output $r_1$ reveals the generator's internal state.

<details markdown="1">
<summary>Solution</summary>

Each step outputs $r_1$ as the $x$-coordinate (minus 16 truncated bits) of $R_1 = s_1 Q$. The backdoor holder guesses the $2^{16}$ missing bits to recover candidate points $R_1$ and computes $e R_1 = e(s_1 Q) = s_1(e Q) = s_1 P$, which is the exact next internal state $s_2$—unlocking all future outputs.

</details>

### Tier 4: Comparative & Critical Thinking

**Exercise 4.** Why is Python's `random.randint(100000, 999999)` a serious vulnerability for OTPs or password-reset codes, whereas `secrets.randbelow(900000) + 100000` is safe?

<details markdown="1">
<summary>Solution</summary>

`random` uses the deterministic Mersenne Twister (state recoverable if other process outputs leak), whereas `secrets` reads directly from the OS CSPRNG (`os.urandom` / `getrandom`), providing unpredictability and backtracking resistance.

</details>

### Tier 5: Exploratory

**Exercise 5.** Compare **CTR_DRBG** (AES-CTR based) and **Fortuna** (Ferguson–Schneier's 32-pool accumulator) with `HMAC_DRBG` in NIST SP 800-90A, focusing on how each handles reseeding.

**Additional Practice.**

**Exercise 1.** An LCG with $m = 101$ gives three outputs $x_0 = 17$, $x_1 = 64$, $x_2 = 4$. Find $a$, $c$ and $x_3$.

<details markdown="1">
<summary>Answer</summary>

$x_1 - x_0 = 47$, $x_2 - x_1 = -60 \equiv 41$. The inverse of 47 modulo 101 is 43 (since $47 \cdot 43 = 2021 = 20 \cdot 101 + 1$). $a = 41 \cdot 43 \bmod 101 = 1763 \bmod 101 = 46$. $c = 64 - 46 \cdot 17 = 64 - 782 = -718 \equiv 90 \pmod{101}$. Check: $46 \cdot 64 + 90 = 3034 = 30 \cdot 101 + 4$, correct. $x_3 = 46 \cdot 4 + 90 = 274 \equiv 72$.

</details>

**Exercise 2.** Why are 624 32-bit outputs of MT19937 enough, while 623 are not enough for the lab's direct method?

<details markdown="1">
<summary>Answer</summary>

The state has 624 words and each output inverts to exactly one word. With one word missing the direct load does not work; the missing word can still be found from the linear relations between words, but it takes extra work.

</details>

**Exercise 3.** A web application generates 6-digit password reset codes with java.util.Random. The attacker requests resets for their own account several times in a row and receives the codes. Describe the attack and what it needs.

<details markdown="1">
<summary>Answer</summary>

Each code leaks only about 20 bits (a value modulo $10^6$), fewer than the 32 bits of nextInt(), so more codes or more search are needed; but the state space is only $2^{48}$ and each code shrinks it by a factor of about $2^{20}$: a few codes are usually enough to pin down the state with a guided search. Requirement: the consecutive codes come from the same Random object. The attacker can then predict the code sent to the victim.

</details>

**Exercise 4.** Explain why HMAC_DRBG is backtracking resistant and an LCG is not.

<details markdown="1">
<summary>Answer</summary>

An LCG updates with the invertible bijection $x \mapsto ax + c$ (when $a$ is invertible), so from the current state every earlier state and output can be computed backwards. HMAC_DRBG replaces $(K, V)$ with HMAC values of them; going backwards means inverting HMAC, which is infeasible if HMAC is a PRF.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- LCGs, java.util.Random and the Mersenne Twister can be predicted from a few to a few hundred outputs: do not use them for cryptography.
- A CSPRNG needs pseudorandomness, backtracking resistance and reseeding; HMAC_DRBG gets these from a one-way update.
- Real incidents came from weak seeds (Netscape) and back-doored constants (Dual_EC_DRBG, Juniper).

</div>

## References

- NIST SP 800-90A Rev. 1. *Recommendation for Random Number Generation Using Deterministic Random Bit Generators*, 2015.
- I. Goldberg, D. Wagner. "Randomness and the Netscape Browser". *Dr. Dobb's Journal*, January 1996.
- D. Shumow, N. Ferguson. "On the Possibility of a Back Door in the NIST SP800-90 Dual Ec Prng". CRYPTO 2007 rump session.
- S. Checkoway et al. "A Systematic Analysis of the Juniper Dual EC Incident". ACM CCS 2016.
- M. Matsumoto, T. Nishimura. "Mersenne Twister: A 623-Dimensionally Equidistributed Uniform Pseudo-Random Number Generator". *ACM TOMACS* 8(1), 1998.
