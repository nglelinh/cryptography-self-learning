---
layout: post
title: "Differential and Linear Cryptanalysis"
chapter: '05'
order: 6
lang: en
categories:
- chapter05
excerpt: "The two flagship block-cipher cryptanalysis methods: differential cryptanalysis (Biham–Shamir) via the DDT, linear cryptanalysis (Matsui) via the Piling-Up Lemma, and why the AES S-box resists both."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson, you will be able to:

- construct the **Difference Distribution Table (DDT)** of an S-box and compute transition probabilities $\Delta x \to \Delta y$;
- execute a full differential key-recovery attack on a 2-round toy SPN in Python;
- explain **linear cryptanalysis** (Matsui 1993) and state the **Piling-Up Lemma**;
- state the differential uniformity ($4/256 = 2^{-6}$) and wide-trail bounds that protect AES.

</div>

## Opening Problem

Exhaustively searching $2^{128}$ keys is impossible. To evaluate a block cipher, cryptanalysts do not guess keys blindly — they hunt for **statistical regularities** that survive multiple rounds of mixing.

**Question:** How do the two most famous symmetric cryptanalysis techniques — **differential cryptanalysis** (chosen-plaintext) and **linear cryptanalysis** (known-plaintext) — peel off the final round key of an SPN far faster than brute force?

## Intuition and Exploration

