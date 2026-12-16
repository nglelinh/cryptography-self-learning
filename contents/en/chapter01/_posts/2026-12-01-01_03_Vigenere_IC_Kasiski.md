---
layout: post
title: "Vigenère, the index of coincidence and Kasiski's method"
chapter: '01'
order: 3
lang: en
categories:
- chapter01
excerpt: "The Vigenère cipher uses a keyword to shift each letter differently; Kasiski's method and the index of coincidence find the key length, after which each column is just a shift cipher."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- encrypt and decrypt with the Vigenère cipher;
- define the index of coincidence (IC) and compute its expected value for English and for random text;
- use Kasiski's method and the IC to find the key length;
- recover each key letter with a chi-squared statistic on each column;
- explain why a repeating key is the weakness, and what happens when the key is as long as the plaintext.

</div>

## Opening Problem

For over three centuries, the Vigenère cipher was hailed as *le chiffre indéchiffrable* (the indecipherable cipher) because a single plaintext letter like `E` encrypts to different ciphertext letters depending on position, flattening overall frequencies. Yet the periodic repetition of the key hides a fatal crack that splits decryption into two clean steps.

**Question:** How can we detect the key length $L$ of a Vigenère cipher using the Kasiski test and the Index of Coincidence (IC), and then recover each key letter independently?

## Intuition and Exploration

A repeating key of length $L$ means positions separated by multiples of $L$ are encrypted with the *exact same shift cipher*. The Index of Coincidence measures the probability that two random letters in a string match: English (and any shift of it) has $\mathrm{IC} \approx 0.065$, whereas uniform random text has $\mathrm{IC} \approx 1/26 \approx 0.0385$. Splitting the ciphertext into $L$ columns causes the average column IC to spike back to $0.065$.

## Formal Definitions and Main Results

### The Vigenère cipher

Monoalphabetic substitution fails because a plain letter always becomes the same cipher letter. A **polyalphabetic** cipher changes the substitution with the position. The Vigenère cipher is the simplest form: a keyword chooses the shift for each position.

<div class="textbook-definition" markdown="1">
**Definition 1 (Vigenère cipher).** The key is a string $k = k_0 k_1 \dots k_{L-1}$ of $L$ letters ($L$ is the key length or period). For a plaintext $m_0 m_1 \dots$ (indexed from 0):

$c_i = (m_i + k_{i \bmod L}) \bmod 26, \qquad m_i = (c_i - k_{i \bmod L}) \bmod 26.$

With $L = 1$ we get the shift cipher back.
</div>

<div class="textbook-example" markdown="1">
**Example 1.** Plaintext "ATTACKATDAWN", key "LEMON":

| Plaintext | A | T | T | A | C | K | A | T | D | A | W | N |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Key | L | E | M | O | N | L | E | M | O | N | L | E |
| Ciphertext | L | X | F | O | P | V | E | F | R | N | H | R |

For instance T + E: $19 + 4 = 23$ = X; T + M: $19 + 12 = 31 \equiv 5$ = F. Note that the two consecutive T's give X and F, while the A's at positions 0 and 3 give L and O: single-letter frequencies are mixed.
</div>

The key space for length $L$ has $26^L$ elements; for $L = 10$ that is already about $1.4 \cdot 10^{14}$. For three centuries Vigenère was considered "indecipherable". The weakness is that the key **repeats**: once $L$ is known, the letters at positions $i, i + L, i + 2L, \dots$ are all shifted by the same $k_{i \bmod L}$, so each column is a shift cipher (Lesson 01.01).

### Step 1: find the key length

#### Kasiski's method

<div class="textbook-theorem" markdown="1">
**Proposition 1 (Kasiski, 1863).** If the same plaintext fragment occurs at two positions $i$ and $j$ with $j - i$ divisible by $L$, then the two corresponding ciphertext fragments are identical.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** For every $t$, $k_{(i+t) \bmod L} = k_{(j+t) \bmod L}$ since $j - i \equiv 0 \pmod L$; the same plain letter plus the same key letter gives the same cipher letter.
</div>

In a long English text words such as THE, AND, ING repeat many times, and about one in $L$ of the repeats falls at positions a multiple of $L$ apart. So: find repeated 3-letter fragments in the ciphertext, measure the distances between them, and the key length is usually a common divisor of most distances. Some repeats are accidental, so we count how many distances each $L$ divides instead of taking the gcd of all of them.

<div class="textbook-example" markdown="1">
**Example 2 (lab).** The 1170-letter sample, key "LEMON". The trigram "ELQ" (which is THE plus LEM) occurs at positions 0, 195, 320, 605, 800, 1080, 1100. The distances 195, 125, 285, 195, 280, 20 are all divisible by 5. Over all repeated trigrams: $L = 5$ divides 208 distances, $L = 2$ divides 97, $L = 10$ divides 87. The key length is very likely 5.
</div>

With the key "CRYPTO" ($L = 6$), the same count puts $L = 3$ first (191), closely followed by $L = 2$ (190) and $L = 6$ (185): divisors of the key length also divide every true distance. The next method tells these cases apart.

#### The index of coincidence

