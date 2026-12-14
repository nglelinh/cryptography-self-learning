---
layout: post
title: "Pseudorandom generators (PRG) and distinguishers"
chapter: '03'
order: 2
lang: en
categories:
- chapter03
excerpt: "A pseudorandom generator stretches a short seed into a long string that cannot be told apart from random; a broken PRG, an LFSR that passes statistical tests but falls to Berlekamp–Massey, next-bit unpredictability, and the pseudo one-time pad."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you should be able to:

- define a PRG through the distinguishing game and measure a distinguisher's advantage;
- prove that every PRG can be distinguished by an unbounded adversary, so its security is only computational;
- explain why passing statistical tests is not enough (the LFSR and Berlekamp–Massey example);
- prove that the pseudo one-time pad is secure against eavesdroppers if the PRG is secure.

</div>

## The idea

The one-time pad needs a key as long as the message. If a deterministic algorithm $G$ turns a short seed $s$ (128 bits) into a long string $G(s)$ (gigabytes) that "looks random", we can use $G(s)$ in place of the OTP key. "Looks random" is defined by a game: no efficient algorithm can tell $G(s)$ from a truly random string.

<div class="textbook-definition" markdown="1">
**Definition 1 (PRG).** Let $\ell$ be a polynomial with $\ell(n) > n$. A deterministic polynomial-time algorithm $G : \{0,1\}^n \to \{0,1\}^{\ell(n)}$ is a **pseudorandom generator** if for every PPT distinguisher $D$ there is a negligible function $\mathsf{negl}$ such that

$\big\lvert \Pr[D(G(s)) = 1] - \Pr[D(r) = 1] \big\rvert \le \mathsf{negl}(n),$

where $s$ is uniform on $\{0,1\}^n$ and $r$ is uniform on $\{0,1\}^{\ell(n)}$. The left-hand side is the **advantage** of $D$. The difference $\ell(n) - n$ is the **stretch**.
</div>

## A broken PRG

<div class="textbook-example" markdown="1">
**Example 1.** $G(s) = s \,\|\, (s_1 \oplus \dots \oplus s_n)$, stretching by 1 bit. Distinguisher $D$: output 1 when the last bit equals the parity of the preceding bits. Then $\Pr[D(G(s)) = 1] = 1$ while $\Pr[D(r) = 1] = 1/2$, so the advantage is $1/2$. The lab measures $0.498$ with 4000 trials on each side.
</div>

## An unbounded adversary always distinguishes

<div class="textbook-theorem" markdown="1">
**Proposition 1.** For every $G : \{0,1\}^n \to \{0,1\}^{\ell}$ with $\ell > n$, the distinguisher "$D(x) = 1$ if and only if $x$ is in the image of $G$" has advantage at least $1 - 2^{n - \ell} \ge 1/2$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** $\Pr[D(G(s)) = 1] = 1$. The image of $G$ has at most $2^n$ elements out of $2^\ell$ strings, so $\Pr[D(r) = 1] \le 2^{n-\ell}$. The advantage is at least $1 - 2^{n - \ell} \ge 1 - 1/2$.
</div>

This distinguisher has to go through $2^n$ seeds, so it does not run in polynomial time. Proposition 1 shows that a PRG can only be secure in the computational sense, and it restates Lesson 02.04: a short key cannot give perfect secrecy.

## Statistical tests are not enough

Test suites such as NIST SP 800-22 check properties that random strings have: roughly equal numbers of 0s and 1s, plausible run lengths, and many others. Each test is one specific distinguisher. Passing a fixed list of tests does not mean passing **every** efficient distinguisher.

<div class="textbook-definition" markdown="1">
**Definition 2 (LFSR).** A linear feedback shift register of length $L$ produces bits by a linear recurrence over $\mathrm{GF}(2)$:

$x_{i+L} = c_1 x_{i+L-1} \oplus c_2 x_{i+L-2} \oplus \dots \oplus c_L x_i.$

