---
layout: post
title: "Feistel Networks and DES"
chapter: '05'
order: 2
lang: en
categories:
- chapter05
excerpt: "A Feistel network turns any round function — even non-invertible ones — into an invertible permutation with identical encryption and decryption circuits; DES's 16-round design and the Luby–Rackoff theorem."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson, you will be able to:

- write the Feistel round recurrence and prove it is invertible for every round function $F$;
- state the Luby–Rackoff theorem on the number of rounds needed for PRP (3 rounds) and strong PRP (4 rounds) security;
- describe DES's 16-round structure (64-bit block, 56-bit effective key, $F$ with expansion $E$, eight $6 \to 4$-bit S-boxes, and permutation $P$);
- explain why DES's 56-bit key is broken by hardware brute force.

</div>

## Opening Problem

In an SPN, every layer needs its own inverse circuit for decryption, doubling hardware area. In 1973 at IBM, Horst Feistel introduced a remarkably clean structure that uses **a single round function $F$** — which does not even have to be invertible — while keeping the whole block transformation perfectly reversible.

**Question:** What simple rule on two halves $(L, R)$ of an $n$-bit block guarantees invertibility for any function $F$, and how many Feistel rounds suffice for PRP security?

## Intuition and Exploration

Split the $n$-bit block into two equal halves $(L_0, R_0) \in \{0, 1\}^{n/2} \times \{0, 1\}^{n/2}$. In round $i$ ($i = 1, \dots, r$) with round key $K_i$:

$$L_i = R_{i-1}, \qquad R_i = L_{i-1} \oplus F(R_{i-1}, K_i).$$

Reversing a round is immediate: since $L_i = R_{i-1}$, we already know $R_{i-1}$. Evaluating $F(L_i, K_i)$ in the **forward** direction and XORing with $R_i$ recovers $L_{i-1} = R_i \oplus F(L_i, K_i)$. Decryption uses the exact same circuit as encryption, merely feeding round keys in reverse order $K_r \dots K_1$.

## Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">
**Definition 1 ($r$-Round Feistel Network).** Given round functions $F_K : \{0, 1\}^{n/2} \to \{0, 1\}^{n/2}$, an $r$-round Feistel network on $(L_0, R_0)$ with round keys $(K_1, \dots, K_r)$ computes for $i = 1, \dots, r$:

$$L_i = R_{i-1}, \qquad R_i = L_{i-1} \oplus F_{K_i}(R_{i-1}),$$

and outputs $(R_r, L_r)$ (swapping the final halves so encryption and decryption circuits match identically).
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Unconditional Invertibility and Luby–Rackoff 1988).**

1. For **any** functions $F_{K_i}$ (even constant or non-injective), an $r$-round Feistel network is a bijection on $\{0, 1\}^n$.
2. If $F_{K_1}, \dots, F_{K_r}$ are independent PRFs, then a **3-round** Feistel network is a secure PRP, and a **4-round** Feistel network is a secure **strong PRP**.
</div>

<div class="textbook-proof" markdown="1">
**Proof of part 1.** From $(L_i, R_i)$, we uniquely recover $(L_{i-1}, R_{i-1}) = \big(R_i \oplus F_{K_i}(L_i),\, L_i\big)$, because $R_i \oplus F_{K_i}(L_i) = L_{i-1} \oplus F_{K_i}(R_{i-1}) \oplus F_{K_i}(R_{i-1}) = L_{i-1}$. A composition of $r$ bijections is a bijection. (Part 2 follows from birthday collision bounds on intermediate $R_i$ values.)
</div>

**DES (Data Encryption Standard — FIPS 46, 1977)** is a 16-round Feistel cipher on 64-bit blocks with a 64-bit key (8 parity bits, **56 effective key bits**). Its round function $F(R, K_i)$ expands 32-bit $R$ to 48 bits ($E$), XORs with 48-bit $K_i$, passes eight 6-bit chunks through eight $6 \to 4$-bit **S-boxes**, and permutes the 32 bits via $P$.

<div class="textbook-statement" markdown="1">
**Why DES was retired.** Although DES's 16 rounds and 8 S-boxes were remarkably well engineered (resisting differential cryptanalysis decades before its public discovery), its $2^{56} \approx 7.2 \times 10^{16}$ key space is far too small. In 1998, the **EFF Deep Crack** machine ($250,000) broke DES in 56 hours; modern FPGA clusters recover a DES key in under a day.
</div>

## Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (Hand-inverting one Feistel round with a non-invertible $F$).** Take 8-bit block $(L_0, R_0) = (\texttt{1011}, \texttt{0101})$ and non-invertible $F_K(R) = (R \mathbin{\&} K)$ with $K_1 = \texttt{1100}$.

