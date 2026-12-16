---
layout: post
title: "Security games and indistinguishability"
chapter: '00'
order: 4
lang: en
categories:
- chapter00
excerpt: "Stating security as a game between an adversary and a challenger: the eavesdropping experiment, advantage, perfect indistinguishability, and measuring advantage by simulation."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- describe the eavesdropping experiment $\mathsf{PrivK}^{\mathsf{eav}}$ and the CPA experiment $\mathsf{PrivK}^{\mathsf{cpa}}$;
- define the adversary's advantage and prove that its two formulations are equal;
- compute exactly the advantage of a given adversary against a toy scheme;
- prove that a scheme leaking any property of the plaintext is insecure under this definition;
- estimate advantage by simulation and bound the estimation error.

</div>

## Opening Problem

Lessons 00.02 and 00.03 showed that two common ways of saying "secure" are not enough. "Cannot find the key" is too weak: the scheme $\mathsf{Enc}_k(m) = m$ leaks no key but leaks the whole message. "Cannot recover the plaintext" is also too weak: a scheme leaking the first letter, or the amount in a transfer order, might still not allow recovering the whole plaintext.

Modern cryptography demands something stronger: the adversary **learns no information at all** about the plaintext beyond its length. The cleanest way to write this mathematically is a game: the adversary chooses two messages itself, receives the encryption of one of them, and must guess which. If even when choosing the two messages itself the adversary cannot guess better than a coin toss, then the ciphertext reveals nothing that tells them apart.

**Question:** How can we formalize cipher security as a quantitative *probabilistic game* between a challenger and an adversary so that even the tiniest information leak (such as a single parity bit) immediately counts as a break?

## Intuition and Exploration

Instead of listing infinitely many ad-hoc attacks, modern cryptography flips the question: the adversary chooses two equal-length messages $m_0, m_1$, the challenger flips a secret coin $b \in \{0, 1\}$ and encrypts $m_b$. If the adversary cannot guess $b$ noticeably better than a coin flip ($1/2$), the ciphertext leaks no property of the plaintext whatsoever.

## Formal Definitions and Main Results

### The eavesdropping experiment

<div class="textbook-definition" markdown="1">
**Definition 1 (Experiment $\mathsf{PrivK}^{\mathsf{eav}}_{\mathcal{A}, \Pi}$).** Given a scheme $\Pi = (\mathsf{Gen}, \mathsf{Enc}, \mathsf{Dec})$ and an adversary $\mathcal{A}$. The experiment has these steps:

1. $\mathcal{A}$ outputs two messages $m_0, m_1 \in \mathcal{M}$ of the same length.
2. The challenger runs $\mathsf{Gen}$ to get a key $k$, picks a uniform bit $b \in \{0, 1\}$, computes $c \leftarrow \mathsf{Enc}_k(m_b)$ and gives $c$ to $\mathcal{A}$.
3. $\mathcal{A}$ outputs a bit $b'$.

The output of the experiment is 1 (the adversary wins) if $b' = b$, and 0 otherwise.
</div>

The "same length" requirement is necessary: most real schemes leak the plaintext length, and we accept that. If the length must also be secret, the application has to pad messages to fixed lengths itself.

An adversary guessing at random always wins with probability $1/2$. So what we measure is how much **more** than $1/2$ the adversary wins.

<div class="textbook-definition" markdown="1">
**Definition 2 (Advantage).** The advantage of $\mathcal{A}$ in the eavesdropping experiment is

$\mathsf{Adv}^{\mathsf{eav}}_{\mathcal{A}, \Pi} = \big\lvert \Pr[b' = 1 \mid b = 1] - \Pr[b' = 1 \mid b = 0] \big\rvert ,$

where the probability is over the key, the randomness of $\mathsf{Enc}$ and the randomness of $\mathcal{A}$.
</div>

<div class="textbook-theorem" markdown="1">
**Lemma 1 (Two ways of writing the advantage).** With $b$ uniform, $\mathsf{Adv}^{\mathsf{eav}}_{\mathcal{A}, \Pi} = \big\lvert 2 \Pr[b' = b] - 1 \big\rvert$. In other words, $\Pr[b' = b] = \tfrac{1}{2} \pm \tfrac{1}{2} \mathsf{Adv}$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Let $p_0 = \Pr[b' = 1 \mid b = 0]$ and $p_1 = \Pr[b' = 1 \mid b = 1]$. By the law of total probability with $\Pr[b = 0] = \Pr[b = 1] = 1/2$:

