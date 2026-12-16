---
layout: post
title: "Perfect secrecy"
chapter: '02'
order: 2
lang: en
categories:
- chapter02
excerpt: "Shannon's definition of perfect secrecy, three equivalent formulations (posterior probability, ciphertext distribution, indistinguishability game), and checking a small scheme by enumeration."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you should be able to:

- state Shannon's definition of perfect secrecy;
- prove it is equivalent to "the ciphertext distribution does not depend on the plaintext" and to $I(M; C) = 0$;
- relate it to the indistinguishability game of Lesson 00.04: advantage exactly 0;
- check with the lab whether a small scheme is perfectly secret.

</div>

## Opening Problem

Suppose an eavesdropper has **unbounded** computing power—quantum computers, unlimited hardware, and infinite time. Can any cipher still prevent such an all-powerful adversary from learning even a single bit about the plaintext?

**Question:** How is perfect secrecy defined via posterior probabilities, and how do its three equivalent characterizations let us verify whether a scheme achieves it?

## Intuition and Exploration

Perfect secrecy requires the posterior distribution $\Pr[M = m \mid C = c]$ after seeing the ciphertext to **equal** the prior distribution $\Pr[M = m]$ before seeing it. Equivalently, every plaintext induces the exact same ciphertext distribution, so Bayes' theorem gives the attacker zero update.

### The idea

An eavesdropper may already know something about the message: letters usually start with a greeting, the order "attack" is rarer than "wait". **Perfect secrecy** requires that seeing the ciphertext changes that knowledge not at all, even for an attacker with unlimited computing power.

Throughout, a scheme has message space $\mathcal{M}$, key space $\mathcal{K}$ and ciphertext space $\mathcal{C}$; the key $K$ is chosen by the key generation algorithm independently of the message $M$; the ciphertext is $C = \mathsf{Enc}_K(M)$ (encryption may be randomized).

<div class="textbook-definition" markdown="1">
**Definition 1 (Perfect secrecy, Shannon 1949).** A scheme is perfectly secret if for **every** distribution of $M$ over $\mathcal{M}$, every $m \in \mathcal{M}$ and every $c \in \mathcal{C}$ with $\Pr[C = c] > 0$:

$\Pr[M = m \mid C = c] = \Pr[M = m].$
</div>

The words "every distribution" matter: the scheme may not rely on the messages being nicely distributed.

## Formal Definitions and Main Results

### Three equivalent formulations

<div class="textbook-theorem" markdown="1">
**Lemma 1.** A scheme is perfectly secret if and only if for all $m, m' \in \mathcal{M}$ and all $c \in \mathcal{C}$:

