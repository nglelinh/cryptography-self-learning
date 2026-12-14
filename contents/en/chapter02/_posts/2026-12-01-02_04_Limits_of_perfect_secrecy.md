---
layout: post
title: "The limits of perfect secrecy: key length"
chapter: '02'
order: 4
lang: en
categories:
- chapter02
excerpt: "Every perfectly secret scheme needs at least as many keys as messages, and key entropy at least the message entropy; a key shorter by even one bit lets an unbounded attacker win with probability at least 3/4."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you should be able to:

- prove $\lvert\mathcal{K}\rvert \ge \lvert\mathcal{M}\rvert$ for every perfectly secret scheme;
- prove the entropy form $H(K) \ge H(M)$;
- build an (unbounded) adversary winning with probability $1 - \lvert\mathcal{K}\rvert / (2\lvert\mathcal{M}\rvert)$ when the key is short;
- explain why this limit leads to computational security in Chapter 03.

</div>

## The key length theorem

The one-time pad needs a key as long as the message. This is not a weakness of the OTP in particular; it is the price of perfect secrecy.

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Shannon).** If a scheme $(\mathsf{Gen}, \mathsf{Enc}, \mathsf{Dec})$ with message space $\mathcal{M}$ is perfectly secret, then $\lvert\mathcal{K}\rvert \ge \lvert\mathcal{M}\rvert$, where $\mathcal{K}$ is the set of keys output by $\mathsf{Gen}$ with positive probability.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Suppose $\lvert\mathcal{K}\rvert < \lvert\mathcal{M}\rvert$. Take $M$ uniform on $\mathcal{M}$ and a ciphertext $c$ with $\Pr[C = c] > 0$. Let

$\mathcal{M}(c) = \{\mathsf{Dec}_k(c) : k \in \mathcal{K}\}.$

Clearly $\lvert\mathcal{M}(c)\rvert \le \lvert\mathcal{K}\rvert < \lvert\mathcal{M}\rvert$, so there is $m' \notin \mathcal{M}(c)$. Since decryption is always correct, $c$ cannot be an encryption of $m'$, so $\Pr[M = m' \mid C = c] = 0 \ne 1/\lvert\mathcal{M}\rvert = \Pr[M = m']$. This contradicts perfect secrecy.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 2 (entropy form).** If a scheme is perfectly secret then $H(K) \ge H(M)$ for every distribution of $M$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Using the properties of Lesson 02.01:

$H(M) = H(M \mid C) \le H(M, K \mid C) = H(K \mid C) + H(M \mid K, C) = H(K \mid C) \le H(K).$

The first equality is perfect secrecy (Corollary 1 of Lesson 02.02). $H(M \mid K, C) = 0$ because the key and the ciphertext determine the message. The last inequality: conditioning does not increase entropy.
</div>

Theorem 2 is stronger than Theorem 1 when messages have structure: to encrypt 1 GB of well-compressed text perfectly (entropy close to $8 \cdot 2^{30}$ bits) you need key entropy of the same size, about 1 GB of random key.

## Shorter keys: an unbounded attacker wins big

Theorem 1 only says "not perfect". The reality is worse: an attacker with unlimited computing power wins with high probability.

<div class="textbook-theorem" markdown="1">
**Proposition 1.** For every scheme with $\lvert\mathcal{K}\rvert < \lvert\mathcal{M}\rvert$ there is an adversary $\mathcal{A}$ (with unlimited computing power) such that

$\Pr[\mathsf{PrivK}^{\mathsf{eav}}_{\mathcal{A}, \Pi} = 1] \ge 1 - \dfrac{\lvert\mathcal{K}\rvert}{2\lvert\mathcal{M}\rvert}.$
</div>

<div class="textbook-proof" markdown="1">
**Proof.** $\mathcal{A}$ picks $m_0, m_1$ uniformly and independently in $\mathcal{M}$. On receiving $c$, it enumerates all keys to compute $\mathcal{M}(c)$, and outputs $b' = 0$ if $m_0 \in \mathcal{M}(c)$ and $b' = 1$ otherwise.

- If $b = 0$: $c$ encrypts $m_0$, so $m_0 \in \mathcal{M}(c)$ and $\mathcal{A}$ always wins.
- If $b = 1$: $c$ depends only on $m_1$ and the key, independently of $m_0$. Hence $\Pr[m_0 \in \mathcal{M}(c)] \le \lvert\mathcal{K}\rvert / \lvert\mathcal{M}\rvert$, and $\mathcal{A}$ wins with probability at least $1 - \lvert\mathcal{K}\rvert/\lvert\mathcal{M}\rvert$.

Averaging the two cases gives the claimed bound.
</div>

