---
layout: post
title: "The cryptographic model and Kerckhoffs's principle"
chapter: '00'
order: 2
lang: en
categories:
- chapter00
excerpt: "A symmetric encryption scheme is three algorithms Gen, Enc, Dec; the algorithms are public, only the key is secret; the key space must be large enough to make exhaustive search infeasible."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- define a symmetric encryption scheme $\Pi = (\mathsf{Gen}, \mathsf{Enc}, \mathsf{Dec})$ and its correctness condition;
- write a classical cipher (the shift cipher) as three algorithms;
- state Kerckhoffs's principle and explain why modern systems follow it;
- estimate exhaustive key search time from the key length in bits;
- explain why a large key space is necessary but not sufficient.

</div>

## The three algorithms of a scheme

In the previous lesson An and Bình wanted to exchange secret messages. The standard model of symmetric cryptography splits this into three steps: generate a key once, encrypt each time you send, decrypt each time you receive.

<div class="textbook-definition" markdown="1">
**Definition 1 (Symmetric encryption scheme).** A symmetric encryption scheme $\Pi$ over a message space $\mathcal{M}$ consists of three algorithms:

- $\mathsf{Gen}$: the key generation algorithm, randomized, outputs a key $k$ in the key space $\mathcal{K}$;
- $\mathsf{Enc}$: takes a key $k$ and a message $m \in \mathcal{M}$, outputs a ciphertext $c \leftarrow \mathsf{Enc}_k(m)$ in the ciphertext space $\mathcal{C}$; $\mathsf{Enc}$ may be randomized;
- $\mathsf{Dec}$: takes a key $k$ and a ciphertext $c$, outputs a message $m := \mathsf{Dec}_k(c)$; $\mathsf{Dec}$ is deterministic.

**Correctness:** for every key $k$ output by $\mathsf{Gen}$ and every $m \in \mathcal{M}$, $\mathsf{Dec}_k(\mathsf{Enc}_k(m)) = m$.
</div>

The notation $c \leftarrow \mathsf{Enc}_k(m)$ (arrow) stresses that $\mathsf{Enc}$ may return different ciphertexts for the same $m$; the notation $:=$ is for deterministic assignment. Lesson 00.03 shows that *randomized* encryption is required for security when one key encrypts many messages.

<div class="textbook-example" markdown="1">
**Example 1 (The shift cipher as three algorithms).** Identify the letters A, B, ..., Z with $0, 1, \dots, 25$. Let $\mathcal{K} = \mathbb{Z}_{26}$ and let $\mathcal{M} = \mathcal{C}$ be strings of letters.

- $\mathsf{Gen}$: choose $k$ uniformly in $\{0, \dots, 25\}$.
- $\mathsf{Enc}_k(m_1 \dots m_\ell) = c_1 \dots c_\ell$ with $c_i = (m_i + k) \bmod 26$.
- $\mathsf{Dec}_k(c_1 \dots c_\ell) = m_1 \dots m_\ell$ with $m_i = (c_i - k) \bmod 26$.

Correctness: $((m_i + k) - k) \bmod 26 = m_i$. With $k = 3$, "HELLO" becomes "KHOOR". The Caesar cipher is the case of a fixed $k = 3$; then there is no secret key, so the Caesar cipher is not an encryption scheme in the modern sense.
</div>

## Kerckhoffs's principle

In 1883 Auguste Kerckhoffs published *La cryptographie militaire* with six requirements for a military cipher. The second one became a general principle of modern cryptography.

<div class="textbook-statement" markdown="1">
**Kerckhoffs's principle.** A cipher must be secure even if the adversary knows every detail of the system (the algorithms $\mathsf{Gen}$, $\mathsf{Enc}$, $\mathsf{Dec}$), except the key. All secrecy must reside in the key.
</div>

There are three reasons to follow this principle:

1. **An algorithm is harder to keep secret than a key.** Algorithms are built into software and devices shipped in millions of copies; people can reverse-engineer them. A key is a few dozen bytes and can be stored in secure hardware.
2. **Changing a key is cheap, changing an algorithm is expensive.** When a key leaks, generate a new one. When a secret algorithm leaks, all the software and hardware has to be replaced.
3. **A public algorithm is examined by many people.** AES (FIPS 197) was selected through a public competition running from 1997 to 2000 and has been studied ever since. An algorithm that only a few people have seen has no comparable evidence.

History has many secret algorithms that were reverse-engineered and then broken: the CSS system protecting DVDs (reverse-engineered in 1999), the A5/1 cipher of GSM networks (published via reverse engineering in 1999), and Crypto-1 in MIFARE Classic cards (reverse-engineered in 2008). In all three cases the weakness was already in the design; secrecy only delayed the moment outsiders found it.

Kerckhoffs's principle does not forbid keeping an algorithm secret; it says that *security* must not *depend* on it. The opposite approach is often called "security through obscurity".

## The key space must be large enough

If the algorithm is public, the adversary always has one option: try every key in turn (exhaustive search, brute force). Given one known plaintext–ciphertext pair, the adversary trial-decrypts with each $k$ until the right plaintext appears.

<div class="textbook-theorem" markdown="1">
**Proposition 1 (Exhaustive search).** Suppose the key is chosen uniformly from $\mathcal{K}$ and the adversary tries $t$ distinct keys. The probability that the right key is among those tried is $t / \lvert\mathcal{K}\rvert$. Succeeding with probability $1/2$ takes about $\lvert\mathcal{K}\rvert / 2$ trials.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** The set $T$ of tried keys has $t$ elements and does not depend on the real key (the adversary does not know it). Since the real key $k$ is uniform on $\mathcal{K}$, $\Pr[k \in T] = \lvert T\rvert / \lvert\mathcal{K}\rvert = t / \lvert\mathcal{K}\rvert$. Setting $t = \lvert\mathcal{K}\rvert / 2$ gives probability $1/2$.
</div>

