---
layout: post
title: "Shannon entropy and uncertainty"
chapter: '02'
order: 1
lang: en
categories:
- chapter02
excerpt: "Entropy measures the uncertainty of a random variable in bits; joint and conditional entropy, mutual information and min-entropy, with examples from English letters and passwords."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you should be able to:

- compute the entropy of a discrete distribution and explain it as "the average number of bits needed to describe it";
- prove $0 \le H(X) \le \log_2 \lvert \mathcal{X} \rvert$ and recognize when equality holds;
- compute joint entropy, conditional entropy and mutual information, and use the chain rule;
- distinguish Shannon entropy from min-entropy when evaluating keys and passwords.

</div>

## Opening Problem

Two 8-character passwords have the same length, yet one is drawn uniformly at random while the other comes from human habits (birthdates or dictionary words). Equal bit length never guarantees equal unpredictability.

**Question:** How do we quantify the uncertainty of a key or random source in bits (Shannon entropy), and why does cryptography usually demand *min-entropy* $H_\infty$ rather than average entropy alone?

## Intuition and Exploration

Shannon entropy $H(X)$ measures the average number of yes/no questions needed to learn $X$, whereas min-entropy $H_\infty(X) = -\log_2 \max_x \Pr[X=x]$ measures the difficulty of the attacker's **single best guess**. If one outcome has probability $1/2$, Shannon entropy can still be huge while an attacker wins on the very first guess $50\%$ of the time.

### Uncertainty measured in bits

Chapter 01 showed that every classical cipher falls because the ciphertext retains information about the plaintext. To say precisely "how much information is retained", Shannon (1948) introduced a quantity: **entropy**.

The idea: an event of probability $p$ carries a "surprise" of $\log_2(1/p)$ bits. A fair coin landing tails: 1 bit of surprise. Guessing a random letter out of 26: $\log_2 26 \approx 4.70$ bits. Entropy is the average surprise.

<div class="textbook-definition" markdown="1">
**Definition 1 (Entropy).** Let $X$ be a discrete random variable with values in a finite set $\mathcal{X}$ and $p(x) = \Pr[X = x]$. The entropy of $X$ is

$H(X) = -\sum_{x \in \mathcal{X}} p(x) \log_2 p(x),$

with the convention $0 \log_2 0 = 0$. The unit is the bit.
</div>

<div class="textbook-example" markdown="1">
**Example 1.**

- Fair coin: $H = 1$ bit. A coin landing heads with probability $0.9$: $H = -0.9\log_2 0.9 - 0.1\log_2 0.1 \approx 0.469$ bits.
- Fair die: $H = \log_2 6 \approx 2.585$ bits.
- Distribution $(1/2, 1/4, 1/4)$: $H = \tfrac12 \cdot 1 + \tfrac14 \cdot 2 + \tfrac14 \cdot 2 = 1.5$ bits. The codewords 0, 10, 11 use exactly 1.5 bits per symbol on average.
- English letters with the frequency table of Lesson 01.02: $H \approx 4.18$ bits, less than $\log_2 26 \approx 4.70$ because letters are not equally likely. The estimate from the lab's sample text (1170 letters) is $4.09$ bits.
</div>

The third example shows the operational meaning: by Shannon's source coding theorem, $H(X)$ is the minimum average number of bits needed to encode values of $X$ without loss (averaged over many samples).

## Formal Definitions and Main Results

### Bounds on entropy

<div class="textbook-theorem" markdown="1">
**Theorem 1.** For every $X$ with values in a finite $\mathcal{X}$:

$0 \le H(X) \le \log_2 \lvert \mathcal{X} \rvert.$

$H(X) = 0$ if and only if $X$ is constant; $H(X) = \log_2 \lvert \mathcal{X} \rvert$ if and only if $X$ is uniform on $\mathcal{X}$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Left side: each term $-p \log_2 p \ge 0$ for $0 \le p \le 1$, with equality only for $p \in \{0, 1\}$; the sum is 0 when every probability is 0 or 1, that is, $X$ is constant.

Right side: $\log_2$ is concave, so by Jensen's inequality, summing over $x$ with $p(x) > 0$,

