---
layout: post
title: "The shift cipher and Caesar's cipher"
chapter: '01'
order: 1
lang: en
categories:
- chapter01
excerpt: "The shift cipher on Z_26, why it is perfectly secure for one letter but collapses for two, and how to search the 26 keys with a chi-squared statistic so the computer recognises the plaintext."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- encrypt and decrypt with the shift cipher, and recognise Caesar's cipher and ROT13 as special cases;
- prove that the shift cipher is perfectly indistinguishable when the plaintext is one letter, and give an adversary that wins with two letters;
- break the shift cipher by exhaustive search, using a chi-squared statistic to pick the right plaintext without a human reader;
- explain why encrypting twice with the shift cipher adds no security.

</div>

## Opening Problem

Over two millennia ago, Julius Caesar protected military dispatches by shifting each letter three positions along the alphabet. Simple enough to compute mentally, the shift cipher nonetheless illustrates three foundational lessons of cryptography: key-space size, the collapse of security beyond one character, and the trap of double encryption.

**Question:** Why is the shift cipher perfectly secure for a single letter yet completely broken on two letters, and why does applying two shift encryptions in a row add zero security?

## Intuition and Exploration

On the 26-letter circle $\mathbb{Z}_{26}$, encryption simply rotates the wheel by $k$ steps. For one letter, a uniform random rotation sends it uniformly anywhere; for two letters, the modular difference between them stays completely invariant.

### One letter is secure, two are not

<div class="textbook-theorem" markdown="1">
**Theorem 1.** If the message space consists of **one**-letter strings only, the shift cipher is perfectly indistinguishable: for every $m \in \mathbb{Z}_{26}$ and every $c \in \mathbb{Z}_{26}$, $\Pr[\mathsf{Enc}_k(m) = c] = 1/26$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Fix $m$ and $c$. Then $\mathsf{Enc}_k(m) = c$ if and only if $k \equiv c - m \pmod{26}$: exactly one key. Since $k$ is uniform over 26 values, the probability is $1/26$, independent of $m$. So the ciphertext distribution is the same for $m_0$ and $m_1$, every adversary has $\Pr[b' = 1 \mid b = 0] = \Pr[b' = 1 \mid b = 1]$, i.e. advantage 0.
</div>

With two letters this fails: by Example 1 of Lesson 00.04 the adversary picks "AA" and "AB", checks whether the two ciphertext letters are equal, and wins with advantage 1. The reason: **one** key is used for **many** letters, so the differences between letters are preserved. Chapter 02 shows this is a general rule: for perfect secrecy the key must have at least as many possibilities as the message.

## Formal Definitions and Main Results

### The shift cipher

Number A = 0, B = 1, ..., Z = 25 and compute in $\mathbb{Z}_{26}$. We only consider uppercase Latin letters and drop spaces and punctuation (historical users did the same: spaces reveal word lengths).

<div class="textbook-definition" markdown="1">
**Definition 1 (Shift cipher).** Key space $\mathcal{K} = \mathbb{Z}_{26}$; $\mathsf{Gen}$ picks $k$ uniformly. For a message $m = m_1 m_2 \dots m_\ell$:

- $\mathsf{Enc}_k(m) = c_1 \dots c_\ell$ with $c_i = (m_i + k) \bmod 26$;
- $\mathsf{Dec}_k(c) = m_1 \dots m_\ell$ with $m_i = (c_i - k) \bmod 26$.

**Caesar's cipher** is the shift cipher with fixed $k = 3$. **ROT13** is $k = 13$; since $13 + 13 = 26 \equiv 0$, applying ROT13 twice gives back the plaintext.
</div>

<div class="textbook-example" markdown="1">
**Example 1.** With $k = 3$: "MEETMEAFTERTHETOGAPARTY" becomes "PHHWPHDIWHUWKHWRJDSDUWB". For instance M = 12, $12 + 3 = 15$ = P; Y = 24, $24 + 3 = 27 \equiv 1$ = B. With ROT13, "HELLO" becomes "URYYB", and "URYYB" becomes "HELLO" again.
</div>

### Encrypting twice does not help