$\Pr[\mathsf{Enc}_K(m) = c] = \Pr[\mathsf{Enc}_K(m') = c],$

with probability over the key $K$ (and the randomness of encryption).
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Let $q_m(c) = \Pr[\mathsf{Enc}_K(m) = c]$; since $K$ is independent of $M$, $\Pr[C = c \mid M = m] = q_m(c)$.

($\Leftarrow$) If $q_m(c) = q(c)$ does not depend on $m$, then $\Pr[C = c] = \sum_{m'} \Pr[M = m'] q(c) = q(c)$, and by Bayes

$\Pr[M = m \mid C = c] = \dfrac{q_m(c)\Pr[M = m]}{\Pr[C = c]} = \Pr[M = m].$

($\Rightarrow$) Take $M$ uniform on $\mathcal{M}$. For $c$ with $\Pr[C = c] > 0$, Bayes and the assumption give $q_m(c) = \Pr[C = c]$ for every $m$, so all $q_m(c)$ are equal. If $\Pr[C = c] = 0$ then $q_m(c) = 0$ for every $m$ (each $m$ has positive probability since $M$ is uniform), and the identity holds too.
</div>

<div class="textbook-theorem" markdown="1">
**Corollary 1 (entropy form).** A scheme is perfectly secret if and only if $H(M \mid C) = H(M)$, that is $I(M; C) = 0$, for every distribution of $M$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** By Theorem 2 of Lesson 02.01, $I(M; C) = 0$ if and only if $M$ and $C$ are independent, that is $\Pr[M = m \mid C = c] = \Pr[M = m]$ for every $c$ of positive probability: exactly Definition 1.
</div>

The third formulation uses the game of Lesson 00.04. In the experiment $\mathsf{PrivK}^{\mathsf{eav}}_{\mathcal{A}, \Pi}$, the adversary $\mathcal{A}$ picks $m_0, m_1$, receives $c = \mathsf{Enc}_k(m_b)$ for a uniform bit $b$, and outputs a guess $b'$.

<div class="textbook-theorem" markdown="1">
**Theorem 1 (perfect indistinguishability).** A scheme is perfectly secret if and only if for every adversary $\mathcal{A}$ (with unlimited computing power): $\Pr[\mathsf{PrivK}^{\mathsf{eav}}_{\mathcal{A}, \Pi} = 1] = \tfrac12$.
</div>

<div class="textbook-proof" markdown="1">
**Proof sketch.** ($\Rightarrow$) By Lemma 1, $c$ has the same distribution for $b = 0$ and $b = 1$. Any guessing rule is a (possibly randomized) function of $c$, so $\Pr[b' = 1 \mid b = 0] = \Pr[b' = 1 \mid b = 1]$ and the success probability is $\tfrac12$.

($\Leftarrow$) If the scheme is not perfectly secret, Lemma 1 gives $m_0, m_1, c$ with $q_{m_0}(c) \ne q_{m_1}(c)$, say $q_{m_0}(c) > q_{m_1}(c)$. The adversary picks these $m_0, m_1$, outputs $b' = 0$ when it sees $c$ and guesses at random otherwise. It wins with probability $\tfrac12 + \tfrac14\big(q_{m_0}(c) - q_{m_1}(c)\big) > \tfrac12$.
</div>

<div class="textbook-statement" markdown="1">
**Three ways of saying the same thing.** Perfect secrecy $\iff$ the ciphertext distribution does not depend on the plaintext $\iff$ $I(M; C) = 0$ for every message distribution $\iff$ every eavesdropping adversary has advantage exactly 0.
</div>

## Worked Examples and Computation

### Checking by enumeration

For a small scheme every posterior probability can be computed exactly with fractions. The lab function secrecy_gap returns $\max_{m, c} \lvert \Pr[M = m \mid C = c] - \Pr[M = m] \rvert$.

<div class="textbook-example" markdown="1">
**Example 1.** With prior $\Pr[\text{HI}] = 1/2$, $\Pr[\text{NO}] = \Pr[\text{OK}] = 1/4$:

| Scheme | Keys | Largest gap |
|---|---|---|
| Shift cipher, one key for both letters | 26 keys | $$3/4$$ |
| One-time pad on letters (one key per letter) | $$26^2 = 676$$ keys | 0 |
| Shift cipher on one-letter messages ("A" or "E") | 26 keys | 0 |

The gap $3/4$ comes from ciphertexts whose letter difference is $-4$: only "OK" produces that difference, so the posterior of "OK" is 1 while its prior is $1/4$. For one-letter messages, the shift cipher is a one-time pad.
</div>

~~~python
from fractions import Fraction
from lab02_entropy_otp import secrecy_gap, shift_word, vigenere_otp, all_letter_keys

prior = {"HI": Fraction(1, 2), "NO": Fraction(1, 4), "OK": Fraction(1, 4)}
print(secrecy_gap(prior, list(range(26)), shift_word))       # 3/4
print(secrecy_gap(prior, all_letter_keys(2), vigenere_otp))  # 0
~~~

A scheme can be perfect for one message length and not for another: the shift cipher is perfect for 1 letter and not for 2. That is why Caesar's cipher fails: one short key for a long message.

## Applications

Perfect secrecy is far from purely academic: it is the security guarantee behind **Shamir's Secret Sharing** (used in hardware wallets, DNSSEC root-key ceremonies, and HSMs), **visual cryptography** (Lesson 02.09), and **information-theoretic MPC**, where even a computationally unbounded adversary learns nothing from fewer than $t$ shares.

## Exercises and Extensions

### Tier 1: Computational

**Exercise 1.** Consider the shift cipher on $\{0, 1, 2\}$ mod $3$ with uniform key $k \in \{0, 1, 2\}$ and prior $\Pr[M = 0] = 0.5$, $\Pr[M = 1] = 0.3$, $\Pr[M = 2] = 0.2$. Compute $\Pr[C = 1]$ and $\Pr[M = 0 \mid C = 1]$.

<details markdown="1">
<summary>Solution</summary>

$\Pr[C = 1] = \sum_{m=0}^2 \Pr[M=m] \Pr[K = (1-m)\bmod 3] = (0.5 + 0.3 + 0.2) \cdot \frac{1}{3} = \frac{1}{3}$. Hence $\Pr[M = 0 \mid C = 1] = \frac{0.5 \cdot (1/3)}{1/3} = 0.5 = \Pr[M = 0]$.

</details>

### Tier 2: Conceptual

**Exercise 2.** If a 1-letter shift cipher over $\mathbb{Z}_{26}$ picks $k = 0$ with probability $1/2$ and each of the other $25$ keys with probability $1/50$, does it still have perfect secrecy?

<details markdown="1">
<summary>Solution</summary>

No. For $m_0 = 0$ and $m_1 = 1$, $\Pr[C = 0 \mid M = 0] = 1/2 \ne 1/50 = \Pr[C = 0 \mid M = 1]$, violating the identical-ciphertext-distribution criterion.

</details>

### Tier 3: Analytical & Proofs

**Exercise 3.** Prove that if $\Pr[C = c \mid M = m_0] = \Pr[C = c \mid M = m_1]$ for all $m_0, m_1 \in \mathcal{M}$ and all $c \in \mathcal{C}$, then $\Pr[M = m \mid C = c] = \Pr[M = m]$ for every plaintext distribution whenever $\Pr[C = c] > 0$.

<details markdown="1">
<summary>Solution</summary>

Write $p_c = \Pr[C = c \mid M = m]$ (independent of $m$). Then $\Pr[C = c] = \sum_{m'} \Pr[M = m'] p_c = p_c$. By Bayes' rule, $\Pr[M = m \mid C = c] = \frac{\Pr[M = m] p_c}{p_c} = \Pr[M = m]$.

</details>

### Tier 4: Comparative & Critical Thinking

**Exercise 4.** Why does perfect secrecy demand $\Pr[M = m \mid C = c] = \Pr[M = m]$ for **every** probability distribution on $\mathcal{M}$, not just the uniform distribution?

<details markdown="1">
<summary>Solution</summary>

Real plaintexts are heavily skewed (e.g., `"BUY"` with probability $0.9$ vs. `"SELL"` with probability $0.1$). Perfect secrecy must protect the sender no matter what prior knowledge the adversary brings.

</details>

### Tier 5: Exploratory

**Exercise 5.** Study **Shamir's $(t, n)$ Secret Sharing** over a finite field $\mathbb{F}_p$ and verify why any $t - 1$ shares satisfy the exact definition of perfect secrecy for the secret $s = f(0)$.

**Additional Practice.**

**Exercise 1.** Is monoalphabetic substitution (key a uniform permutation of the 26 letters) perfectly secret for one-letter messages? For two-letter messages?

<details markdown="1">
<summary>Answer</summary>

One letter: yes, since for every $m$, $\mathsf{Enc}_K(m)$ is uniform on the 26 letters. Two letters: no. "AA" always gives two equal ciphertext letters while "AB" always gives two different ones; Lemma 1 fails for $c$ = "XX".

</details>

**Exercise 2.** Consider the scheme on $\mathcal{M} = \{0, 1\}$ with key $K \in \{0, 1\}$, $\Pr[K = 0] = 0.9$, $c = m \oplus k$. Find an adversary winning $\mathsf{PrivK}^{\mathsf{eav}}$ with the largest probability.

<details markdown="1">
<summary>Answer</summary>

Pick $m_0 = 0, m_1 = 1$ and guess $b' = c$. It wins when $K = 0$: probability $0.9$, advantage $0.8$ with the advantage defined in Lesson 00.04. No adversary does better since this is the maximum-likelihood rule.

</details>

**Exercise 3.** Prove: if a scheme with deterministic encryption is perfectly secret, then at least $\lvert \mathcal{M} \rvert$ ciphertexts can occur.

<details markdown="1">
<summary>Answer</summary>

Fix a key $k$. Since decryption is correct, $m \mapsto \mathsf{Enc}_k(m)$ is injective, so at least $\lvert \mathcal{M} \rvert$ distinct ciphertexts occur with positive probability (when $M$ is uniform).

</details>

**Exercise 4.** Using the lab with the uniform prior on {"HI", "NO", "OK"}, what is the largest gap for the shift cipher? Explain.

<details markdown="1">
<summary>Answer</summary>

$2/3$. A ciphertext with difference $-4$ gives posterior 1 for "OK" against prior $1/3$; a ciphertext with difference $+1$ gives $1/2$ each to "HI" and "NO", a gap of $1/6$. The largest gap is $1 - 1/3 = 2/3$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- Perfect secrecy: the ciphertext does not change the probability of any message, for every message distribution.
- Equivalent: the ciphertext distribution does not depend on the plaintext; $I(M;C) = 0$; every eavesdropper has advantage exactly 0.
- The shift cipher is perfect for 1 letter but not for 2.

</div>

## References

- C. E. Shannon. "Communication Theory of Secrecy Systems". *Bell System Technical Journal* 28(4), 1949.
- J. Katz, Y. Lindell. *Introduction to Modern Cryptography*, 3rd ed., CRC Press, 2020, chapter 2.
- D. Boneh, V. Shoup. *A Graduate Course in Applied Cryptography*, online edition, chapter 2.
- D. R. Stinson, M. B. Paterson. *Cryptography: Theory and Practice*, 4th ed., CRC Press, 2018.