$\Pr[b' = b] = \tfrac{1}{2}\Pr[b' = 0 \mid b = 0] + \tfrac{1}{2}\Pr[b' = 1 \mid b = 1] = \tfrac{1}{2}(1 - p_0) + \tfrac{1}{2} p_1 = \tfrac{1}{2} + \tfrac{1}{2}(p_1 - p_0).$

Hence $2\Pr[b' = b] - 1 = p_1 - p_0$; take absolute values on both sides.
</div>

The absolute value lets an adversary that "always guesses the opposite" count as winning too: if $\Pr[b' = b] = 0.1$, flipping $b'$ to $1 - b'$ gives $0.9$. Both cases have advantage $0.8$.

<div class="textbook-definition" markdown="1">
**Definition 3 (Perfect indistinguishability).** A scheme $\Pi$ is **perfectly indistinguishable** if for **every** adversary $\mathcal{A}$, even one with unlimited computing power, $\mathsf{Adv}^{\mathsf{eav}}_{\mathcal{A}, \Pi} = 0$, that is, $\Pr[\mathsf{PrivK}^{\mathsf{eav}}_{\mathcal{A}, \Pi} = 1] = 1/2$.
</div>

Chapter 02 proves that this definition is equivalent to Shannon's perfect secrecy and that the one-time pad achieves it. The price is a key as long as the message. Chapter 03 relaxes the definition: only polynomial-time adversaries are considered, and only a **negligible** advantage is required instead of zero. That is **computational security**, the basis of every scheme used day to day.

### Leaking any property means insecure

<div class="textbook-theorem" markdown="1">
**Theorem 1.** Suppose there is a function $f$ of the plaintext and an algorithm $\mathcal{B}$ such that $\mathcal{B}(c) = f(m)$ for every $m$ and every $c \leftarrow \mathsf{Enc}_k(m)$. If there are two messages of the same length with $f(m_0) \ne f(m_1)$, then some adversary wins $\mathsf{PrivK}^{\mathsf{eav}}$ with advantage 1.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** The adversary outputs $m_0, m_1$ as in the hypothesis. On receiving $c$ it computes $y = \mathcal{B}(c)$ and outputs $b' = 0$ if $y = f(m_0)$, $b' = 1$ otherwise. Since $\mathcal{B}(c) = f(m_b)$ always holds and $f(m_0) \ne f(m_1)$, we have $b' = b$ with probability 1.
</div>

Examples: a scheme leaking the first letter ($f(m) = m_1$), the Hamming weight, or "whether two consecutive letters are equal" (Example 1) loses with advantage 1. This is why the game definition covers every kind of leak we can think of.

The converse also holds in a precise sense: Goldwasser and Micali (1984) proved that indistinguishability (against polynomial-time adversaries) is equivalent to **semantic security**, meaning the ciphertext does not help compute any function of the plaintext noticeably better than without the ciphertext.

<div class="textbook-statement" markdown="1">
**Remember (Game-based security definitions).** A security definition has two parts: the **attack model** (what the adversary may do: only eavesdrop, have an encryption oracle, have a decryption oracle) and the **break goal** (here: distinguish encryptions of two self-chosen messages). A scheme is secure if every adversary in the model has advantage zero (perfect) or negligible (computational).
</div>

### The CPA experiment

When one key encrypts many messages, we give the adversary an encryption oracle as well.

<div class="textbook-definition" markdown="1">
**Definition 4 (Experiment $\mathsf{PrivK}^{\mathsf{cpa}}_{\mathcal{A}, \Pi}$).** As in Definition 1, but the key $k$ is generated first, and throughout the experiment (before and after receiving $c$) $\mathcal{A}$ may query the oracle $\mathsf{Enc}_k(\cdot)$ on arbitrary messages. The advantage is defined as in Definition 2.
</div>

Theorem 1 of Lesson 00.03 says every deterministic scheme has a CPA adversary with advantage 1. Chapter 06 builds schemes that are CPA-secure (CBC, CTR with random IV).

## Worked Examples and Computation

### Computing the advantage in examples

<div class="textbook-example" markdown="1">
**Example 1 (Shift cipher, advantage 1).** The adversary picks $m_0 = $ "AA" and $m_1 = $ "AB". On receiving $c = c_1 c_2$, if $c_1 = c_2$ it guesses $b' = 0$, otherwise $b' = 1$.

The shift cipher adds the same $k$ to every letter, so equal letters stay equal and different letters stay different. Hence $\Pr[b' = 1 \mid b = 0] = 0$ and $\Pr[b' = 1 \mid b = 1] = 1$, the advantage is 1.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (One-time pad on letters, advantage 0).** Same adversary, but each position uses its own shift key $k_1, k_2$, independent and uniform in $\mathbb{Z}_{26}$. Then $c_1 = m_1 + k_1$, $c_2 = m_2 + k_2$ are two uniform independent numbers whatever $m$ is. We get $\Pr[c_1 = c_2] = 1/26$ for both $m_0$ and $m_1$, so

$\Pr[b' = 1 \mid b = 0] = \Pr[b' = 1 \mid b = 1] = 25/26,$

and the advantage is 0. This adversary learns nothing; Chapter 02 proves the same holds for **every** adversary.
</div>

<div class="textbook-example" markdown="1">
**Example 3 (Partial leak, advantage equals the leak probability).** Consider the scheme: with probability $p$, $\mathsf{Enc}$ outputs "LEAK" followed by $m$ (the plaintext verbatim); with probability $1 - p$, it outputs "OK" followed by a one-time pad encryption of $m$. Adversary: on seeing "LEAK" it reads the plaintext and answers correctly; on seeing "OK" it tosses a coin.

$\Pr[b' = b] = p \cdot 1 + (1 - p) \cdot \tfrac{1}{2} = \tfrac{1}{2} + \tfrac{p}{2},$

so by Lemma 1 the advantage is $p$. With $p = 2^{-20}$ the advantage is about $10^{-6}$: small but nonzero, so the scheme fails Definition 3. Chapter 03 asks how small an advantage is acceptable.
</div>

### Measuring advantage by simulation

For a toy scheme we estimate $p_0, p_1$ by playing many rounds. The lab `labs/chapter00/lab00_games.py` does exactly that:

~~~python
from lab00_games import (caesar_scheme, otp_letters_scheme, pattern_adversary,
                         estimate_advantage)

print(estimate_advantage(caesar_scheme(), pattern_adversary(), trials=4000))
# (0.0, 1.0, 1.0)            Example 1
print(estimate_advantage(otp_letters_scheme(2), pattern_adversary(), trials=4000))
# (0.961..., 0.963..., 0.002...)   Example 2: the true advantage is 0, the rest is sampling noise
~~~

The number $0.002$ does not mean the OTP leaks information; it is estimation error. Hoeffding's inequality tells how large that error can be.

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Hoeffding, Bernoulli case).** If $X_1, \dots, X_N$ are independent, take values in $\{0, 1\}$ with mean $p$, and $\hat p = \tfrac{1}{N}\sum X_i$, then for every $\varepsilon > 0$:

$\Pr\big[\lvert \hat p - p \rvert \ge \varepsilon\big] \le 2 e^{-2 N \varepsilon^2}.$
</div>

This theorem is proved in probability textbooks; here we only use it. With $N = 4000$ and $\varepsilon = 0.03$: $2 e^{-2 \cdot 4000 \cdot 0.0009} = 2e^{-7.2} \approx 0.0015$. So each estimate $\hat p_0, \hat p_1$ is off by more than $0.03$ with probability below $0.15\%$, and the estimated advantage is off by more than $0.06$ with probability below $0.3\%$.

<div class="textbook-statement" markdown="1">
**Note.** Simulation only shows how much advantage one **particular** adversary has. It can show a scheme is insecure (by finding an adversary with large advantage), but it can never prove a scheme secure, because the definition requires **every** adversary. Security proofs must be done mathematically.
</div>

## Applications

The language of security games (IND-EAV, IND-CPA, IND-CCA) underpins every modern security proof and every NIST standardization process (AES, SHA-3, ML-KEM). Formal verification tools like **EasyCrypt** and **CryptoVerif** encode these exact probabilistic games to machine-check protocols such as TLS 1.3 and Signal.

## Exercises and Extensions

### Tier 1: Computational

**Exercise 1.** In the $\mathsf{PrivK}^{\mathrm{eav}}$ experiment, an adversary $\mathcal{A}$ guesses $b$ correctly with probability $0.72$. Compute its advantage $\mathsf{Adv}(\mathcal{A})$.

<details markdown="1">
<summary>Solution</summary>

By definition, $\mathsf{Adv}(\mathcal{A}) = \lvert \Pr[\text{win}] - 1/2 \rvert = \lvert 0.72 - 0.5 \rvert = 0.22$ (or $2 \cdot 0.22 = 0.44$ under the $[0, 1]$-scaled convention).

</details>

### Tier 2: Conceptual

**Exercise 2.** Suppose an adversary guesses $b$ *wrong* with probability $0.95$ (i.e., $\Pr[b' = b] = 0.05$). Is the scheme secure against this adversary? Explain.

<details markdown="1">
<summary>Solution</summary>

No! Simply flipping the adversary's output ($\tilde{b} = 1 - b'$) yields an adversary that wins with probability $0.95$ (advantage $0.45$). That is why advantage uses the absolute value $\lvert \Pr[b' = b] - 1/2 \rvert$.

</details>

### Tier 3: Analytical & Proofs

**Exercise 3.** Suppose an encryption scheme always leaks the first bit of the plaintext inside the ciphertext. Construct an IND-EAV adversary $\mathcal{A}$ that wins with probability $1$.

<details markdown="1">
<summary>Solution</summary>

$\mathcal{A}$ submits $m_0 = 0^n$ (leading bit $0$) and $m_1 = 10^{n-1}$ (leading bit $1$). Upon receiving $c^*$, $\mathcal{A}$ reads the leaked first bit and outputs it as $b'$, winning with probability $1$ (advantage $1/2$).

</details>

### Tier 4: Comparative & Critical Thinking

**Exercise 4.** Why do the IND-EAV and IND-CPA games require the two challenge messages to have equal length $\lvert m_0 \rvert = \lvert m_1 \rvert$?

<details markdown="1">
<summary>Solution</summary>

Standard encryption schemes legitimately leak plaintext length because ciphertext size grows with plaintext size. Allowing $\lvert m_0 \rvert \ne \lvert m_1 \rvert$ would let an adversary trivially distinguish by measuring ciphertext length; hiding length requires protocol-level padding.

</details>

### Tier 5: Exploratory

**Exercise 5.** Explore why, even when TLS 1.3 achieves IND-CPA/IND-CCA security, traffic-analysis attacks exploiting *message length* (such as CRIME/BREACH when compression precedes encryption) can still extract secrets.

**Additional Practice.**

**Exercise 1.** An adversary has $\Pr[b' = 1 \mid b = 0] = 0.3$ and $\Pr[b' = 1 \mid b = 1] = 0.45$. Compute its advantage and winning probability.

<details markdown="1">
<summary>Answer</summary>

$\mathsf{Adv} = 0.15$. $\Pr[b' = b] = \tfrac{1}{2}(0.7) + \tfrac{1}{2}(0.45) = 0.575 = \tfrac{1}{2} + \tfrac{0.15}{2}$.

</details>

**Exercise 2.** Scheme: a one-time pad on bits that always appends the parity bit (XOR of all bits) of the plaintext to the ciphertext. Describe an adversary with advantage 1.

<details markdown="1">
<summary>Answer</summary>

Choose $m_0 = 00\dots0$ (parity 0) and $m_1 = 10\dots0$ (parity 1). Read the last bit of the ciphertext: 0 means guess $b' = 0$, 1 means $b' = 1$. This is Theorem 1 with $f$ the parity function.

</details>

**Exercise 3.** In Example 3, if on seeing "OK" the adversary always guesses $b' = 0$ instead of tossing a coin, does the advantage change?

<details markdown="1">
<summary>Answer</summary>

No. $\Pr[b' = 1 \mid b = 0] = 0$ (it only outputs 1 on seeing LEAK of $m_1$), $\Pr[b' = 1 \mid b = 1] = p$. The advantage is still $p$.

</details>

**Exercise 4.** How many rounds $N$ are needed for each estimate $\hat p$ to be within $0.01$ with probability at least $99\%$ according to Theorem 2?

<details markdown="1">
<summary>Answer</summary>

We need $2e^{-2N(0.01)^2} \le 0.01$, i.e. $N \ge \ln(200) / (2 \cdot 10^{-4}) \approx 26{,}492$.

</details>

**Exercise 5 (lab).** Use `estimate_advantage` with `leaky_first_letter_scheme(3)` and `first_letter_adversary()`. Explain the result with Theorem 1.

<details markdown="1">
<summary>Answer</summary>

The estimated advantage is 1. The scheme leaks the first letter, $f(m) = m_1$; the adversary picks "AZZ" and "BZZ", whose first letters differ.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- Security is stated as a game: the adversary picks $m_0, m_1$, receives the encryption of $m_b$, guesses $b$.
- Advantage $\lvert \Pr[b'=1 \mid b=1] - \Pr[b'=1 \mid b=0] \rvert = \lvert 2\Pr[b'=b] - 1 \rvert$.
- Perfect indistinguishability: advantage 0 for every adversary. Leaking any property of the plaintext gives advantage 1.
- Simulation finds attacks but cannot prove security.

</div>

## References

- J. Katz, Y. Lindell. *Introduction to Modern Cryptography*, 3rd ed., CRC Press, 2020, Sections 2.2 and 3.2.
- D. Boneh, V. Shoup. *A Graduate Course in Applied Cryptography*, Chapter 2 (semantic security, attack games).
- S. Goldwasser, S. Micali. "Probabilistic Encryption". *Journal of Computer and System Sciences* 28(2), 1984.
- W. Hoeffding. "Probability Inequalities for Sums of Bounded Random Variables". *Journal of the American Statistical Association* 58, 1963.