$H(X) = \sum_x p(x) \log_2 \dfrac{1}{p(x)} \le \log_2 \sum_x p(x) \cdot \dfrac{1}{p(x)} \le \log_2 \lvert \mathcal{X} \rvert.$

Equality in Jensen holds when $1/p(x)$ is constant on the support, and the last inequality is an equality when the support is all of $\mathcal{X}$. So equality holds if and only if $X$ is uniform.
</div>

Consequence for cryptography: an $n$-bit key has at most $n$ bits of entropy, and reaches $n$ bits only when chosen uniformly. A 128-bit key derived from an 8-letter lowercase password has at most $8 \log_2 26 \approx 37.6$ bits of entropy.

### Joint and conditional entropy, mutual information

<div class="textbook-definition" markdown="1">
**Definition 2.** Let $(X, Y)$ have joint distribution $p(x, y)$.

- Joint entropy: $H(X, Y) = -\sum_{x, y} p(x, y) \log_2 p(x, y)$.
- Conditional entropy: $H(X \mid Y) = \sum_y p(y)\, H(X \mid Y = y)$, where $H(X \mid Y = y)$ is the entropy of the conditional distribution $p(x \mid y)$.
- Mutual information: $I(X; Y) = H(X) - H(X \mid Y)$.
</div>

$H(X \mid Y)$ is the uncertainty left about $X$ once $Y$ is known; $I(X; Y)$ is the amount of information $Y$ gives about $X$.

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Chain rule; conditioning does not increase entropy).**

1. $H(X, Y) = H(Y) + H(X \mid Y)$.
2. $I(X; Y) = H(X) + H(Y) - H(X, Y) = I(Y; X) \ge 0$, so $H(X \mid Y) \le H(X)$.
3. $I(X; Y) = 0$ if and only if $X$ and $Y$ are independent.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** (1) Since $p(x, y) = p(y) p(x \mid y)$, we have $-\log_2 p(x, y) = -\log_2 p(y) - \log_2 p(x \mid y)$; taking expectations under $p(x, y)$ gives $H(X, Y) = H(Y) + H(X \mid Y)$.

(2) The first identity follows from (1). To show $I \ge 0$, write

$-I(X; Y) = \sum_{x, y} p(x, y) \log_2 \dfrac{p(x) p(y)}{p(x, y)} \le \log_2 \sum_{x, y} p(x) p(y) \le 0,$

by Jensen (sums over pairs with $p(x, y) > 0$).

(3) Equality holds if and only if $p(x) p(y) / p(x, y)$ is constant on the pairs with $p(x,y) > 0$ and these pairs cover the whole product of values; together with the sums being 1, this means $p(x, y) = p(x) p(y)$ for every pair.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (weather forecast).** $X$ is "rain" or "sun", $Y$ is the forecast, with joint distribution:

| | Forecast rain | Forecast sun |
|---|---|---|
| Rain | 0.20 | 0.05 |
| Sun | 0.10 | 0.65 |

$H(X) = h(0.25) \approx 0.811$ bits, $H(X \mid Y) \approx 0.535$ bits, so the forecast gives $I(X; Y) \approx 0.276$ bits of information about the weather. Here $h(q) = -q\log_2 q - (1-q)\log_2(1-q)$ is the entropy of a biased bit.
</div>

<div class="textbook-example" markdown="1">
**Example 3 (how much does the ciphertext leak?).** A message $M$ is "HI", "NO" or "OK" with probabilities $1/2, 1/4, 1/4$, so $H(M) = 1.5$ bits. Encrypt with the shift cipher, one uniform key for both letters. The ciphertext keeps the difference between the two letters: "HI" and "NO" have difference $+1$, "OK" has difference $-4$.

- Seeing difference $-4$ (probability $1/4$): certainly "OK".
- Seeing difference $+1$ (probability $3/4$): "HI" with probability $2/3$, "NO" with probability $1/3$.

$H(M \mid C) = \tfrac34 \cdot h(1/3) \approx 0.689$ bits, so the ciphertext leaks $I(M; C) \approx 0.811$ bits, more than half the information. With a one-time pad instead (a separate key per letter), the lab computes $H(M \mid C) = 1.5$ bits and $I(M; C) = 0$. Lesson 02.02 turns this into a definition.
</div>

