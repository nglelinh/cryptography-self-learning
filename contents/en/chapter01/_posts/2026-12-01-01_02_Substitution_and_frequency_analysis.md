---
layout: post
title: "Monoalphabetic substitution and frequency analysis"
chapter: '01'
order: 2
lang: en
categories:
- chapter01
excerpt: "The substitution cipher has 26! keys but preserves letter frequencies; frequency analysis finds the common letters, and hill climbing with bigram statistics recovers almost all of the plaintext."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- define the monoalphabetic substitution cipher and compute the size of its key space;
- prove that substitution preserves the frequency histogram (only the bar labels change);
- use letter, bigram and common-word frequencies to break the cipher by hand;
- describe the hill-climbing algorithm for automatic breaking and explain the letters still wrong;
- explain why homophonic ciphers flatten single-letter frequencies but still leak structure.

</div>

## Opening Problem

To escape the tiny 26-key space of the shift cipher, the natural upgrade is allowing any permutation of the 26 letters: the key space explodes to $26! \approx 4 \times 10^{26} \approx 2^{88.4}$, far beyond manual brute force. Yet monoalphabetic substitution falls effortlessly to pencil-and-paper cryptanalysis.

**Question:** Why does a cipher with $26!$ keys collapse under frequency analysis, and how can we automate breaking it with hill climbing over bigram statistics?

## Intuition and Exploration

A monoalphabetic substitution merely relabels letters without altering the underlying statistical fingerprint of the language: `E` remains the most frequent symbol and `TH` the most frequent bigram. Scoring candidate permutations by bigram log-likelihood turns cryptanalysis into a clean discrete optimization problem.

### The weakness: frequencies are preserved

<div class="textbook-theorem" markdown="1">
**Proposition 1.** Let $O_x(t)$ be the number of occurrences of letter $x$ in a text $t$. For every key $\pi$ and every letter $x$: $O_{\pi(x)}(\mathsf{Enc}_\pi(m)) = O_x(m)$. Likewise, the number of occurrences of the bigram $xy$ in $m$ equals the number of occurrences of $\pi(x)\pi(y)$ in the ciphertext.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Position $i$ of the ciphertext is $\pi(x)$ if and only if position $i$ of the plaintext is $x$, since $\pi$ is a bijection. Counting both sides over $i$ gives the first equality. Applying it to two consecutive positions gives the second.
</div>

In other words, the frequency histogram of the ciphertext is that of the plaintext with the bars relabelled. In English, E is about 12.7%, T about 9.1%, A about 8.2%, O about 7.5%, while J, Q, X, Z are all below 0.2%.

<div class="textbook-statement" markdown="1">
**General rule.** Every cipher that always turns a fixed plain letter into the same cipher letter (under the same key) leaks the plaintext frequencies, however large the key space.
</div>

## Formal Definitions and Main Results

### Monoalphabetic substitution

<div class="textbook-definition" markdown="1">
**Definition 1 (Monoalphabetic substitution cipher).** The key is a permutation $\pi$ of the alphabet $\{A, \dots, Z\}$, chosen uniformly among the $26!$ permutations. Encryption replaces each letter $m_i$ by $\pi(m_i)$; decryption replaces each letter $c_i$ by $\pi^{-1}(c_i)$.
</div>

The shift cipher ($\pi(x) = x + k$) and the affine cipher ($\pi(x) = ax + b$) are special cases. The number of keys is

$$
26! = 403{,}291{,}461{,}126{,}605{,}635{,}584{,}000{,}000 \approx 4.03 \cdot 10^{26} \approx 2^{88.4},
$$

too many for exhaustive search even with today's computers (compare the table in Lesson 00.02). Yet this is the classic example showing that a large key space is not enough.

### Homophonic ciphers and their limits

One way to resist frequency analysis is a **homophonic cipher**: each plain letter has several cipher symbols, the number proportional to its frequency (E has about 12 symbols, Z has 1), and encryption picks one of them at random. The cipher symbols then have nearly equal frequencies. But bigram structure remains: Q's symbol is almost always followed by one of U's symbols, and E's symbols share the same "neighbours". The Zodiac Z340 cipher, a homophonic cipher with an extra transposition, was solved in 2020 with exactly these statistical techniques combined with computer search.

## Worked Examples and Computation

### Breaking by hand

The traditional procedure, for an English ciphertext a few hundred letters long:

1. Count single-letter frequencies. The most frequent letter is almost certainly E, the second is often T.
2. Find common bigrams and trigrams: TH, HE, IN, ER, AN; THE, AND, ING. The most common trigram starting with the letter guessed as T is usually THE, which gives H.
3. Look for doubled letters (SS, EE, TT, LL) and short words if spaces remain.
4. Fill the known letters into the ciphertext; half-finished words suggest the missing letters.

<div class="textbook-example" markdown="1">
**Example 1 (lab).** The 1170-letter sample in `labs/chapter01/english.py` is encrypted with a random permutation. The six most frequent cipher letters are W (182 times), O (132), U (93), X (87), H (79), Z (79). In the plaintext the six most frequent letters are E (182), T (132), S (93), A (87), O (79), H (79). Matching by frequency rank gets W = E and O = T right at once; letters in the middle of the table have close frequencies and are easily mismatched (in this passage S is third, whereas the English table puts S eighth).

Matching by frequency rank alone, the decryption gets **28%** of the letters right: "TNEATFLGIWAEUSETYSRT...". Not readable yet, but a good starting point.
</div>

### Automatic breaking: hill climbing with bigram statistics

A computer can do steps 2–4 by optimising a score that measures how "English-like" a text is.

<div class="textbook-definition" markdown="1">
**Definition 2 (Bigram score).** From an English training text, estimate $P(y \mid x)$, the probability that letter $y$ immediately follows letter $x$ (adding 1 to every count so no probability is 0). The score of a trial decryption $t = t_1 \dots t_n$ is

$S(t) = \sum_{i=1}^{n-1} \log P(t_{i+1} \mid t_i).$
</div>

The hill-climbing algorithm: start from the frequency-rank key; repeat many times: swap two letters of the key, keep the swap if the score increases, undo it otherwise. The algorithm can get stuck at a local maximum, so we restart a few times from slightly shuffled keys and keep the best result.

A trick for speed: by Proposition 1, count once the occurrences $N_{ab}$ of each **cipher** bigram $(a, b)$; then the score of key $\pi$ is $\sum_{a,b} N_{ab} \log P(\pi^{-1}(b) \mid \pi^{-1}(a))$, i.e. 676 terms instead of decrypting the whole text again.

<div class="textbook-example" markdown="1">
**Example 2 (lab, continued).** The training text is a different passage (about weather, about 1100 letters). After hill climbing the decryption gets **99%** of the letters right: "THESTUDYOFSECRETWRITINGISVERYOLDSOLDIERSMERCHANTS...". The letters still wrong are J, K, X: in the plaintext they occur only 2, 7 and 5 times, so swapping them barely changes the score. A reader fixes them in seconds.
</div>

~~~python
import random
from english import SAMPLE_TEXT, clean
from lab01_caesar_freq import (random_key, subst_encrypt, subst_decrypt,
                               frequency_guess, hill_climb, accuracy)

plain = clean(SAMPLE_TEXT)
rng = random.Random(1)
key = random_key(rng)
c = subst_encrypt(plain, key)
g = frequency_guess(c)
print(accuracy(subst_decrypt(c, g), plain))    # 0.28
k = hill_climb(c, g, rng)
print(accuracy(subst_decrypt(c, k), plain))    # 0.99
~~~

## Applications

The downfall of monoalphabetic substitution motivated Shannon's **confusion and diffusion** principle: local substitution (like AES's S-box) must be coupled with multi-byte diffusion across rounds to erase statistical structure. In data science and NLP, bigram/trigram permutation scoring directly anticipates Markov language models.

## Exercises and Extensions

### Tier 1: Computational

**Exercise 1.** Estimate $\log_2(26!)$ using Stirling's approximation $\ln(n!) \approx n\ln n - n$ and compare it with DES's key space ($2^{56}$).

<details markdown="1">
<summary>Solution</summary>

$\ln(26!) \approx 26\ln 26 - 26 \approx 58.7$, so $\log_2(26!) \approx 58.7 / \ln 2 \approx 84.7$ (exact value $88.38$ bits)—billions of times larger than DES's 56-bit key space, yet trivially broken via language statistics.

</details>

### Tier 2: Conceptual

**Exercise 2.** Why are single-letter frequencies alone often insufficient to determine the full substitution table on a short 60-letter ciphertext, and what extra cues narrow it down fastest?

<details markdown="1">
<summary>Solution</summary>

On short texts, empirical letter counts fluctuate widely around English averages, swapping letters with similar rates (`T, A, O, I, N, S`). Adding bigrams (`TH`, `HE`, `IN`), trigrams (`THE`), doubled letters (`LL`, `EE`), and single-letter words (`A`, `I`) locks down the mapping rapidly.