<div class="textbook-theorem" markdown="1">
**Proposition 1.** Encrypting with the shift cipher under key $k_1$ and then under key $k_2$ gives exactly the shift cipher under key $k_1 + k_2 \bmod 26$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** For each letter: $((m_i + k_1) + k_2) \bmod 26 = (m_i + (k_1 + k_2)) \bmod 26$.
</div>

In other words, the shift-cipher encryptions form a **group** (the cyclic group $\mathbb{Z}_{26}$): composing two of them gives another one in the family. The adversary still has only 26 keys to try. The same happens with the affine and substitution ciphers. By contrast, DES is not a group (Campbell and Wiener, 1992), so 3DES really adds security (Lesson 05.03).

## Worked Examples and Computation

### Breaking by exhaustive search

There are only 26 keys. An adversary with ciphertext only (COA, Lesson 00.03) trial-decrypts with all 26 keys and picks the "readable" result. For long ciphertexts the computer does this choice instead of a person by comparing the letter frequencies of each trial decryption with those of English.

<div class="textbook-definition" markdown="1">
**Definition 2 (Chi-squared statistic).** For a text $t$ of $n$ letters, let $O_i$ be the number of occurrences of letter $i$ and $p_i$ the frequency of that letter in English. Let $E_i = n p_i$. The statistic

$\chi^2(t) = \sum_{i=0}^{25} \dfrac{(O_i - E_i)^2}{E_i}$

is small when $t$ has an English-like letter distribution and large otherwise.
</div>

The attack: compute $\chi^2(\mathsf{Dec}_k(c))$ for $k = 0, \dots, 25$ and pick the $k$ with the smallest value.

<div class="textbook-example" markdown="1">
**Example 2.** Ciphertext "KLMLUKAOLLHZADHSSVMAOLJHZASL" (28 letters). The three keys with smallest $\chi^2$ are $k = 7$ ($\chi^2 \approx 18.5$), $k = 18$ ($\approx 34.4$) and $k = 25$ ($\approx 96.8$). Decrypting with $k = 7$: "DEFENDTHEEASTWALLOFTHECASTLE", i.e. "defend the east wall of the castle".

With longer texts the gap between the right key and the others is huge. On the 1170-letter sample text of the lab, encrypted with $k = 11$: the right key gives $\chi^2 \approx 59.7$, the runner-up $\approx 2868$.
</div>

<div class="textbook-statement" markdown="1">
**Remember.** Exhaustive search needs only two things: a small key space, and an automatic way to recognise the right plaintext. Natural language is highly redundant, so the second is almost always available. Lesson 02.05 measures this redundancy.
</div>

### Practice with the lab

~~~python
from english import SAMPLE_TEXT, clean
from lab01_caesar_freq import shift_encrypt, break_shift

c = shift_encrypt(clean(SAMPLE_TEXT), 11)
k, scores = break_shift(c)
print(k)                       # 11
print(scores[:3])              # [(59.7..., 11), (2868.4..., 22), (3918.1..., 17)]
~~~

Full source: `labs/chapter01/lab01_caesar_freq.py`, tests in `labs/chapter01/test_lab01.py`.

## Applications

While the Caesar cipher is never used for secrecy, modular addition and **group closure** remain pivotal in modern design: ciphers like AES and DES deliberately include nonlinear layers (S-boxes) so their round functions do not form a closed group under composition, ensuring multiple rounds genuinely compound security.

## Exercises and Extensions

### Tier 1: Computational

**Exercise 1.** Using the shift cipher on the 26-letter alphabet (`A=0, ..., Z=25`) with key $k = 7$, encrypt `CRYPTO` and verify by decrypting with $-k \equiv 19 \pmod{26}$.

<details markdown="1">
<summary>Solution</summary>

`C(2)->J(9)`, `R(17)->Y(24)`, `Y(24)->F(5)`, `P(15)->W(22)`, `T(19)->A(0)`, `O(14)->V(21)`, yielding `JYFWAV`. Shifting by $-7 \pmod{26}$ recovers `CRYPTO`.

</details>

### Tier 2: Conceptual

**Exercise 2.** Why can the 26-letter shift cipher never resist a ciphertext-only attack (COA), even on a 10-character ciphertext?

<details markdown="1">
<summary>Solution</summary>