<div class="textbook-definition" markdown="1">
**Definition 2 (Index of coincidence, Friedman 1920).** For a text $t$ of $n$ letters, let $f_x$ be the number of occurrences of letter $x$. The index of coincidence is the probability that two distinct randomly chosen positions hold the same letter:

$\mathrm{IC}(t) = \dfrac{\sum_{x} f_x (f_x - 1)}{n (n - 1)}.$
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1.** If the letters of a text are independent and identically distributed with probability $p_x$ for letter $x$, then the expected IC is $\kappa = \sum_x p_x^2$. For English, $\kappa_{\mathrm{en}} \approx 0.0655$; for uniform letters, $\kappa_{\mathrm{r}} = 1/26 \approx 0.0385$. Any substitution (for example a shift) leaves the IC unchanged.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** $\mathrm{IC}(t)$ is the fraction of position pairs $(u, v)$, $u \ne v$, with $t_u = t_v$. For a fixed pair, $\Pr[t_u = t_v] = \sum_x \Pr[t_u = x]\Pr[t_v = x] = \sum_x p_x^2$ by independence. Averaging over all pairs (linearity of expectation) gives $\mathbb{E}[\mathrm{IC}] = \sum_x p_x^2$. Plugging in English frequencies gives $0.0655$; with $p_x = 1/26$ we get $26 \cdot (1/26)^2 = 1/26$. A substitution only renames letters, so the multiset $\{f_x\}$ and hence the IC are unchanged.
</div>

Consequence for finding $L$: split the ciphertext into $L'$ columns (column $j$ holds positions $j, j + L', \dots$) and compute the average IC of the columns. If $L'$ is a multiple of the true key length, each column is a shift of English, with IC near $0.0655$. Otherwise each column mixes several shifts, and its IC is closer to $0.0385$.

<div class="textbook-example" markdown="1">
**Example 3 (lab, continued).** The IC of the plaintext is $0.0733$, that of the Vigenère ciphertext $0.0446$. Average column IC:

| $$L'$$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| IC | 0.0446 | 0.0447 | 0.0447 | 0.0450 | **0.0736** | 0.0444 | 0.0453 | 0.0442 | 0.0454 | **0.0741** |

The value jumps at $L' = 5$ and $L' = 10$; the smallest is $L = 5$.
</div>

Friedman also gave a direct estimate from the IC of the whole ciphertext: $L \approx (\kappa_{\mathrm{en}} - \kappa_{\mathrm{r}}) / (\mathrm{IC} - \kappa_{\mathrm{r}})$. Here $(0.0655 - 0.0385)/(0.0446 - 0.0385) \approx 4.4$, close to 5. The estimate is rough and only tells which range of $L$ to try.

## Worked Examples and Computation

### Step 2: find each key letter

Once $L$ is known, column $j$ is English text shifted by $k_j$. Use exactly the algorithm of Lesson 01.01: try 26 shifts and pick the one with the smallest $\chi^2$.

<div class="textbook-example" markdown="1">
**Example 4 (lab, continued).** Each column has 234 letters. Best and second-best shift for each column:

| Column | Best | $$\chi^2$$ | Second | $$\chi^2$$ |
|---|---|---|---|---|
| 0 | L | 28.5 | W | 642.7 |
| 1 | E | 41.4 | P | 680.9 |
| 2 | M | 23.6 | X | 640.0 |
| 3 | O | 38.1 | B | 613.9 |
| 4 | N | 39.1 | Y | 622.4 |

The key is "LEMON", and decryption gives back the plaintext exactly.
</div>

~~~python
from english import SAMPLE_TEXT, clean
from lab01_vigenere_kasiski import (vigenere_encrypt, kasiski_candidates,
                                    guess_key_length, recover_key, vigenere_decrypt)

p = clean(SAMPLE_TEXT)
c = vigenere_encrypt(p, "LEMON")
print(kasiski_candidates(c)[:3])       # [(208, 5), (97, 2), (87, 10)]
L = guess_key_length(c)                # 5
k = recover_key(c, L)                  # 'LEMON'
assert vigenere_decrypt(c, k) == p
~~~

<div class="textbook-statement" markdown="1">
**Remember.** Vigenère fails because a short key is reused periodically: each column is just a shift cipher. If the key is random, as long as the plaintext and never reused, we get the one-time pad on letters, and both Kasiski and the IC become useless (Chapter 02).
</div>

## Applications

