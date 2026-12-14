---
layout: post
title: "Unicity distance and the redundancy of language"
chapter: '02'
order: 5
lang: en
categories:
- chapter02
excerpt: "The redundancy of English, the remaining uncertainty of the key after n ciphertext letters, spurious keys, and the unicity distance n0 = H(K)/D for the ciphers of Chapter 01."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you should be able to:

- define the rate and redundancy of a language;
- prove $H(K \mid C^n) = H(K) + H(P^n) - H(C^n)$ and derive the lower bound $H(K) - nD$;
- define spurious keys and prove the bound on their expected number;
- compute the unicity distance of the shift, substitution, Vigenère and Hill ciphers and compare with experiment.

</div>

## The question

With perfect secrecy, no amount of ciphertext reveals anything. With a short key (every cipher of Chapter 01), Lesson 02.04 says an unbounded attacker wins. The next question: **how many ciphertext letters** are needed for the key to be determined uniquely? Shannon answered with the notion of unicity distance.

## Rate and redundancy

Let $P^n$ be the first $n$ plaintext letters and $\mathcal{P}$ the alphabet.

<div class="textbook-definition" markdown="1">
**Definition 1.** The **rate** of a language $L$ is $r_L = \lim_{n \to \infty} H(P^n)/n$ (bits per letter). The **absolute rate** is $\log_2 \lvert\mathcal{P}\rvert$. The **redundancy** is $D = \log_2\lvert\mathcal{P}\rvert - r_L$.
</div>

For English, $\log_2 26 \approx 4.70$. The single-letter entropy is about $4.18$ bits (Lesson 02.01), but letters are not independent: "Q" is almost always followed by "U", "TH" is often followed by "E". Shannon (1951) had people guess the next letter and estimated the rate of English at roughly 0.6 to 1.3 bits per letter when long context is used. We use the rounded figure $r_L \approx 1.5$, so

$$
D \approx 4.70 - 1.5 = 3.2 \text{ bits per letter},
$$

meaning about 68% of English text is "redundant". Well-compressed data has redundancy close to 0.

## The remaining uncertainty of the key

<div class="textbook-theorem" markdown="1">
**Theorem 1.** For a deterministic cipher whose key $K$ is independent of the plaintext:

$H(K \mid C^n) = H(K) + H(P^n) - H(C^n).$

Hence $H(K \mid C^n) \ge H(K) - n \log_2\lvert\mathcal{P}\rvert + H(P^n)$, and when $H(P^n) \approx n r_L$:

$H(K \mid C^n) \gtrsim H(K) - nD.$
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Knowing $(K, P^n)$ determines $C^n$; knowing $(K, C^n)$ determines $P^n$. Therefore

$H(K, P^n, C^n) = H(K, P^n) = H(K) + H(P^n)$ (by independence), and $H(K, P^n, C^n) = H(K, C^n)$.

So $H(K \mid C^n) = H(K, C^n) - H(C^n) = H(K) + H(P^n) - H(C^n)$. The lower bound follows from $H(C^n) \le n \log_2 \lvert\mathcal{P}\rvert$ (Theorem 1 of Lesson 02.01, ciphertext over the same alphabet).
</div>

$H(K \mid C^n)$ is called the **key equivocation**. The lower bound drops by about $D$ bits per ciphertext letter: each letter gives the attacker about $D$ bits of information about the key.

## Spurious keys and unicity distance

<div class="textbook-definition" markdown="1">
**Definition 2.** For a ciphertext $c$ of length $n$, let $\mathcal{K}(c)$ be the set of keys that decrypt $c$ to a "meaningful" text. The keys in $\mathcal{K}(c)$ other than the true key are **spurious keys**. Let $\bar s_n = \sum_c \Pr[C^n = c]\,(\lvert\mathcal{K}(c)\rvert - 1)$ be the expected number of spurious keys.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 2.** $\bar s_n \ge 2^{H(K \mid C^n)} - 1$. If the key is uniform and $H(P^n) \approx n r_L$, then

$\bar s_n \gtrsim \dfrac{\lvert\mathcal{K}\rvert}{2^{nD}} - 1.$
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Given $C^n = c$, the true key lies in $\mathcal{K}(c)$, so $H(K \mid C^n = c) \le \log_2 \lvert\mathcal{K}(c)\rvert$ (Theorem 1 of Lesson 02.01). Averaging and applying Jensen to the concave $\log_2$:

$H(K \mid C^n) \le \sum_c \Pr[c] \log_2\lvert\mathcal{K}(c)\rvert \le \log_2 \sum_c \Pr[c]\,\lvert\mathcal{K}(c)\rvert = \log_2(\bar s_n + 1).$

Combining with Theorem 1 and $H(K) = \log_2\lvert\mathcal{K}\rvert$ gives the second bound.
</div>

<div class="textbook-definition" markdown="1">
**Definition 3 (Unicity distance).** The unicity distance is the length $n_0$ at which the bound on the expected number of spurious keys reaches 0:

$n_0 = \dfrac{H(K)}{D} \approx \dfrac{\log_2\lvert\mathcal{K}\rvert}{D}.$
</div>

This is a heuristic estimate (the bound in Theorem 2 is a lower bound, and it assumes "encryption behaves like a random function"), but it gives the right order of magnitude.