~~~python
from fractions import Fraction
from lab02_entropy_otp import (joint_message_ciphertext, conditional_entropy,
                               mutual_information, shift_word, vigenere_otp, all_letter_keys)

prior = {"HI": Fraction(1, 2), "NO": Fraction(1, 4), "OK": Fraction(1, 4)}
for keys, enc in [(list(range(26)), shift_word), (all_letter_keys(2), vigenere_otp)]:
    j = {mc: float(p) for mc, p in joint_message_ciphertext(prior, keys, enc).items()}
    print(round(conditional_entropy(j), 3), round(mutual_information(j), 3))
# 0.689 0.811
# 1.5 0.0
~~~

### Min-entropy: the measure for guessers

Shannon entropy measures average uncertainty. An attacker guessing a key cares about the **best single guess**.

<div class="textbook-definition" markdown="1">
**Definition 3 (Min-entropy).** $H_\infty(X) = -\log_2 \max_x p(x)$. A one-shot guesser wins with probability exactly $2^{-H_\infty(X)}$.
</div>

Always $H_\infty(X) \le H(X)$, with equality when $X$ is uniform. The gap can be huge: suppose 1% of users pick the password "123456" and the rest choose uniformly among $2^{60}$ passwords. Then $H(X) \approx 59.5$ bits but $H_\infty(X) = \log_2 100 \approx 6.6$ bits: one guess of "123456" breaks 1% of accounts. This is why standards for entropy sources (such as NIST SP 800-90B) use min-entropy.

<div class="textbook-example" markdown="1">
**Example 4 (passwords).** 8 lowercase letters chosen uniformly: $8 \log_2 26 \approx 37.6$ bits. 4 words chosen uniformly from the 7776-word Diceware list: $4 \log_2 7776 \approx 51.7$ bits. These numbers hold only when the choice is truly random; passwords people make up have much lower min-entropy.
</div>

## Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (Comparing $H(X)$ and $H_\infty(X)$ on a skewed source).** Suppose $X$ takes value $0$ with probability $1/2$, and is uniform over $2^{16}$ other values with probability $2^{-17}$ each. Then:

$$
H(X) = \frac{1}{2} \cdot 1 + 2^{16} \cdot 2^{-17} \cdot 17 = 0.5 + 8.5 = 9 \text{ bits},
$$

yet $H_\infty(X) = -\log_2(1/2) = 1$ bit! Guessing $X = 0$ succeeds $50\%$ of the time, proving that high Shannon entropy alone does not guarantee key security.
</div>

## Applications

**NIST SP 800-90B** mandates **min-entropy** when certifying hardware noise sources (TRNGs) in CPUs, smart cards, and HSMs, determining how many raw noise bits must be harvested and conditioned by a randomness extractor to yield a truly uniform 128- or 256-bit key.

## Exercises and Extensions

### Tier 1: Computational

**Exercise 1.** Compute both Shannon entropy $H(X)$ and min-entropy $H_\infty(X)$ for a random variable $X$ with distribution $(1/2, 1/4, 1/8, 1/8)$.

<details markdown="1">
<summary>Solution</summary>

$H(X) = \frac{1}{2}(1) + \frac{1}{4}(2) + \frac{1}{8}(3) + \frac{1}{8}(3) = 1.75$ bits. Min-entropy is $H_\infty(X) = -\log_2(1/2) = 1$ bit.

</details>

### Tier 2: Conceptual

**Exercise 2.** What does mutual information $I(M; C) = H(M) - H(M \mid C) = 0$ signify for an encryption scheme with plaintext $M$ and ciphertext $C$?

<details markdown="1">
<summary>Solution</summary>

$I(M; C) = 0$ means $H(M \mid C) = H(M)$: observing the ciphertext $C$ reveals zero information about $M$, i.e., $M$ and $C$ are statistically independent—the exact information-theoretic characterization of perfect secrecy.

</details>

### Tier 3: Analytical & Proofs

**Exercise 3.** Prove that $H_\infty(X) \le H(X)$ for every discrete random variable $X$ on a finite alphabet.

<details markdown="1">
<summary>Solution</summary>

Let $p_{\max} = \max_x p(x)$. For every $x$ with $p(x) > 0$, $p(x) \le p_{\max} \Rightarrow -\log_2 p(x) \ge -\log_2 p_{\max} = H_\infty(X)$. Multiplying by $p(x)$ and summing over $x$ yields $H(X) = \sum_x p(x)(-\log_2 p(x)) \ge H_\infty(X)$.