Period detection via **autocorrelation** (Friedman's IC) reaches far beyond classical ciphers: it is a standard tool in signal processing, breaking repeating-key XOR in malware and CTF challenges, and running sanity checks on pseudorandom bitstreams.

## Exercises and Extensions

### Tier 1: Computational

**Exercise 1.** Encrypt `ATTACKATDAWN` under the Vigenère cipher with key `KEY` ($K=10, E=4, Y=24$).

<details markdown="1">
<summary>Solution</summary>

Repeating `KEYKEYKEYKEY`: `A+K=K`, `T+E=X`, `T+Y=R`, `A+K=K`, `C+E=G`, `K+Y=I`, `A+K=K`, `T+E=X`, `D+Y=B`, `A+K=K`, `W+E=A`, `N+Y=L`, giving `KXRKGIKXBKAL`.

</details>

### Tier 2: Conceptual

**Exercise 2.** In a Vigenère ciphertext, the trigram `VXY` starts at positions $12$, $48$, and $84$. According to the Kasiski examination, which key lengths $L$ are the prime candidates?

<details markdown="1">
<summary>Solution</summary>

The spacings are $48 - 12 = 36$ and $84 - 48 = 36$, with $\gcd(36, 36) = 36$. Its divisors greater than $1$—$2, 3, 4, 6, 9, 12, 18, 36$—are the candidate key lengths to test with IC.

</details>

### Tier 3: Analytical & Proofs

**Exercise 3.** Prove that for any $N$-letter string with counts $f_0, \dots, f_{25}$ ($\sum f_i = N$), applying a shift $x \mapsto (x + k) \bmod 26$ leaves the Index of Coincidence $\mathrm{IC} = \frac{\sum_{i=0}^{25} f_i(f_i - 1)}{N(N - 1)}$ strictly invariant.

<details markdown="1">
<summary>Solution</summary>

A shift merely permutes the multiset of letter counts $\{f_0, \dots, f_{25}\}$. Since addition is commutative, $\sum f_i(f_i - 1)$ and $N$ are unchanged, so $\mathrm{IC}$ is strictly invariant under any shift.

</details>

### Tier 4: Comparative & Critical Thinking

**Exercise 4.** What happens to the Kasiski test and Index of Coincidence when the key length $L$ equals the message length $N$ and the key is chosen uniformly at random and never reused?

<details markdown="1">
<summary>Solution</summary>

With $L = N$, each column has length $1$, so neither column IC nor key-induced trigram repeats exist. Vigenère becomes the mod-26 **One-Time Pad** and achieves perfect secrecy by Shannon's theorem (Chapter 02).

</details>

### Tier 5: Exploratory

**Exercise 5.** Investigate *normalized Hamming distance* for finding key lengths in repeating-key XOR over binary data (as in Cryptopals Set 1 Challenge 6) and compare it with Friedman's Index of Coincidence.

**Additional Practice.**

**Exercise 1.** Decrypt "LXFOPVEFRNHR" with the key "LEMON" and check Example 1.

<details markdown="1">
<summary>Answer</summary>

L − L = A, X − E = T, F − M: $5 - 12 = -7 \equiv 19$ = T, ... giving "ATTACKATDAWN".

</details>

**Exercise 2.** Prove that encrypting with Vigenère under a key of length 4 and then a key of length 6 is equivalent to Vigenère with a key of length 12.

<details markdown="1">
<summary>Answer</summary>

Position $i$ is shifted by $k_{i \bmod 4} + k'_{i \bmod 6}$; this shift depends only on $i \bmod \mathrm{lcm}(4, 6) = i \bmod 12$. In general the length is $\mathrm{lcm}(L_1, L_2)$.

</details>

**Exercise 3.** A 26-letter text contains each letter exactly once. Compute its IC. What about a text consisting only of E's?

<details markdown="1">
<summary>Answer</summary>

Every $f_x = 1$, so the numerator is 0: $\mathrm{IC} = 0$. All E's: $f_E = n$, $\mathrm{IC} = n(n-1)/(n(n-1)) = 1$.

</details>

**Exercise 4.** Why is Kasiski's method weak on a short ciphertext (say 60 letters with a key of length 8)?

<details markdown="1">
<summary>Answer</summary>

Each column has only about 7 letters, very few 3-letter fragments repeat at aligned positions, and accidental repeats dominate. The IC of a 7-letter column also fluctuates too much to tell $0.0655$ from $0.0385$.

</details>

**Exercise 5 (lab).** Use the lab to break the sample encrypted with the key "CRYPTO". Kasiski ranks $L = 3$ first; explain why the IC still picks the right $L = 6$.

<details markdown="1">
<summary>Answer</summary>

With $L' = 3$, column $j$ holds positions $j, j + 3, \dots$, mixing the two shifts $k_j$ and $k_{j+3}$ ("C" and "P", "R" and "T", "Y" and "O"), so its IC is low. Only with $L' = 6$ (or a multiple of 6) is each column a single shift.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- Vigenère shifts letter $i$ by $k_{i \bmod L}$; single-letter frequencies are mixed, but the key repeats periodically.
- Kasiski: repeated fragments are a multiple of $L$ apart. IC: correct columns have IC near $0.0655$, mixed columns near $0.0385$.
- Once $L$ is known, each column is a shift cipher, broken with $\chi^2$.

</div>

## References

- F. W. Kasiski. *Die Geheimschriften und die Dechiffrir-Kunst*, Berlin, 1863.
- W. F. Friedman. *The Index of Coincidence and Its Applications in Cryptography*, Riverbank Publication No. 22, 1920.
- J. Katz, Y. Lindell. *Introduction to Modern Cryptography*, 3rd ed., CRC Press, 2020, Section 1.3.
- D. R. Stinson, M. B. Paterson. *Cryptography: Theory and Practice*, 4th ed., CRC Press, 2018, Section 2.2.