The **linear complexity** of a string is the length of the shortest LFSR that generates it.
</div>

The Berlekamp–Massey algorithm (Massey 1969) finds the linear complexity $L$ and the matching recurrence of a length-$N$ string in time $O(N^2)$; for a string produced by an LFSR of length $L$, $2L$ bits suffice. A random string of length $N$ has linear complexity about $N/2$.

<div class="textbook-example" markdown="1">
**Example 2 (lab).** A 16-bit LFSR with polynomial $x^{16} + x^{14} + x^{13} + x^{11} + 1$ (maximal period $2^{16} - 1$), producing 1000 bits:

| 1000-bit string | Monobit test p-value | Linear complexity |
|---|---|---|
| 16-bit LFSR | 0.487 (pass) | 16 |
| Random | 0.343 (pass) | 497 |

Both pass the monobit test (the usual threshold is $p \ge 0.01$). But the distinguisher "output 1 when the linear complexity is at most 20" on 64-bit strings has advantage $1.0$ in the lab: the LFSR always gives 16, a random 64-bit string almost always gives about 32. Moreover, from 32 output bits Berlekamp–Massey returns the recurrence and the state, so every later bit can be predicted.
</div>

~~~python
import random
from lab03_prg_distinguisher import uniform, g_lfsr, monobit_pvalue, berlekamp_massey

rng = random.Random(1)
s = g_lfsr(uniform(16, rng), 1000)
print(round(monobit_pvalue(s), 3), berlekamp_massey(s))   # 0.487 16
~~~

## Next-bit unpredictability

Another view of pseudorandomness is unpredictability: having seen the first $i$ bits, nobody can guess bit $i+1$ better than a coin toss.

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Yao 1982).** $G$ is a PRG if and only if for every $i$ and every PPT algorithm $P$, $\Pr[P(G(s)_{1..i}) = G(s)_{i+1}] \le \tfrac12 + \mathsf{negl}(n)$.
</div>

<div class="textbook-proof" markdown="1">
**Sketch of one direction.** If $P$ predicts bit $i+1$ with probability $\tfrac12 + \delta$, build $D(x)$: run $P$ on $x_{1..i}$ and output 1 if it guesses $x_{i+1}$ correctly. On $G(s)$, $D$ outputs 1 with probability $\tfrac12 + \delta$; on a random string, $x_{i+1}$ is independent of $x_{1..i}$, so the probability is exactly $\tfrac12$. The advantage of $D$ is $\delta$. The converse uses a hybrid argument (Lesson 03.04).
</div>

The LFSR violates Theorem 1 in the plainest way: after $2L$ bits, every next bit is predicted with probability 1.

## The pseudo one-time pad

<div class="textbook-definition" markdown="1">
**Definition 3.** Let $G$ be a PRG stretching $n$ bits to $\ell(n)$ bits. The scheme $\Pi_G$: key $k$ uniform on $\{0,1\}^n$; encrypt a message $m \in \{0,1\}^{\ell(n)}$ as $c = G(k) \oplus m$; decrypt as $m = G(k) \oplus c$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 2.** If $G$ is a PRG, then $\Pi_G$ is secure against eavesdroppers: for every PPT adversary $\mathcal{A}$, $\Pr[\mathsf{PrivK}^{\mathsf{eav}}_{\mathcal{A}, \Pi_G} = 1] \le \tfrac12 + \mathsf{negl}(n)$.
</div>

<div class="textbook-proof" markdown="1">
**Proof (by reduction).** Let $\mathcal{A}$ be any adversary. Build a distinguisher $D$ that receives a string $w$ of length $\ell(n)$:

1. run $\mathcal{A}$ to get $m_0, m_1$;
2. pick $b$ uniformly, give $c = w \oplus m_b$ to $\mathcal{A}$, receive $b'$;
3. output 1 if $b' = b$.

