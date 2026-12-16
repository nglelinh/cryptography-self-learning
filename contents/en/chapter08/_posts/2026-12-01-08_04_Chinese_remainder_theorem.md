---
layout: post
title: "The Chinese Remainder Theorem (CRT) and Computation Speedup"
chapter: '08'
order: 4
lang: en
categories:
- chapter08
excerpt: "Ring isomorphism Z/(m1...mk)Z ≅ Z/m1Z × ... × Z/mkZ, Garner's reconstruction formula, the ~4× RSA-CRT decryption speedup, and the Bellcore fault attack."
---

<div class="textbook-objectives" markdown="1">

**Learning Objectives.** After this lesson, you will be able to:

- state and prove the **Chinese Remainder Theorem (CRT)** as a ring isomorphism $\mathbb{Z}/M\mathbb{Z} \cong \prod_i \mathbb{Z}/m_i\mathbb{Z}$;
- solve systems of congruences with pairwise coprime moduli via both the direct CRT formula and Garner's algorithm;
- analyze the **RSA-CRT** ~4× signing/decryption speedup and explain the **Bellcore fault attack** when RSA-CRT outputs are not verified.

</div>

## Opening Problem

Computing $c^d \bmod n$ for RSA-2048 requires thousands of 2048-bit modular multiplications—expensive on smart cards or embedded devices. Since the server already knows $n = p \cdot q$, can it split one heavy 2048-bit exponentiation into **two lightweight 1024-bit exponentiations** and recombine them? That is the magic of the **Chinese Remainder Theorem (CRT)**!

**Question:** Why does splitting modulo $p q$ into modulo $p$ and modulo $q$ via CRT speed up RSA decryption by nearly $4\times$, and what hardware security trap does it introduce?

## Intuition and Exploration

Consider moduli $3$ and $5$. Every integer from $0$ to $14$ corresponds **one-to-one** with a remainder pair $(\bmod\ 3,\ \bmod\ 5)$: for instance $8 \leftrightarrow (2, 3)$ and $14 \leftrightarrow (2, 4)$. Better yet, addition and multiplication are preserved component-wise! For a 2048-bit $n = pq$, multiplying 1024-bit numbers is $4\times$ faster than 2048-bit multiplication ($O(k^2)$ cost), and the exponents $d_p = d \bmod (p-1)$ are half as long: doing two half-size exponentiations gives a combined speedup of $2 \times 4 / 2 = \mathbf{4\times}$!

## Formal Definitions and Main Results

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Chinese Remainder Theorem — CRT).** Let $m_1, \dots, m_k \ge 2$ be pairwise coprime ($\gcd(m_i, m_j) = 1$ for $i \ne j$) and set $M = \prod_{i=1}^k m_i$. The map
$$\Phi : \mathbb{Z}/M\mathbb{Z} \longrightarrow \mathbb{Z}/m_1\mathbb{Z} \times \cdots \times \mathbb{Z}/m_k\mathbb{Z}, \qquad x \bmod M \longmapsto (x \bmod m_1, \dots, x \bmod m_k)$$
is a **ring isomorphism** (and restricts to a group isomorphism $(\mathbb{Z}/M\mathbb{Z})^\times \cong \prod_{i=1}^k (\mathbb{Z}/m_i\mathbb{Z})^\times$).
</div>

