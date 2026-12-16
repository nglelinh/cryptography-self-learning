---
layout: post
title: "Mathematical and Python tools used throughout the course (probability, modular arithmetic, SymPy)"
chapter: '00'
order: 5
lang: en
categories:
- chapter00
excerpt: "Discrete probability and the union bound, the birthday paradox, modular arithmetic with the extended Euclidean algorithm and fast exponentiation, plus bytes, XOR, secure random generation and SymPy in Python."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- use the union bound and the birthday bound to estimate probabilities in security proofs;
- compute greatest common divisors and modular inverses with the extended Euclidean algorithm;
- compute modular powers by repeated squaring and count the multiplications;
- handle bytes, XOR, and integer–byte conversion in Python;
- tell the `random` and `secrets` modules apart, and use SymPy to check results.

</div>

This lesson collects tools used in every chapter. The number theory is recalled briefly here and extended in Chapter 08.

## Opening Problem

Every cryptographic algorithm—from shift ciphers mod 26 to AES over finite fields and 2048-bit RSA—rests on two mathematical pillars: discrete probability to quantify adversary advantage, and modular arithmetic to compute cleanly over finite sets. Yet even sound math fails in Python if you reach for `random` instead of `secrets` or `==` instead of constant-time comparison.

**Question:** Which discrete probability tools, modular arithmetic operations, and Python standard-library primitives form the minimum toolkit for both proving security and coding cryptography safely?

## Intuition and Exploration

Discrete probability supplies the language for "negligible success probability," while modular arithmetic in $\mathbb{Z}_n$ turns addition, multiplication, and inversion into closed finite-set operations. In Python, `secrets` replaces `random`, `hmac.compare_digest` replaces `==`, and `pow(a, e, n)` performs modular exponentiation instantaneously on thousand-bit integers.

## Formal Definitions and Main Results

### Discrete probability

In cryptography almost every probability is over a finite set chosen uniformly: a key uniform in $\{0,1\}^n$, a bit $b$ uniform in $\{0,1\}$. For a finite set $\Omega$ chosen uniformly, $\Pr[E] = \lvert E \rvert / \lvert \Omega \rvert$.

<div class="textbook-theorem" markdown="1">
**Lemma 1 (Union bound).** For any events $E_1, \dots, E_q$: $\Pr[E_1 \cup \dots \cup E_q] \le \sum_{i=1}^{q} \Pr[E_i]$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** For $q = 2$: $\Pr[E_1 \cup E_2] = \Pr[E_1] + \Pr[E_2] - \Pr[E_1 \cap E_2] \le \Pr[E_1] + \Pr[E_2]$. The general case follows by induction: $\Pr[(E_1 \cup \dots \cup E_{q-1}) \cup E_q] \le \Pr[E_1 \cup \dots \cup E_{q-1}] + \Pr[E_q]$.
</div>

The union bound appears in most security proofs: "the adversary wins only if one of $q$ bad events happens, each with probability below $\varepsilon$, so the winning probability is below $q\varepsilon$".

<div class="textbook-example" markdown="1">
**Example 1.** An adversary guesses a 128-bit key $2^{40}$ times. Let $E_i$ be the event that guess $i$ is right; $\Pr[E_i] = 2^{-128}$. By the union bound the success probability is at most $2^{40} \cdot 2^{-128} = 2^{-88}$.
</div>

#### The birthday paradox

Choose $q$ elements independently and uniformly from a set of $N$ elements. The probability that two of them coincide (a **collision**) is much larger than intuition suggests.

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Birthday bound).** Let $\mathsf{coll}(q, N)$ be the probability of a collision when choosing $q$ elements independently and uniformly from a set of $N$ elements. Then

- $\mathsf{coll}(q, N) \le \dfrac{q(q-1)}{2N}$;
- $\mathsf{coll}(q, N) \ge 1 - e^{-q(q-1)/(2N)}$.

So with $q \approx \sqrt{N}$ the collision probability is already around one half (more precisely, $q \approx 1.18\sqrt{N}$ gives probability $1/2$).
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Upper bound: there are $\binom{q}{2} = q(q-1)/2$ pairs, each equal with probability $1/N$; apply the union bound.

Lower bound: the probability of no collision is $\prod_{i=1}^{q-1}\left(1 - \frac{i}{N}\right)$ (element $i+1$ must avoid the $i$ earlier values). Since $1 - x \le e^{-x}$, this product is at most $\exp\left(-\sum_{i=1}^{q-1} \frac{i}{N}\right) = e^{-q(q-1)/(2N)}$.
</div>