The key space has size only $\lvert \mathcal{K} \rvert = 26$. Exhaustive search checks all 26 shifts, and for a 10-letter English string typically only one shift produces intelligible text.

</details>

### Tier 3: Analytical & Proofs

**Exercise 3.** Prove that the set of shift encryptions $\{E_k : k \in \mathbb{Z}_{26}\}$ forms a subgroup of $S_{26}$ under composition, and deduce that encrypting $r$ times with keys $k_1, \dots, k_r$ collapses to a single shift.

<details markdown="1">
<summary>Solution</summary>

For all $x \in \mathbb{Z}_{26}$, $(E_{k_2} \circ E_{k_1})(x) = (x + k_1 + k_2) \bmod 26 = E_{(k_1+k_2)\bmod 26}(x)$. The set contains the identity $E_0$, inverses $E_{-k \bmod 26}$, and is closed under composition. Hence $E_{k_r} \circ \dots \circ E_{k_1} = E_{(\sum k_i)\bmod 26}$, leaving the key space unchanged.

</details>

### Tier 4: Comparative & Critical Thinking

**Exercise 4.** Evaluate extending the shift cipher to bytes modulo $256$. Does this make the shift cipher secure?

<details markdown="1">
<summary>Solution</summary>

Moving to $\mathbb{Z}_{256}$ only grows the key space from $26$ to $256$—trivial to brute-force in microseconds—and byte differences remain invariant under addition mod $256$. The cipher remains completely insecure.

</details>

### Tier 5: Exploratory

**Exercise 5.** ROT13 is the shift cipher with fixed key $k = 13$ (an involution since $13 + 13 \equiv 0 \pmod{26}$). Explore non-security uses of ROT13 (such as hiding spoilers) and characterize all self-inverse keys on an alphabet of even size $N$.

**Additional Practice.**

**Exercise 1.** Decrypt "WKLV LV QRW D GULOO" (Caesar's cipher).

<details markdown="1">
<summary>Answer</summary>

Shift back by 3: "THIS IS NOT A DRILL".

</details>

**Exercise 2.** The ciphertext "YMJXJHWJYNXNSYMJGTC" was produced by the shift cipher. Find the key and plaintext by guessing that the most frequent letter is E.

<details markdown="1">
<summary>Answer</summary>

The most frequent letter is J (4 times). If J = E then $k = 9 - 4 = 5$. Plaintext: "THESECRETISINTHEBOX".

</details>

**Exercise 3.** Prove that an adversary knowing **one** (plain letter, cipher letter) pair finds the shift-cipher key (KPA). How many pairs does the affine cipher need?

<details markdown="1">
<summary>Answer</summary>

$k \equiv c - m \pmod{26}$. The affine cipher has two unknowns $a, b$ so it needs two pairs (and the difference of the two plain letters must be invertible modulo 26), as in Example 2 of Lesson 00.03.

</details>

**Exercise 4.** Someone proposes: use the shift cipher, but choose a new key for every message, and messages are only one letter long. Is this perfectly secure? Why is it not usable in practice?

<details markdown="1">
<summary>Answer</summary>

It is perfectly secure (Theorem 1). But every letter needs a new key as long as itself: that is the one-time pad on letters, and the two parties must share in advance as much key as all the text they will ever send (Chapter 02).

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- The shift cipher adds one key $k \in \mathbb{Z}_{26}$ to every letter; Caesar ($k = 3$) and ROT13 are special cases.
- One letter: perfectly secure. Two or more: letter differences leak, advantage 1.
- 26 keys plus the $\chi^2$ statistic let a computer break it automatically; encrypting twice does not help because the encryptions form a group.

</div>

## References

- J. Katz, Y. Lindell. *Introduction to Modern Cryptography*, 3rd ed., CRC Press, 2020, Section 1.3.
- C. Paar, J. Pelzl. *Understanding Cryptography*, Springer, 2010, Section 1.4.
- D. R. Stinson, M. B. Paterson. *Cryptography: Theory and Practice*, 4th ed., CRC Press, 2018, Section 2.1.
- K. W. Campbell, M. J. Wiener. "DES is not a Group". CRYPTO 1992.
