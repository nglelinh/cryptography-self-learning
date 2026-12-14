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

## Monoalphabetic substitution

<div class="textbook-definition" markdown="1">
**Definition 1 (Monoalphabetic substitution cipher).** The key is a permutation $\pi$ of the alphabet $\{A, \dots, Z\}$, chosen uniformly among the $26!$ permutations. Encryption replaces each letter $m_i$ by $\pi(m_i)$; decryption replaces each letter $c_i$ by $\pi^{-1}(c_i)$.
</div>

The shift cipher ($\pi(x) = x + k$) and the affine cipher ($\pi(x) = ax + b$) are special cases. The number of keys is

$$
26! = 403{,}291{,}461{,}126{,}605{,}635{,}584{,}000{,}000 \approx 4.03 \cdot 10^{26} \approx 2^{88.4},
$$

too many for exhaustive search even with today's computers (compare the table in Lesson 00.02). Yet this is the classic example showing that a large key space is not enough.

## The weakness: frequencies are preserved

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

## Breaking by hand

The traditional procedure, for an English ciphertext a few hundred letters long:

1. Count single-letter frequencies. The most frequent letter is almost certainly E, the second is often T.
2. Find common bigrams and trigrams: TH, HE, IN, ER, AN; THE, AND, ING. The most common trigram starting with the letter guessed as T is usually THE, which gives H.
3. Look for doubled letters (SS, EE, TT, LL) and short words if spaces remain.
4. Fill the known letters into the ciphertext; half-finished words suggest the missing letters.

<div class="textbook-example" markdown="1">
**Example 1 (lab).** The 1170-letter sample in `labs/chapter01/english.py` is encrypted with a random permutation. The six most frequent cipher letters are W (182 times), O (132), U (93), X (87), H (79), Z (79). In the plaintext the six most frequent letters are E (182), T (132), S (93), A (87), O (79), H (79). Matching by frequency rank gets W = E and O = T right at once; letters in the middle of the table have close frequencies and are easily mismatched (in this passage S is third, whereas the English table puts S eighth).

Matching by frequency rank alone, the decryption gets **28%** of the letters right: "TNEATFLGIWAEUSETYSRT...". Not readable yet, but a good starting point.
</div>

## Automatic breaking: hill climbing with bigram statistics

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

## Homophonic ciphers and their limits

One way to resist frequency analysis is a **homophonic cipher**: each plain letter has several cipher symbols, the number proportional to its frequency (E has about 12 symbols, Z has 1), and encryption picks one of them at random. The cipher symbols then have nearly equal frequencies. But bigram structure remains: Q's symbol is almost always followed by one of U's symbols, and E's symbols share the same "neighbours". The Zodiac Z340 cipher, a homophonic cipher with an extra transposition, was solved in 2020 with exactly these statistical techniques combined with computer search.

## Exercises

**Exercise 1.** How many substitution keys leave no letter fixed ($\pi(x) \ne x$ for every $x$)? Give the ratio to $26!$.

<details>
<summary>Answer</summary>

That is the number of derangements $D_{26} = 26! \sum_{j=0}^{26} (-1)^j / j!$, approximately $26!/e$. The ratio is about $1/e \approx 0.368$.

</details>

**Exercise 2.** Decrypt by hand (substitution, spaces kept): "ZIT JXOEA WKGVF YGB PXDHL GSTK ZIT CQMN RGU". Hint: a three-letter word appears twice.

<details>
<summary>Answer</summary>

"ZIT" appears twice, guess THE: Z = T, I = H, T = E. The sentence is "THE QUICK BROWN FOX JUMPS OVER THE LAZY DOG" (a sentence containing all 26 letters, so frequencies help little; you must rely on word structure).

</details>

**Exercise 3.** Prove that the composition of two substitution ciphers is a substitution cipher. Does encrypting twice make the adversary's job harder?

<details>
<summary>Answer</summary>

The composition of two permutations $\pi_2 \circ \pi_1$ is a permutation. No: the adversary breaks the composed permutation directly by frequency analysis, exactly as for a single encryption.

</details>

**Exercise 4 (lab).** Run `hill_climb` on the first 200, 100 and 50 letters of the sample instead of the whole passage. How does the fraction of correct letters change? Explain.

<details>
<summary>Answer</summary>

In one experiment with 5 random keys: 200 letters still give about 93% correct letters; 100 letters give only 3% to 45%; around 50 letters the result is essentially unreadable. With few letters the bigram counts are small and noisy, and many wrong keys score as high as or higher than the right one. Lesson 02.05 (unicity distance) tells roughly how many letters are needed for the right plaintext to be unique; that number (a few dozen letters) is a theoretical limit, and a concrete algorithm such as hill climbing needs more.

</details>

## Summary

- The substitution cipher has $26! \approx 2^{88}$ keys but preserves single-letter and bigram frequencies.
- Frequency rank gives a starting point; hill climbing with a bigram score recovers almost all of the plaintext; rare letters may remain wrong.
- Homophonic ciphers flatten single-letter frequencies but cannot erase bigram structure.

## References

- J. Katz, Y. Lindell. *Introduction to Modern Cryptography*, 3rd ed., CRC Press, 2020, Section 1.3.
- C. Paar, J. Pelzl. *Understanding Cryptography*, Springer, 2010, Section 1.2.
- R. Lewand. *Cryptological Mathematics*, MAA, 2000 (English letter frequency table).
- T. Jakobsen. "A Fast Method for Cryptanalysis of Substitution Ciphers". *Cryptologia* 19(3), 1995.
- D. Oranchak, S. Blankenship, J. Van Eycke. Solution of the Zodiac Z340 cipher, announced December 2020.