</details>

### Tier 3: Analytical & Proofs

**Exercise 3.** In hill-climbing attacks on substitution ciphers, why do we maximize $\sum_i \log P(m_{i+1} \mid m_i)$ instead of $\prod_i P(m_{i+1} \mid m_i)$, and why are random restarts needed?

<details markdown="1">
<summary>Solution</summary>

Taking logarithms turns a product of tiny probabilities (which underflows floating-point arithmetic to $0$) into a numerically stable sum. Because greedy hill climbing only accepts improving swaps, it gets trapped in local maxima; random restarts (or simulated annealing) recover the global maximum.

</details>

### Tier 4: Comparative & Critical Thinking

**Exercise 4.** A homophonic cipher assigns multiple ciphertext symbols to frequent letters (e.g., 12 symbols for `E`, 1 for `Z`) to flatten single-symbol frequencies. What statistical weakness remains?

<details markdown="1">
<summary>Solution</summary>

Even with flat *monogram* frequencies, *bigram* and contextual correlations survive: any symbol encoding `Q` is almost always followed by one encoding `U`. Bigram analysis and Hidden Markov Models still break homophonic ciphers given enough ciphertext.

</details>

### Tier 5: Exploratory

**Exercise 5.** Look up the 2020 solution of the **Zodiac 340** cipher (which combined homophonic substitution with a diagonal transposition) and describe how n-gram scoring software helped crack it after 51 years.

**Additional Practice.**

**Exercise 1.** How many substitution keys leave no letter fixed ($\pi(x) \ne x$ for every $x$)? Give the ratio to $26!$.

<details markdown="1">
<summary>Answer</summary>

That is the number of derangements $D_{26} = 26! \sum_{j=0}^{26} (-1)^j / j!$, approximately $26!/e$. The ratio is about $1/e \approx 0.368$.

</details>

**Exercise 2.** Decrypt by hand (substitution, spaces kept): "ZIT JXOEA WKGVF YGB PXDHL GSTK ZIT CQMN RGU". Hint: a three-letter word appears twice.

<details markdown="1">
<summary>Answer</summary>

"ZIT" appears twice, guess THE: Z = T, I = H, T = E. The sentence is "THE QUICK BROWN FOX JUMPS OVER THE LAZY DOG" (a sentence containing all 26 letters, so frequencies help little; you must rely on word structure).

</details>

**Exercise 3.** Prove that the composition of two substitution ciphers is a substitution cipher. Does encrypting twice make the adversary's job harder?

<details markdown="1">
<summary>Answer</summary>

The composition of two permutations $\pi_2 \circ \pi_1$ is a permutation. No: the adversary breaks the composed permutation directly by frequency analysis, exactly as for a single encryption.

</details>

**Exercise 4 (lab).** Run `hill_climb` on the first 200, 100 and 50 letters of the sample instead of the whole passage. How does the fraction of correct letters change? Explain.

<details markdown="1">
<summary>Answer</summary>

In one experiment with 5 random keys: 200 letters still give about 93% correct letters; 100 letters give only 3% to 45%; around 50 letters the result is essentially unreadable. With few letters the bigram counts are small and noisy, and many wrong keys score as high as or higher than the right one. Lesson 02.05 (unicity distance) tells roughly how many letters are needed for the right plaintext to be unique; that number (a few dozen letters) is a theoretical limit, and a concrete algorithm such as hill climbing needs more.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- The substitution cipher has $26! \approx 2^{88}$ keys but preserves single-letter and bigram frequencies.
- Frequency rank gives a starting point; hill climbing with a bigram score recovers almost all of the plaintext; rare letters may remain wrong.
- Homophonic ciphers flatten single-letter frequencies but cannot erase bigram structure.

</div>

## References

- J. Katz, Y. Lindell. *Introduction to Modern Cryptography*, 3rd ed., CRC Press, 2020, Section 1.3.
- C. Paar, J. Pelzl. *Understanding Cryptography*, Springer, 2010, Section 1.2.
- R. Lewand. *Cryptological Mathematics*, MAA, 2000 (English letter frequency table).
- T. Jakobsen. "A Fast Method for Cryptanalysis of Substitution Ciphers". *Cryptologia* 19(3), 1995.
- D. Oranchak, S. Blankenship, J. Van Eycke. Solution of the Zodiac Z340 cipher, announced December 2020.