If $w = G(k)$ with uniform $k$, $\mathcal{A}$ sees exactly the experiment $\mathsf{PrivK}^{\mathsf{eav}}_{\mathcal{A}, \Pi_G}$, so $\Pr[D(G(k)) = 1] = \Pr[\mathsf{PrivK}^{\mathsf{eav}}_{\mathcal{A}, \Pi_G} = 1]$.

If $w = r$ is uniform, $\mathcal{A}$ sees exactly the experiment with the one-time pad, which has perfect secrecy (Lesson 02.03), so $\Pr[D(r) = 1] = \tfrac12$ (Theorem 1 of Lesson 02.02).

$D$ runs in polynomial time because $\mathcal{A}$ does. Since $G$ is a PRG,

$\Pr[\mathsf{PrivK}^{\mathsf{eav}}_{\mathcal{A}, \Pi_G} = 1] - \tfrac12 = \Pr[D(G(k)) = 1] - \Pr[D(r) = 1] \le \mathsf{negl}(n).$
</div>

This is the first proof by reduction in the course: an adversary breaking the scheme is turned into an adversary breaking the PRG. Lesson 03.04 presents the technique in general. Note that $\Pi_G$ is still secure for only **one** message per key: reusing $k$ repeats $G(k)$ and we are back to the two-time pad. Stream ciphers (Chapter 04) handle this with a nonce.

## Exercises

**Exercise 1.** Let $G$ be a PRG stretching $n$ to $2n$ bits. Is $G'(s) = G(s) \,\|\, G(s)$ a PRG?

<details>
<summary>Answer</summary>

No. The distinguisher checks whether the first half equals the second: always true for $G'$, true with probability $2^{-2n}$ for a random $4n$-bit string. Advantage $1 - 2^{-2n}$.

</details>

**Exercise 2.** Let $G$ be a PRG stretching $n$ to $n + 1$ bits. Is $G'(s) = G(s)$ with its first bit flipped a PRG?

<details>
<summary>Answer</summary>

Yes. If $D'$ distinguishes $G'$ from random, then $D(x)$ = "flip the first bit of $x$ and run $D'$" distinguishes $G$ from random with the same advantage, since flipping one bit preserves the uniform distribution.

</details>

**Exercise 3.** An LFSR of length $L = 64$ is used as a keystream. How many known plaintext bits are needed to recover the whole keystream?

<details>
<summary>Answer</summary>

$2L = 128$ known plaintext bits give 128 consecutive keystream bits (XOR plaintext with ciphertext), enough for Berlekamp–Massey to find the recurrence and then generate every later bit.

</details>

**Exercise 4.** In the proof of Theorem 2, why must the distinguisher $D$ choose $b$ at random itself?

<details>
<summary>Answer</summary>

So that $\mathcal{A}$ sees exactly the distribution of the $\mathsf{PrivK}^{\mathsf{eav}}$ experiment, where $b$ is uniform. $D$ knows $b$, so it can check whether $\mathcal{A}$ won; the difference in winning rates between the two cases for $w$ is exactly the advantage of $D$.

</details>

## Summary

- PRG: stretches a short seed into a long string that no PPT distinguisher can tell from random.
- An unbounded adversary always distinguishes, so PRG security is only computational.
- Passing statistical tests is not enough: an LFSR passes the monobit test but Berlekamp–Massey breaks it completely.
- If the PRG is secure, $c = G(k) \oplus m$ is secure against eavesdroppers, proved by reduction to the PRG.

## References

- J. Katz, Y. Lindell. *Introduction to Modern Cryptography*, 3rd ed., CRC Press, 2020, chapter 3.
- D. Boneh, V. Shoup. *A Graduate Course in Applied Cryptography*, online edition, chapter 3.
- A. C. Yao. "Theory and Applications of Trapdoor Functions". FOCS 1982.
- J. L. Massey. "Shift-Register Synthesis and BCH Decoding". *IEEE Transactions on Information Theory* 15(1), 1969.
- NIST SP 800-22 Rev. 1a. *A Statistical Test Suite for Random and Pseudorandom Number Generators for Cryptographic Applications*, 2010.