</details>

### Tier 4: Comparative & Critical Thinking

**Exercise 4.** A user creates a passphrase by picking 4 independent uniform words from a 2048-word Diceware list. Compare its min-entropy with a uniform 8-character alphanumeric password (62 characters: `a-z, A-Z, 0-9`).

<details markdown="1">
<summary>Solution</summary>

The 4-word Diceware passphrase has $2048^4 = 2^{44}$ possibilities ($H_\infty = 44$ bits), versus $62^8 \approx 2^{47.6}$ ($47.6$ bits) for 8 alphanumeric characters. Moving to 5 Diceware words ($55$ bits) is both easier to memorize and far stronger.

</details>

### Tier 5: Exploratory

**Exercise 5.** Explain why data compression (ZIP/gzip) is governed by Shannon entropy $H(X)$ whereas cryptographic key generation is governed by min-entropy $H_\infty(X)$, connecting to Shannon's source coding theorem.

**Additional Practice.**

**Exercise 1.** Compute the entropy of the sum of two fair dice.

<details markdown="1">
<summary>Answer</summary>

The sum $s = 2..12$ has probabilities $1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1$ over 36. $H = \sum \frac{n_s}{36} \log_2 \frac{36}{n_s} \approx 3.274$ bits, less than the entropy of the pair $(d_1, d_2)$, $2 \log_2 6 \approx 5.170$ bits: adding loses information.

</details>

**Exercise 2.** Prove $H(X, Y) \le H(X) + H(Y)$, with equality if and only if $X, Y$ are independent.

<details markdown="1">
<summary>Answer</summary>

By Theorem 2, $H(X) + H(Y) - H(X, Y) = I(X; Y) \ge 0$, with equality if and only if they are independent.

</details>

**Exercise 3.** $X$ is a uniform bit, $K$ a uniform bit independent of $X$, $Y = X \oplus K$. Compute $H(Y)$, $H(X \mid Y)$, $I(X; Y)$. What if $K$ is 0 with probability $0.9$?

<details markdown="1">
<summary>Answer</summary>

$Y$ is uniform so $H(Y) = 1$. For each $y$, $X = y \oplus K$ is uniform, so $H(X \mid Y) = 1$ and $I = 0$. If $\Pr[K = 0] = 0.9$: $Y$ is still uniform (because $X$ is), and given $Y = y$, $X$ equals $y$ with probability 0.9, so $H(X \mid Y) = h(0.9) \approx 0.469$ and $I \approx 0.531$ bits: a biased key leaks information.

</details>

**Exercise 4.** A faulty 128-bit key generator returns the all-zero key with probability $1/2$ and a uniform key otherwise. Compute $H$ and $H_\infty$ of the key. Which one reflects the danger?

<details markdown="1">
<summary>Answer</summary>

$\Pr[\text{key } 0] = 1/2 + 2^{-129}$, every other key $2^{-129}$. $H \approx \tfrac12 \cdot 1 + \tfrac12 \cdot 129 = 65$ bits, while $H_\infty \approx 1$ bit. The attacker tries key 0 first and wins half the time: min-entropy reflects the danger.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- $H(X) = -\sum p \log_2 p$ measures average uncertainty; $0 \le H(X) \le \log_2 \lvert\mathcal{X}\rvert$, maximal when uniform.
- $H(X, Y) = H(Y) + H(X \mid Y)$; knowing more never increases uncertainty; $I(X;Y) = 0$ if and only if independent.
- The shift cipher on two letters leaks more than half the information about the message; the one-time pad leaks nothing.
- When evaluating keys and passwords, use min-entropy.

</div>

## References

- C. E. Shannon. "A Mathematical Theory of Communication". *Bell System Technical Journal* 27, 1948.
- T. M. Cover, J. A. Thomas. *Elements of Information Theory*, 2nd ed., Wiley, 2006, chapter 2.
- D. R. Stinson, M. B. Paterson. *Cryptography: Theory and Practice*, 4th ed., CRC Press, 2018.
- NIST SP 800-90B. *Recommendation for the Entropy Sources Used for Random Bit Generation*, 2018.