<div class="textbook-example" markdown="1">
**Example 2.** With $N = 365$ and $q = 23$: the exact probability is $1 - \prod_{i=0}^{22}\frac{365 - i}{365} \approx 0.507$. The lower bound gives $1 - e^{-253/365} \approx 0.500$, the upper bound $253/365 \approx 0.693$.

Consequences for cryptography: a hash function with $n$-bit output only resists collisions up to about $2^{n/2}$ trials (Chapter 07); the 64-bit blocks of 3DES start repeating after about $2^{32}$ blocks, i.e. about 32 GB of data (the Sweet32 attack, 2016).
</div>

### Modular arithmetic

For an integer $n \ge 2$, $\mathbb{Z}_n = \{0, 1, \dots, n-1\}$ with addition and multiplication taken modulo $n$. Write $a \equiv b \pmod n$ if $n$ divides $a - b$.

<div class="textbook-definition" markdown="1">
**Definition 1 (Modular inverse).** An element $a \in \mathbb{Z}_n$ is **invertible** if there is $x \in \mathbb{Z}_n$ with $a x \equiv 1 \pmod n$; then $x$ is unique and written $a^{-1} \bmod n$. The set of invertible elements is written $\mathbb{Z}_n^*$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Bézout and the invertibility criterion).** For all integers $a, b$ not both zero, there are integers $x, y$ with $a x + b y = \gcd(a, b)$. Hence $a$ is invertible modulo $n$ if and only if $\gcd(a, n) = 1$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Consider the nonempty set $S = \{ax + by > 0 : x, y \in \mathbb{Z}\}$ and let $d$ be its smallest element. Divide $a = qd + r$ with $0 \le r < d$; then $r = a - q(ax_0 + by_0)$ also has the form $ax + by$, so $r = 0$ (otherwise $d$ would not be smallest). Thus $d \mid a$, and likewise $d \mid b$. On the other hand every common divisor of $a, b$ divides $d$. Hence $d = \gcd(a, b)$.

If $\gcd(a, n) = 1$ then $ax + ny = 1$, i.e. $ax \equiv 1 \pmod n$. Conversely, if $ax \equiv 1$ then $ax - 1 = ny$, and every common divisor of $a$ and $n$ divides 1.
</div>

The extended Euclidean algorithm finds $x, y$ by repeated division followed by back-substitution.

<div class="textbook-example" markdown="1">
**Example 3 (Extended Euclid with $240$ and $46$).** Repeated division:

- $240 = 5 \cdot 46 + 10$
- $46 = 4 \cdot 10 + 6$
- $10 = 1 \cdot 6 + 4$
- $6 = 1 \cdot 4 + 2$
- $4 = 2 \cdot 2 + 0$

so $\gcd(240, 46) = 2$. Back-substitution: $2 = 6 - 4 = 6 - (10 - 6) = 2 \cdot 6 - 10 = 2(46 - 4 \cdot 10) - 10 = 2 \cdot 46 - 9 \cdot 10 = 2 \cdot 46 - 9(240 - 5 \cdot 46) = 47 \cdot 46 - 9 \cdot 240$. So $x = -9$, $y = 47$.
</div>

<div class="textbook-example" markdown="1">
**Example 4 (An inverse used in RSA).** Find $17^{-1} \bmod 3120$. Extended Euclid gives $17 \cdot (-367) + 3120 \cdot 2 = 1$, so $17^{-1} \equiv -367 \equiv 2753 \pmod{3120}$. Check: $17 \cdot 2753 = 46{,}801 = 15 \cdot 3120 + 1$.
</div>

#### Fast exponentiation

Computing $a^e \bmod n$ by multiplying $a$ by itself $e - 1$ times is infeasible when $e$ has hundreds of digits (RSA uses $e$, $d$ of about 2048 bits). The **square-and-multiply** algorithm uses the binary representation of $e$.

<div class="textbook-theorem" markdown="1">
**Proposition 1 (Square and multiply).** If $e$ has $\ell$ bits then $a^e \bmod n$ can be computed with at most $2(\ell - 1)$ multiplications modulo $n$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Write $e = \sum_{i=0}^{\ell-1} e_i 2^i$. Compute $a, a^2, a^4, \dots, a^{2^{\ell-1}}$ with $\ell - 1$ squarings, then multiply the $a^{2^i}$ with $e_i = 1$: at most $\ell - 1$ more multiplications. Reduce modulo $n$ after every multiplication so the numbers stay below $n$.
</div>