The table below assumes the adversary tries $10^{12}$ keys per second (roughly a cluster of dedicated hardware) and gives the time to try **all** $2^n$ keys:

| Key length $$n$$ | Number of keys $$2^n$$ | Time to try all |
|---|---|---|
| 40 bits | $$\approx 1.1 \cdot 10^{12}$$ | about 1.1 seconds |
| 56 bits (DES) | $$\approx 7.2 \cdot 10^{16}$$ | about 20 hours |
| 64 bits | $$\approx 1.8 \cdot 10^{19}$$ | about 7 months |
| 80 bits | $$\approx 1.2 \cdot 10^{24}$$ | about 38,300 years |
| 128 bits (AES-128) | $$\approx 3.4 \cdot 10^{38}$$ | about $$1.1 \cdot 10^{19}$$ years |
| 256 bits (AES-256) | $$\approx 1.2 \cdot 10^{77}$$ | about $$3.7 \cdot 10^{57}$$ years |

For comparison, the age of the universe is about $$1.4 \cdot 10^{10}$$ years. Every extra key bit doubles the search time. In 1998 the EFF's dedicated machine *Deep Crack* found a 56-bit DES key in about 56 hours; that is why DES was replaced.

<div class="textbook-statement" markdown="1">
**Sufficient key space principle.** A secure cipher must have a key space large enough that exhaustive search is infeasible. Today the minimum is about 128 bits for symmetric keys. This is a **necessary** condition, not a **sufficient** one.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (A large key space and still a weak cipher).** The monoalphabetic substitution cipher uses any permutation of the 26 letters as key. The number of keys is $26! \approx 4.03 \cdot 10^{26} \approx 2^{88.4}$, about $2^{32}$ times more than DES. Yet as Lesson 01.02 shows, a few hundred letters of English ciphertext let frequency analysis recover most of the key without trying a single key.
</div>

Example 2 shows that a security definition cannot just count keys. We must say what the adversary knows and what it has to achieve; that is the subject of Lessons 00.03 and 00.04.

## Practice in Python

~~~python
import secrets

ALPHA = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

def gen():
    return secrets.randbelow(26)              # uniform key in Z_26

def enc(k, m):
    return "".join(ALPHA[(ALPHA.index(x) + k) % 26] for x in m)

def dec(k, c):
    return enc(-k % 26, c)

k = gen()
assert dec(k, enc(k, "HELLO")) == "HELLO"     # correctness
c = enc(3, "HELLO")                           # 'KHOOR'
print([k for k in range(26) if dec(k, c) == "HELLO"])   # exhaustive search: [3]
~~~

## Exercises

**Exercise 1.** Write the affine cipher $c_i = (a m_i + b) \bmod 26$ as three algorithms. Which values of $a$ are allowed, and how many elements does the key space have?

<details>
<summary>Answer</summary>

$\mathsf{Gen}$ chooses $a$ with $\gcd(a, 26) = 1$ and $b \in \mathbb{Z}_{26}$; $\mathsf{Dec}$: $m_i = a^{-1}(c_i - b) \bmod 26$. There are $\varphi(26) = 12$ values of $a$ and 26 values of $b$, $312$ keys in total.

</details>

**Exercise 2.** A company selling door-lock devices uses a home-made, secret encryption algorithm with 128-bit keys. Give two reasons this design is worrying even though the key is long.

<div class="content-box note-box textbook-block" markdown="1">
Hint: think about reverse-engineering the device firmware and about Example 2.
</div>

<details>
<summary>Answer</summary>

(1) The device is sold widely, so the algorithm will be reverse-engineered, as with CSS, A5/1, Crypto-1. (2) A long key does not guarantee security: an algorithm never analysed by the community may have structure that allows breaking it without exhaustive search.

</details>

**Exercise 3.** At $10^{12}$ keys per second, how long does it take to find a 64-bit key with probability $1/2$?

<details>
<summary>Answer</summary>

$2^{63} / 10^{12} \approx 9.2 \cdot 10^{6}$ seconds, about 107 days.

</details>

**Exercise 4.** Prove that if $\mathsf{Enc}$ is deterministic and the scheme is correct, then for each key $k$ the map $m \mapsto \mathsf{Enc}_k(m)$ is injective.

<details>
<summary>Answer</summary>

If $\mathsf{Enc}_k(m) = \mathsf{Enc}_k(m')$ then $m = \mathsf{Dec}_k(\mathsf{Enc}_k(m)) = \mathsf{Dec}_k(\mathsf{Enc}_k(m')) = m'$.

</details>

## Summary

- A symmetric encryption scheme is a triple $(\mathsf{Gen}, \mathsf{Enc}, \mathsf{Dec})$ with $\mathsf{Dec}_k(\mathsf{Enc}_k(m)) = m$.
- Kerckhoffs's principle: the algorithms are public, all secrecy is in the key.
- Exhaustive search is always available, so keys must be about 128 bits or more; but a long key is not enough for security.

## References

- A. Kerckhoffs. "La cryptographie militaire". *Journal des sciences militaires*, vol. IX, 1883.
- J. Katz, Y. Lindell. *Introduction to Modern Cryptography*, 3rd ed., CRC Press, 2020, Sections 1.1–1.3.
- C. Paar, J. Pelzl. *Understanding Cryptography*, Springer, 2010, Sections 1.2–1.3.
- Electronic Frontier Foundation. *Cracking DES: Secrets of Encryption Research, Wiretap Politics, and Chip Design*. O'Reilly, 1998.