<div class="textbook-example" markdown="1">
**Example 1.** With $D = 3.2$:

| Cipher | $$\log_2\lvert\mathcal{K}\rvert$$ | $$n_0$$ (letters) |
|---|---|---|
| Shift cipher | 4.70 | 1.5 |
| Hill $$2 \times 2$$ (157 248 keys) | 17.26 | 5.4 |
| Vigenère, 6-letter key | 28.20 | 8.8 |
| Monoalphabetic substitution ($$26!$$ keys) | 88.38 | 27.6 |
| One-time pad, $$n$$-letter message | $$4.70\, n$$ | none |

For the OTP, $H(K) = n\log_2 26$ grows as fast as $n$, so $H(K) - nD$ never reaches 0: there is no unicity distance, as perfect secrecy predicts.
</div>

## Theory and experiment

The unicity distance is about information: after $n_0$ letters there is **in principle** only one plausible key. Practical algorithms usually need more letters because they do not use all the structure of the language.

<div class="textbook-example" markdown="1">
**Example 2 (lab).** Breaking the shift cipher with chi-square (Lesson 01.01) on random excerpts of the sample text, 2000 trials per length:

| Letters $$n$$ | 1 | 2 | 3 | 5 | 8 | 10 | 15 | 20 | 30 |
|---|---|---|---|---|---|---|---|---|---|
| Correct key rate | 0.17 | 0.24 | 0.35 | 0.51 | 0.74 | 0.80 | 0.88 | 0.92 | 0.98 |

$n_0 \approx 1.5$, but chi-square only uses single-letter frequencies, so it needs about 20 to 30 letters. Similarly, for monoalphabetic substitution ($n_0 \approx 28$), the bigram hill climb of Lesson 01.02 needs about 200 letters to read nearly everything.
</div>

~~~python
from lab02_entropy_otp import shift_break_success, unicity_distance, redundancy
import math

print(round(unicity_distance(math.log2(math.factorial(26)), redundancy(1.5)), 1))  # 27.6
print([shift_break_success(n) for n in (2, 10, 30)])  # [0.2425, 0.8005, 0.9845]
~~~

<div class="textbook-statement" markdown="1">
**Design consequence.** A small unicity distance does not mean a cipher is easy to break in practice: AES-128 encrypting English ASCII text (redundancy about $8 - 1.5 = 6.5$ bits per byte) has $n_0 \approx 128 / 6.5 \approx 20$ bytes, so 20 bytes of ciphertext determine the key in principle. AES's security does not rest on missing information but on the fact that **finding** that key takes far too much computation. This is the step to Chapter 03. Conversely, compressing before encrypting lowers $D$ and raises $n_0$, but it does not replace a good cipher.
</div>

## Exercises

**Exercise 1.** Compute the unicity distance of Vigenère with a 12-letter key and of the $3 \times 3$ Hill cipher (the number of invertible $3 \times 3$ matrices modulo 26 is $1\,634\,038\,189\,056$).

<details>
<summary>Answer</summary>

Vigenère with 12 letters: $12 \cdot 4.70 / 3.2 \approx 17.6$ letters. Hill $3\times3$: $\log_2(1.634 \cdot 10^{12}) \approx 40.6$ bits, $n_0 \approx 12.7$ letters.

</details>

**Exercise 2.** If the plaintext is English compressed to a rate of 4.5 bits per letter, how does the unicity distance of monoalphabetic substitution change?

<details>
<summary>Answer</summary>

$D = 4.70 - 4.5 = 0.2$, so $n_0 \approx 88.4 / 0.2 \approx 442$ letters, about 16 times larger.

</details>

**Exercise 3.** Explain why the OTP has no unicity distance, using the identity $H(K \mid C^n) = H(K) + H(P^n) - H(C^n)$ directly.

<details>
<summary>Answer</summary>

For the OTP, $C^n$ is uniform so $H(C^n) = n\log_2 26 = H(K)$. Hence $H(K \mid C^n) = H(P^n) \ge 0$: the key equivocation equals the full entropy of the plaintext and does not drop to 0 while the plaintext is uncertain.

</details>

**Exercise 4.** Using shift_break_success in the lab, find the smallest length at which the correct-key rate exceeds 0.9. Compare with $n_0$.

<details>
<summary>Answer</summary>

About 20 letters (rate 0.92), more than 13 times $n_0 \approx 1.5$. The gap measures how much information the single-letter-frequency breaker wastes.

</details>

## Summary

- The redundancy of English is about 3.2 bits per letter; each ciphertext letter leaks about $D$ bits about the key.
- $H(K \mid C^n) = H(K) + H(P^n) - H(C^n) \gtrsim H(K) - nD$.
- Unicity distance $n_0 = H(K)/D$: 1.5 letters for the shift cipher, about 28 for substitution, none for the OTP.
- Having enough information to determine the key does not mean finding it is fast: modern security rests on computational hardness.

## References

- C. E. Shannon. "Communication Theory of Secrecy Systems". *Bell System Technical Journal* 28(4), 1949.
- C. E. Shannon. "Prediction and Entropy of Printed English". *Bell System Technical Journal* 30(1), 1951.
- D. R. Stinson, M. B. Paterson. *Cryptography: Theory and Practice*, 4th ed., CRC Press, 2018, section on spurious keys and unicity distance.