<div class="textbook-statement" markdown="1">
**Direct Reconstruction Formula.** Let $M_i = M / m_i$ and $y_i = M_i^{-1} \bmod m_i$ (which exists since $\gcd(M_i, m_i) = 1$). The unique solution modulo $M$ to $x \equiv r_i \pmod{m_i}$ is:
$$x \equiv \sum_{i=1}^k r_i M_i y_i \pmod M.$$
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Note that $M_i y_i \equiv 1 \pmod{m_i}$ while $M_i \equiv 0 \pmod{m_j}$ for all $j \ne i$. Reducing modulo $m_j$ cancels every term $i \ne j$, leaving $r_j \cdot 1 = r_j \pmod{m_j}$. Uniqueness follows because if $x \equiv x' \pmod{m_i}$ for all $i$, then every $m_i \mid (x - x')$, so $M \mid (x - x')$.
</div>

## Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (Classic CRT & RSA-CRT Speedup).**
Solve $x \equiv 2 \pmod 3,\ x \equiv 3 \pmod 5,\ x \equiv 2 \pmod 7$ ($M = 105$):
- $M_1 = 35,\ y_1 = 35^{-1} \equiv 2^{-1} \equiv 2 \pmod 3$
- $M_2 = 21,\ y_2 = 21^{-1} \equiv 1^{-1} \equiv 1 \pmod 5$
- $M_3 = 15,\ y_3 = 15^{-1} \equiv 1^{-1} \equiv 1 \pmod 7$
$$\implies x \equiv 2(35)(2) + 3(21)(1) + 2(15)(1) = 140 + 63 + 30 = 233 \equiv \mathbf{23} \pmod{105}.$$

For **RSA-CRT** ($p=61, q=53, n=3233, d=2753$): precompute $d_p = d \bmod 60 = 53$, $d_q = d \bmod 52 = 49$, and $q_{\text{inv}} = q^{-1} \bmod p = 53^{-1} \bmod 61 = 53$. Given $c$, compute $m_p = c^{53} \bmod 61$ and $m_q = c^{49} \bmod 53$, then recombine via **Garner's formula**:
$$h = q_{\text{inv}} \cdot (m_p - m_q) \bmod p, \qquad m = m_q + h \cdot q.$$
</div>

## Applications

- **RSA-CRT Acceleration in OpenSSL & TLS:** TLS servers use Garner's formula to speed up RSA signing by nearly $4\times$.
- **Bellcore Fault Attack (Boneh–DeMillo–Lipton 1997):** If a laser glitch or voltage spike corrupts $m_q$ (while $m_p$ stays valid), the faulty signature $\tilde{s}$ satisfies $\tilde{s} \equiv s \pmod p$ but $\tilde{s} \not\equiv s \pmod q$. An attacker computes $\gcd(\tilde{s}^e - m, n) = \mathbf{p}$ and factors the RSA modulus in $O(1)$! Hence implementations **must verify** $\tilde{s}^e \equiv m \pmod n$ before releasing the signature.

## Exercises and Extensions

### Tier 1: Computational

**Exercise 1.** Solve the system: $x \equiv 1 \pmod 4$, $x \equiv 2 \pmod 5$, $x \equiv 3 \pmod 7$.

<details markdown="1">
<summary>Solution</summary>

$M = 140$. $M_1 = 35 \equiv 3 \pmod 4 \implies y_1 = 3$; $M_2 = 28 \equiv 3 \pmod 5 \implies y_2 = 2$; $M_3 = 20 \equiv 6 \pmod 7 \implies y_3 = 6$. Thus $x \equiv 1(35)(3) + 2(28)(2) + 3(20)(6) = 577 \equiv 17 \pmod{140}$.

</details>

### Tier 2: Conceptual

**Exercise 2.** Verify $\varphi(15) = \varphi(3)\varphi(5)$ via CRT by listing the pairs $(a \bmod 3, a \bmod 5)$ corresponding to $(\mathbb{Z}/15\mathbb{Z})^\times$.

<details markdown="1">
<summary>Solution</summary>

$(\mathbb{Z}/3\mathbb{Z})^\times = \{1, 2\}$ (2 elements) and $(\mathbb{Z}/5\mathbb{Z})^\times = \{1, 2, 3, 4\}$ (4 elements). The number of pairs with both components nonzero is $2 \times 4 = 8$, matching the 8 elements of $(\mathbb{Z}/15\mathbb{Z})^\times = \{1, 2, 4, 7, 8, 11, 13, 14\}$.

</details>

### Tier 3: Analytical & Proofs

**Exercise 3.** Prove that Garner's formula $m = m_q + h q$ with $h = q_{\text{inv}}(m_p - m_q) \bmod p$ ($q_{\text{inv}} = q^{-1} \bmod p$) satisfies $m \equiv m_p \pmod p$ and $m \equiv m_q \pmod q$.

<details markdown="1">
<summary>Solution</summary>

Clearly $m = m_q + h q \equiv m_q \pmod q$. Modulo $p$: $m \equiv m_q + q_{\text{inv}} q (m_p - m_q) \equiv m_q + 1 \cdot (m_p - m_q) = m_p \pmod p$. Since $0 \le m_q < q$ and $0 \le h < p$, $0 \le m < pq$.

</details>

### Tier 4: Comparative & Critical Thinking

**Exercise 4.** Why does **Garner's formula** only need a single $(k/2)$-bit inverse $q^{-1} \bmod p$ without keeping $M = pq$ in intermediate steps? How does this scale to Multi-Prime RSA ($n = p q r$)?

<details markdown="1">
<summary>Solution</summary>

The direct formula multiplies large $M_i \approx M$ and reduces modulo $M$, whereas Garner operates on residues of the smaller moduli. In Multi-Prime RSA ($n = pqr$), multiplication cost drops to $3 \cdot (k/3)^2 = k^2 / 3$ with exponents one-third as long, giving nearly a $9\times$ speedup!

</details>

### Tier 5: Exploratory

**Exercise 5.** Look up CRT's role in **Asmuth–Bloom secret sharing** and **Håstad's broadcast attack** against unpadded RSA with small exponent $e = 3$ sent to $3$ recipients.

**Additional Practice.**

**Exercise 6.** Run `test_crt()` in `labs/chapter08/test_lab08.py` to verify that `crt()` in `lab08_euclid_crt.py` recovers RSA message `m = 65` from `(mp, mq)`.

<details markdown="1">
<summary>Solution</summary>

`crt([mp, mq], [p, q])` returns `(65, 3233)`, restoring `m = 65`.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- CRT gives the ring isomorphism $\mathbb{Z}/M\mathbb{Z} \cong \prod \mathbb{Z}/m_i\mathbb{Z}$ for pairwise coprime moduli $m_i$.
- **RSA-CRT** splits an $n$-bit exponentiation into two $(n/2)$-bit ones and recombines via Garner's formula for a ~4× speedup.
- Implementations must verify $\tilde{s}^e \equiv m \pmod n$ to defeat the **Bellcore fault attack**.

</div>

## References

- J. Katz, Y. Lindell. *Introduction to Modern Cryptography*, 3rd ed., CRC Press, 2020, Chapter 9.
- D. Boneh, R. DeMillo, R. Lipton. "On the Importance of Checking Cryptographic Protocols for Faults", *EUROCRYPT 1997*.