<div class="textbook-example" markdown="1">
**Example 1 (lab).** A toy scheme: 4-bit messages, an $n$-bit key expanded to a 4-bit mask (shift left, then fill with the key's parity bit), $c = m \oplus \text{mask}$. The lab enumerates every case and computes the exact winning probability of $\mathcal{A}$:

| Key bits $$n$$ | 4 (one-time pad) | 3 | 2 | 1 |
|---|---|---|---|---|
| Winning probability | $$1/2$$ | $$3/4$$ | $$7/8$$ | $$15/16$$ |
| Bound $$1 - 2^n / 32$$ | $$1/2$$ | $$3/4$$ | $$7/8$$ | $$15/16$$ |

The bound is reached because in this scheme every ciphertext has exactly $2^n$ distinct decryptions. Missing a single key bit already lets an unbounded attacker win 3 times out of 4.
</div>

~~~python
from lab02_entropy_otp import short_key_adversary_win
print([short_key_adversary_win(4, n) for n in (4, 3, 2, 1)])
# [Fraction(1, 2), Fraction(3, 4), Fraction(7, 8), Fraction(15, 16)]
~~~

For a block cipher such as AES-128 encrypting a 1 KB message: $\lvert\mathcal{K}\rvert = 2^{128}$, $\lvert\mathcal{M}\rvert = 2^{8192}$, so an unbounded attacker wins with probability essentially 1. But it must enumerate $2^{128}$ keys. That is the way out taken in Chapter 03: require security only against attackers with reasonable resources.

## Practical consequences

<div class="textbook-statement" markdown="1">
**The price of perfect secrecy.**

1. Each message bit needs a fresh random key bit, and the key must be delivered in advance over a secure channel. If you already have a secure channel wide enough to carry the key, you can often use it for the message itself.
2. The key must never be reused (Lesson 02.03).
3. Perfect secrecy gives no integrity or authentication.
</div>

The OTP is still used where keys can be delivered in advance by courier: the Moscow–Washington hotline set up in 1963 originally used teleprinters with one-time key tapes, exchanged through the embassies. On the Internet, where the parties have never met, we need public-key cryptography (Part V) and computationally secure symmetric ciphers (Part II).

## Exercises

**Exercise 1.** A scheme perfectly encrypts messages that are days of the year (366 values, possibly not uniform). How many bits must the key have at least if it is chosen uniformly?

<details>
<summary>Answer</summary>

By Theorem 1, $\lvert\mathcal{K}\rvert \ge 366$, so $\lceil \log_2 366 \rceil = 9$ bits are needed. Theorem 2 only requires $H(K) \ge H(M)$, but Theorem 1 does not depend on the distribution, so 9 bits are still needed.

</details>

**Exercise 2.** In the proof of Proposition 1, why does the attacker pick $m_0$ at random instead of a fixed value?

<details>
<summary>Answer</summary>

The case $b = 1$ needs $m_0$ to be uniform and independent of $c$, so that the probability of $m_0$ landing in $\mathcal{M}(c)$ is at most $\lvert\mathcal{K}\rvert/\lvert\mathcal{M}\rvert$. With a fixed $m_0$ there could be schemes where $m_0$ is always in $\mathcal{M}(c)$. An averaging argument then shows that some fixed pair $(m_0, m_1)$ does at least as well.

</details>

**Exercise 3.** Prove that if a scheme is perfectly secret and $M$ is uniform on $\mathcal{M}$, then $H(K \mid C) \ge \log_2 \lvert\mathcal{M}\rvert$.

<details>
<summary>Answer</summary>

From the chain of inequalities in the proof of Theorem 2, $H(M) \le H(K \mid C)$, and $H(M) = \log_2\lvert\mathcal{M}\rvert$ when $M$ is uniform. Meaning: after seeing the ciphertext, the attacker still has at least $\log_2\lvert\mathcal{M}\rvert$ bits of uncertainty about the key.

</details>

**Exercise 4.** A company wants to encrypt 10 GB of backups every day with perfect secrecy. Estimate the key material needed per year and name the main difficulty.

<details>
<summary>Answer</summary>

About 3.65 TB of random key per year, produced by a true random source, stored and transported securely to the decryption site, never reused. The difficulty is not computation but generating, distributing and protecting keys; that is why practice uses AES with a 256-bit key.

</details>

## Summary

- Perfect secrecy requires $\lvert\mathcal{K}\rvert \ge \lvert\mathcal{M}\rvert$ and $H(K) \ge H(M)$.
- With a shorter key, an attacker enumerating keys wins with probability at least $1 - \lvert\mathcal{K}\rvert/(2\lvert\mathcal{M}\rvert)$.
- The way out is to bound the attacker's resources: computational security (Chapter 03).

## References

- C. E. Shannon. "Communication Theory of Secrecy Systems". *Bell System Technical Journal* 28(4), 1949.
- J. Katz, Y. Lindell. *Introduction to Modern Cryptography*, 3rd ed., CRC Press, 2020, chapter 2.
- D. Boneh, V. Shoup. *A Graduate Course in Applied Cryptography*, online edition, chapter 2.