- **Encrypt 1 round:** $F_{K_1}(R_0) = \texttt{0101} \mathbin{\&} \texttt{1100} = \texttt{0100}$, so $L_1 = \texttt{0101}$ and $R_1 = \texttt{1011} \oplus \texttt{0100} = \texttt{1111}$.
- **Decrypt:** $R_0 = L_1 = \texttt{0101}$ and $L_0 = R_1 \oplus F_{K_1}(L_1) = \texttt{1111} \oplus \texttt{0100} = \texttt{1011}$. Perfect recovery despite bitwise AND losing information.
</div>

## Applications

Feistel structures underpin **Blowfish**, **Twofish**, **Camellia**, **RSA-OAEP** padding (Chapter 10 — a 2-round Feistel network using hash functions), and Format-Preserving Encryption standards (NIST SP 800-38G FF1/FF3).

## Exercises and Extensions

### Tier 1: Computational

**Exercise 1.** Run 2 Feistel rounds on $(L_0, R_0) = (\texttt{0110}, \texttt{1001})$ with $F_K(R) = R \oplus K$, $K_1 = \texttt{1111}$, $K_2 = \texttt{0011}$, and verify decryption.

<details markdown="1">
<summary>Answer</summary>

Round 1: $L_1 = \texttt{1001}$, $R_1 = \texttt{0110} \oplus (\texttt{1001} \oplus \texttt{1111}) = \texttt{0000}$.
Round 2: $L_2 = \texttt{0000}$, $R_2 = \texttt{1001} \oplus (\texttt{0000} \oplus \texttt{0011}) = \texttt{1010}$.
Decrypting recovers $(L_1, R_1) = (\texttt{1001}, \texttt{0000})$ and $(L_0, R_0) = (\texttt{0110}, \texttt{1001})$.

</details>

### Tier 2: Conceptual

**Exercise 2.** Why is a **1-round** Feistel network never a secure PRP, even when $F$ is an ideal PRF?

<details markdown="1">
<summary>Answer</summary>

After 1 round, $L_1 = R_0$ exposes the right input half unchanged. A distinguisher queries $E(0^{n/2} \parallel 0^{n/2})$ and checks whether the left output half equals $0^{n/2}$.

</details>

### Tier 3: Analytical & Proofs

**Exercise 3.** Construct a **2-query** distinguisher breaking the PRP security of a **2-round** Feistel network.

<details markdown="1">
<summary>Answer</summary>

Query $(L_0, R_0)$ and $(L'_0, R_0)$ with $L_0 \neq L'_0$. After round 1, $L_1 = L'_1 = R_0$ and $R_1 \oplus R'_1 = L_0 \oplus L'_0$. After round 2, $L_2 = R_1$ and $L'_2 = R'_1$, so $L_2 \oplus L'_2 = L_0 \oplus L'_0$ holds with probability $1$, versus $2^{-n/2}$ for a random permutation.

</details>

### Tier 4: Comparative & Critical Thinking

**Exercise 4.** DES satisfies the **complementation property**: $E_{\overline{K}}(\overline{x}) = \overline{E_K(x)}$, where $\overline{u}$ flips all bits of $u$. By what factor does this reduce a chosen-plaintext brute-force search?

<details markdown="1">
<summary>Answer</summary>

By a factor of **2** (from $2^{56}$ to $2^{55}$ encryptions): obtain $y_1 = E_K(x)$ and $y_2 = E_K(\overline{x})$; each trial $E_{K'}(x)$ tests both $K'$ (against $y_1$) and $\overline{K'}$ (comparing $\overline{E_{K'}(x)}$ against $y_2$).

</details>

### Tier 5: Exploratory

**Exercise 5.** Explore why Luby–Rackoff requires **4 rounds** (rather than 3) for **strong PRP** security by sketching a 3-query attack (2 forward, 1 inverse) distinguishing 3-round Feistel from a random permutation.

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- Feistel networks are unconditionally invertible for any round function $F$ and reuse the same circuit for encryption and decryption.
- By Luby–Rackoff, 3 rounds with independent PRFs yield a PRP and 4 rounds yield a strong PRP.
- DES (16-round Feistel, 64-bit block, 56-bit key) is obsolete due to its $2^{56}$ key space.

</div>

## References

- M. Luby, C. Rackoff. "How to Construct Pseudorandom Permutations from Pseudorandom Functions". *SIAM Journal on Computing* 17(2), 1988.
- NIST. FIPS PUB 46-3, *Data Encryption Standard (DES)*, 1999.
- J. Katz, Y. Lindell. *Introduction to Modern Cryptography*, 3rd ed., CRC Press, 2020, Chapter 6.