<div class="textbook-example" markdown="1">
**Example 5.** Compute $7^{13} \bmod 11$. We have $13 = 1101_2 = 8 + 4 + 1$. Repeated squaring: $7^1 \equiv 7$, $7^2 = 49 \equiv 5$, $7^4 \equiv 25 \equiv 3$, $7^8 \equiv 9$. So $7^{13} \equiv 9 \cdot 3 \cdot 7 = 189 \equiv 2 \pmod{11}$.
</div>

## Worked Examples and Computation

### Python for cryptography

#### Bytes, integers and XOR

Cryptography works on bytes. Python has the types `bytes` (immutable) and `bytearray` (mutable).

~~~python
m = b"Hi"
print(m.hex())                         # '4869'
n = int.from_bytes(m, "big")           # 18537 = 0x4869
print(n.to_bytes(2, "big"))            # b'Hi'

def xor(a: bytes, b: bytes) -> bytes:
    assert len(a) == len(b)
    return bytes(x ^ y for x, y in zip(a, b))

print(xor(b"Hi", bytes([0x0F, 0xF0])).hex())   # '4799'
~~~

#### Modular arithmetic in Python

~~~python
from math import gcd

def egcd(a, b):
    """Return (g, x, y) with a*x + b*y = g = gcd(a, b)."""
    if b == 0:
        return a, 1, 0
    g, x, y = egcd(b, a % b)
    return g, y, x - (a // b) * y

print(egcd(240, 46))          # (2, -9, 47)
print(pow(17, -1, 3120))      # 2753  (Python 3.8+)
print(pow(7, 13, 11))         # 2     built-in fast exponentiation
~~~

#### Randomness: `random` and `secrets`

<div class="textbook-statement" markdown="1">
**Rule.** Python's `random` module uses the Mersenne Twister generator: good enough for simulation but **predictable** (624 consecutive 32-bit outputs let you recover the whole state). Every key, nonce, password and token must be generated with `secrets` or `os.urandom`, which draw from the operating system's secure generator (Chapter 03).
</div>

~~~python
import secrets, os, random

key = secrets.token_bytes(16)      # 128-bit key
nonce = os.urandom(12)             # 96-bit nonce
k = secrets.randbelow(26)          # uniform integer in [0, 26)

rng = random.Random(2026)          # only for reproducible simulation (as in the labs)
~~~

In the labs we use `random.Random(seed)` so test results are reproducible; that is simulation, not real key generation.

#### SymPy for checking

~~~python
import sympy as sp

print(sp.isprime(2**127 - 1))            # True: a Mersenne prime
print(sp.factorint(3120))                # {2: 4, 3: 1, 5: 1, 13: 1}
print(sp.totient(3120))                  # 768
print(sp.mod_inverse(17, 3120))          # 2753
print(sp.Matrix([[3, 3], [2, 5]]).inv_mod(26))   # matrix inverse modulo 26 (Hill cipher)
~~~

## Applications

These three tools appear directly in production cryptography: `pow(a, -1, n)` runs the extended Euclidean algorithm to compute RSA decryption exponents; `secrets.token_bytes(32)` draws from the operating system CSPRNG (`getrandom`) for session keys; and `hmac.compare_digest` prevents timing side-channel attacks when verifying MAC tags or OTPs on web servers.

## Exercises and Extensions

### Tier 1: Computational

**Exercise 1.** Compute the modular inverse $7^{-1} \bmod 26$ by hand and verify it by multiplying modulo $26$.

<details markdown="1">
<summary>Solution</summary>

Since $7 \cdot 15 = 105 = 4 \cdot 26 + 1 \equiv 1 \pmod{26}$, we have $7^{-1} \equiv 15 \pmod{26}$.

</details>

### Tier 2: Conceptual

**Exercise 2.** Suppose event $A$ has probability $2^{-40}$ and event $B$ has probability $2^{-40}$. Using the union bound, upper-bound $\Pr[A \cup B]$ without assuming independence.

<details markdown="1">
<summary>Solution</summary>

By the union bound, $\Pr[A \cup B] \le \Pr[A] + \Pr[B] = 2^{-40} + 2^{-40} = 2^{-39}$.

</details>

### Tier 3: Analytical & Proofs

**Exercise 3.** Prove that $a \in \mathbb{Z}_n$ has a multiplicative inverse modulo $n$ if and only if $\gcd(a, n) = 1$.

<details markdown="1">
<summary>Solution</summary>

Forward: if $ax \equiv 1 \pmod{n}$, then $ax + ny = 1$ for some $y \in \mathbb{Z}$, so any common divisor of $a$ and $n$ divides $1$, giving $\gcd(a, n) = 1$. Converse: if $\gcd(a, n) = 1$, Bézout's identity yields integers $x, y$ with $ax + ny = 1$, so $ax \equiv 1 \pmod{n}$.

</details>

### Tier 4: Comparative & Critical Thinking

**Exercise 4.** Explain why you must never use `random.randbytes(16)` to generate an AES key in Python, nor `tag1 == tag2` to verify a MAC tag.

<details markdown="1">
<summary>Solution</summary>

`random` uses the Mersenne Twister (non-cryptographic; its state is recoverable from 624 32-bit outputs); use `secrets.token_bytes(16)` instead. Plain `==` short-circuits on the first mismatching byte, leaking prefix matches via timing; use `hmac.compare_digest(tag1, tag2)`.

</details>

### Tier 5: Exploratory

**Exercise 5.** Write a short Python benchmark using `timeit` comparing `pow(2, 10**6, 10**9 + 7)` against `(2 ** (10**6)) % (10**9 + 7)`, and explain the asymptotic time complexity of square-and-multiply modular exponentiation.

**Additional Practice.**

**Exercise 1.** Using the extended Euclidean algorithm, find $15^{-1} \bmod 26$ and $11^{-1} \bmod 26$.

<details markdown="1">
<summary>Answer</summary>

$15 \cdot 7 = 105 = 4 \cdot 26 + 1$ so $15^{-1} \equiv 7$. $11 \cdot 19 = 209 = 8 \cdot 26 + 1$ so $11^{-1} \equiv 19$.

</details>

**Exercise 2.** Compute $3^{45} \bmod 7$ by square and multiply, counting the multiplications.

<details markdown="1">
<summary>Answer</summary>

$45 = 101101_2 = 32 + 8 + 4 + 1$. $3^1 = 3$, $3^2 \equiv 2$, $3^4 \equiv 4$, $3^8 \equiv 2$, $3^{16} \equiv 4$, $3^{32} \equiv 2$ (5 squarings). $3^{45} \equiv 2 \cdot 2 \cdot 4 \cdot 3 = 48 \equiv 6$ (3 multiplications). 8 multiplications in total, which is $2(\ell - 1) - 2$ with $\ell = 6$. Check: `pow(3, 45, 7) == 6`.

</details>

**Exercise 3.** A system generates a random 32-bit nonce for each message. After roughly how many messages does the probability of two equal nonces exceed $1/2$?

<details markdown="1">
<summary>Answer</summary>

$q \approx 1.18 \sqrt{2^{32}} = 1.18 \cdot 65{,}536 \approx 77{,}000$ messages. This is why random nonces must be long enough (AES-GCM with random 96-bit nonces should encrypt at most $2^{32}$ messages under one key, per NIST SP 800-38D).

</details>

**Exercise 4.** Prove that $\lvert \mathbb{Z}_{26}^* \rvert = 12$ and list its elements.

<details markdown="1">
<summary>Answer</summary>

$a$ is invertible when $\gcd(a, 26) = 1$, i.e. $a$ odd and not 13: $1, 3, 5, 7, 9, 11, 15, 17, 19, 21, 23, 25$, 12 elements $= \varphi(26) = 26(1 - 1/2)(1 - 1/13)$.

</details>

**Exercise 5.** Prove that XOR with a uniform, independent key turns every message $m \in \{0,1\}^n$ into a uniform string on $\{0,1\}^n$.

<details markdown="1">
<summary>Answer</summary>

For fixed $c$, $m \oplus k = c$ if and only if $k = m \oplus c$: exactly one key. So $\Pr[m \oplus k = c] = 2^{-n}$ for every $c$. This is the main step of the one-time pad proof in Chapter 02.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- The union bound and the birthday bound are the two most used probability tools; collisions appear after about $\sqrt{N}$ draws.
- $a$ is invertible modulo $n$ when $\gcd(a, n) = 1$; extended Euclid finds the inverse; square and multiply computes powers with $O(\log e)$ multiplications.
- In Python: `bytes`, `int.from_bytes`, `pow(a, e, n)`, `pow(a, -1, n)`; generate keys with `secrets`, not `random`; check with SymPy.

</div>

## References

- J. Katz, Y. Lindell. *Introduction to Modern Cryptography*, 3rd ed., CRC Press, 2020, Appendices A and B.
- D. Boneh, V. Shoup. *A Graduate Course in Applied Cryptography*, Appendices A and B.
- K. Bhargavan, G. Leurent. "On the Practical (In-)Security of 64-bit Block Ciphers: Collision Attacks on HTTP over TLS and OpenVPN" (Sweet32). ACM CCS 2016.
- NIST SP 800-38D. *Recommendation for Block Cipher Modes of Operation: Galois/Counter Mode (GCM) and GMAC*, 2007.
- Python documentation: the `secrets` module (PEP 506).