- **Differential Cryptanalysis (Biham & Shamir 1990):** instead of inspecting single plaintexts, the attacker queries **pairs** $(x, x')$ with fixed input difference $\Delta x = x \oplus x'$. Notice the key cancellation:

$$(x \oplus K) \oplus (x' \oplus K) = x \oplus x' = \Delta x.$$

Linear layers (`ShiftRows`, `MixColumns`) also propagate differences deterministically. Only **S-boxes** alter differences probabilistically. If a differential trail $\Delta x \to \Delta y$ crosses $r - 1$ rounds with probability $p \gg 2^{-n}$, the attacker tests each candidate last-round key $K_r$, decrypts 1 round, and counts which candidate yields $\Delta y$ most often.
- **Linear Cryptanalysis (Matsui 1993):** the attacker finds a linear approximation $\alpha \cdot x \oplus \beta \cdot y = \gamma \cdot K$ holding with probability $1/2 + \varepsilon$ ($\lvert \varepsilon \rvert > 0$) and uses $O(1/\varepsilon^2)$ known plaintext–ciphertext pairs to recover key bits.

## Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">
**Definition 1 (Difference Distribution Table — DDT).** For an S-box $S : \{0, 1\}^m \to \{0, 1\}^m$, entry $(\Delta x, \Delta y)$ of the DDT counts inputs $x$ producing output difference $\Delta y$:

$$\mathrm{DDT}[\Delta x, \Delta y] = \big\lvert \{ x \in \{0, 1\}^m \mid S(x) \oplus S(x \oplus \Delta x) = \Delta y \} \big\rvert.$$

The transition probability is $\Pr[\Delta x \to \Delta y] = \mathrm{DDT}[\Delta x, \Delta y] / 2^m$, and the differential uniformity is $\delta(S) = \max_{\Delta x \neq 0,\, \Delta y} \mathrm{DDT}[\Delta x, \Delta y]$.
</div>

<div class="textbook-theorem" markdown="1">
**Lemma 1 (Piling-Up Lemma — Matsui 1993).** Let $X_1, \dots, X_k \in \{0, 1\}$ be independent binary random variables with $\Pr[X_i = 0] = \frac{1}{2} + \varepsilon_i$. Then:

$$\Pr[X_1 \oplus X_2 \oplus \dots \oplus X_k = 0] = \frac{1}{2} + 2^{k-1} \prod_{i=1}^{k} \varepsilon_i.$$
</div>

<div class="textbook-statement" markdown="1">
**Why AES resists both attacks.** Every nontrivial DDT entry of the 8-bit AES S-box is at most **4** ($\delta = 4$, max probability $4/256 = 2^{-6}$). Combined with at least **25 active S-boxes** over 4 rounds, every 4-round differential trail has probability at most $(2^{-6})^{25} = 2^{-150} \ll 2^{-128}$.
</div>

## Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (Recovering $k_2$ on a 2-round toy cipher — verified in lab).** Using Heys's classic 4-bit S-box in `labs/chapter05/lab05_diff_toy.py` on $y = S(S(x \oplus k_0) \oplus k_1) \oplus k_2$ with secret keys $(k_0, k_1, k_2) = (\texttt{0x3}, \texttt{0xA}, \texttt{0xD})$:

The $16 \times 16$ DDT reveals two high-probability differentials:
- $\Delta x = \texttt{0xB} \to \Delta y = \texttt{0x2}$ with $\mathrm{DDT}[\texttt{0xB}, \texttt{0x2}] = 8$ (probability $0.5$);
- $\Delta x = \texttt{0x4} \to \Delta y = \texttt{0x6}$ with $\mathrm{DDT}[\texttt{0x4}, \texttt{0x6}] = 6$ (probability $0.375$).

Peeling off the last round for each guess $k_2 \in \{0, \dots, 15\}$ and tallying matches across both differentials produces a unique peak of **14 hits** at the true key $k_2 = \texttt{0xD}$.
</div>

~~~python
from lab05_diff_toy import difference_distribution_table, recover_last_round_key

ddt = difference_distribution_table()
assert ddt[0xB][0x2] == 8 and ddt[0x4][0x6] == 6

best_k2, counts = recover_last_round_key(k0=0x3, k1=0xA, k2=0xD)
assert best_k2 == 0xD and counts[0xD] == 14
~~~

## Applications

Differential and linear cryptanalysis serve as mandatory **design benchmarks** for every modern cipher and hash function (AES, PRESENT, ChaCha20, SHA-3/Keccak), letting designers prove upper bounds on trail probabilities before standardization.

## Exercises and Extensions

### Tier 1: Computational

**Exercise 1.** Two independent linear approximations have biases $\varepsilon_1 = 1/4$ and $\varepsilon_2 = -1/8$. Compute the combined bias $\varepsilon_{1,2}$ of their XOR using the Piling-Up Lemma.

<details markdown="1">
<summary>Answer</summary>

$\varepsilon_{1,2} = 2 \cdot (1/4) \cdot (-1/8) = -1/16$, giving probability $1/2 - 1/16 = 7/16$.

</details>

### Tier 2: Conceptual

**Exercise 2.** Why is every entry of a DDT always an **even** integer?

<details markdown="1">
<summary>Answer</summary>

Whenever $x$ satisfies $S(x) \oplus S(x \oplus \Delta x) = \Delta y$, so does $x' = x \oplus \Delta x$. For $\Delta x \neq 0$, $x \neq x'$, so solutions always come in pairs.

</details>

### Tier 3: Analytical & Proofs

**Exercise 3.** Prove the Piling-Up Lemma for $k = 2$: if $\Pr[X_1 = 0] = \frac{1}{2} + \varepsilon_1$ and $\Pr[X_2 = 0] = \frac{1}{2} + \varepsilon_2$ independently, then $\Pr[X_1 \oplus X_2 = 0] = \frac{1}{2} + 2\varepsilon_1\varepsilon_2$.

<details markdown="1">
<summary>Answer</summary>

$\Pr[X_1 \oplus X_2 = 0] = (\frac{1}{2}+\varepsilon_1)(\frac{1}{2}+\varepsilon_2) + (\frac{1}{2}-\varepsilon_1)(\frac{1}{2}-\varepsilon_2) = \frac{1}{2} + 2\varepsilon_1\varepsilon_2$.

</details>

### Tier 4: Comparative & Critical Thinking

**Exercise 4.** Compare the attacker models of differential (CPA) and linear (KPA) cryptanalysis. On full 16-round DES, which requires fewer data?

<details markdown="1">
<summary>Answer</summary>

Differential cryptanalysis needs $2^{47}$ **chosen** plaintexts (CPA), whereas Matsui's linear cryptanalysis needs only $2^{43}$ **known** plaintexts (KPA — less data and a weaker attacker assumption).

</details>

### Tier 5: Exploratory

**Exercise 5.** Look up **APN (Almost Perfect Nonlinear)** functions ($\delta(S) = 2$ on $\mathbb{F}_2^m$). Why does AES use $x \mapsto x^{-1}$ ($\delta = 4$) on even dimension $m = 8$ instead of an APN permutation (the famous "Big APN problem")?

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- Differential cryptanalysis tracks differences $\Delta x \to \Delta y$ (DDT, canceling round keys); linear cryptanalysis chains linear biases via the Piling-Up Lemma.
- AES combines $\delta = 4$ with 25 active S-boxes per 4 rounds, bounding 4-round differential trails below $2^{-150}$.

</div>

## References

- E. Biham, A. Shamir. "Differential Cryptanalysis of DES-like Cryptosystems". *Journal of Cryptology* 4(1), 1991.
- M. Matsui. "Linear Cryptanalysis Method for DES Cipher". *EUROCRYPT 1993*, LNCS 765, Springer, 1994.
- H. M. Heys. "A Tutorial on Linear and Differential Cryptanalysis". *Cryptologia* 26(3), 2002.
