---
layout: post
title: "The Discrete Logarithm Problem (DLP) and One-Wayness"
chapter: '09'
order: 1
lang: en
categories:
- chapter09
excerpt: "Formal definition of the Discrete Logarithm Problem in a cyclic group G = ⟨g⟩, computational asymmetry vs. real logarithms, and one-way function foundations."
---

<div class="textbook-objectives" markdown="1">

**Learning Objectives.** After this lesson, you will be able to:

- state the **Discrete Logarithm Problem (DLP)** formally over any finite cyclic group $G = \langle g \rangle$;
- explain why inverting $g^x$ over $\mathbb{R}$ is trivial whereas inverting $g^x \bmod p$ is computationally asymmetric;
- distinguish generic black-box group bounds ($\Omega(\sqrt{\lvert G \rvert})$) from structure-exploiting attacks in $(\mathbb{Z}/p\mathbb{Z})^\times$.

</div>

## Opening Problem

Computing $3^{45} \bmod 101$ takes just 6 multiplications via Square-and-Multiply (Lesson 08.05): the answer is $55$. Yet given $p = 101$, $g = 3$, and $h = 55$, how do we recover $x = 45$? Over the real numbers, $\log_3(55) = \ln(55)/\ln(3)$ solves it immediately because $3^x$ is strictly increasing! In modular arithmetic, however, $3^x \bmod p$ jumps erratically like dice rolls!

**Question:** What turns modular exponentiation into a candidate **one-way function**, and how is the Discrete Logarithm Problem (DLP) formally defined?

## Intuition and Exploration

Over $\mathbb{R}$, if $3^x$ is smaller than $h$ you increase $x$; if larger, you decrease $x$ (binary search finishes instantly). Modulo $p$, wrapping around the circle destroys ordering: incrementing $x$ by $1$ scrambles $g^x \bmod p$ with zero monotonic clue. Without ordering to guide a search, inverting $x \mapsto g^x \bmod p$ becomes intractable for large primes.

## Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">
**Definition 1 (Discrete Logarithm Problem — DLP).** Let a group-generation algorithm $\mathcal{G}(1^\lambda)$ output a cyclic group $G$ of order $q$ and generator $g$. Sample $x \leftarrow \mathbb{Z}_q$ uniformly and set $h = g^x$. Given $(G, q, g, h)$, the adversary $\mathcal{A}$ must output $x' \in \mathbb{Z}_q$ such that $g^{x'} = h$ (written $x' = \log_g h$).

DLP is **hard** relative to $\mathcal{G}$ if for every PPT adversary $\mathcal{A}$:
$$\Pr\big[\mathcal{A}(G, q, g, g^x) = x\big] \le \operatorname{negl}(\lambda).$$
</div>

<div class="textbook-statement" markdown="1">
**One-Way Function Property.** If DLP is hard for $\mathcal{G}$, then $f_{G,g} : \mathbb{Z}_q \to G$ defined by $f_{G,g}(x) = g^x$ is a **family of one-way functions** (forward evaluation takes $O(\log q)$ group operations, while generic inversion requires at least $\Omega(\sqrt{q})$ operations—Shoup's Lower Bound, 1997).
</div>

## Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (Scrambling Behavior of $3^x \bmod 17$).**
For $p = 17$, $g = 3$ (order $16$), consider $x \mapsto 3^x \bmod 17$:

| $x$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $3^x \bmod 17$ | 1 | 3 | 9 | 10 | 13 | 5 | 15 | 11 | 16 | 14 | 8 | 7 | 4 | 12 | 2 | 6 |

Notice how the bottom row ($1, 3, 9, 10, 13, 5, \dots$) hops unpredictably with no monotonic pattern for guessing $x$.
</div>

## Applications

- **Diffie–Hellman & X25519 Key Exchange:** Almost every TLS 1.3 handshake relies on DLP (and related CDH/DDH assumptions) over elliptic curves or $(\mathbb{Z}/p\mathbb{Z})^\times$.
- **Schnorr, DSA, and EdDSA Signatures:** Public key $Y = g^x$ hides the secret key $x = \log_g Y$.
- **Pedersen Commitments:** $C = g^m h^r$ achieves additively homomorphic, information-theoretically hiding commitments under DLP.

## Exercises and Extensions

### Tier 1: Computational

**Exercise 1.** Using the table for $3^x \bmod 17$ in Example 1, find $\log_3 12 \pmod{17}$ and $\log_3 8 \pmod{17}$.

<details markdown="1">
<summary>Solution</summary>

From the table: $3^{13} \equiv 12 \pmod{17} \implies \log_3 12 = 13$, and $3^{10} \equiv 8 \pmod{17} \implies \log_3 8 = 10$.

</details>

### Tier 2: Conceptual

**Exercise 2.** Why is solving $g \cdot x \equiv h \pmod p$ ("exponentiation" in the additive group $\mathbb{Z}_p$) **easy** ($O(\log p)$), whereas solving $g^x \equiv h \pmod p$ (DLP in the multiplicative group) is **hard**?

<details markdown="1">
<summary>Solution</summary>

In $(\mathbb{Z}_p, +)$, repeated group addition is simply modular multiplication $x \cdot g \equiv h \pmod p$, solved immediately by Extended Euclid: $x \equiv h \cdot g^{-1} \pmod p$ in $O(\log p)$ time. In $(\mathbb{Z}/p\mathbb{Z})^\times$, no analogous fast "exponent division" algorithm exists.

</details>

### Tier 3: Analytical & Proofs

**Exercise 3.** Prove the discrete-logarithm addition law: if $g$ has order $q$, then for all $h_1, h_2 \in \langle g \rangle$:
$$\log_g(h_1 \cdot h_2) \equiv \log_g(h_1) + \log_g(h_2) \pmod q.$$

<details markdown="1">
<summary>Solution</summary>

Let $x_1 = \log_g(h_1)$ and $x_2 = \log_g(h_2)$, so $h_1 = g^{x_1}$ and $h_2 = g^{x_2}$. Then $h_1 \cdot h_2 = g^{x_1 + x_2} = g^{(x_1 + x_2) \bmod q}$ (since $g^q = 1$). By uniqueness of the exponent modulo $q$, $\log_g(h_1 \cdot h_2) \equiv x_1 + x_2 \pmod q$.

</details>

### Tier 4: Comparative & Critical Thinking

**Exercise 4.** Shoup's 1997 theorem proves that any **generic** black-box group algorithm requires $\Omega(\sqrt{q})$ steps. Why then must $(\mathbb{Z}/p\mathbb{Z})^\times$ use **2048–3072-bit** primes instead of 256-bit primes (which would already give $\sqrt{2^{256}} = 2^{128}$ generic security)?

<details markdown="1">
<summary>Solution</summary>

Because $(\mathbb{Z}/p\mathbb{Z})^\times$ is **not** a black-box group: attackers exploit its integer representation via **Index Calculus / the Number Field Sieve (NFS)** in sub-exponential $L_p[1/3]$ time, breaking 256-bit primes in milliseconds! Only groups lacking efficient Index Calculus (like elliptic curves) achieve 128-bit security at 256-bit size.

</details>

### Tier 5: Exploratory

**Exercise 5.** Look up **Shor's Quantum Algorithm (1994)** and why a fault-tolerant quantum computer solves DLP in polynomial $O(\log^3 q)$ time for both $(\mathbb{Z}/p\mathbb{Z})^\times$ and elliptic curves, driving the global migration to Post-Quantum Cryptography.

**Additional Practice.**

**Exercise 6.** Verify the full $3^x \bmod 17$ table ($x = 0, \dots, 15$) in Python and check the addition law for $h_1 = 10$ and $h_2 = 11$.

<details markdown="1">
<summary>Solution</summary>

$\log_3(10) = 3$, $\log_3(11) = 7$, and $10 \times 11 \equiv 8 \pmod{17}$ has $\log_3(8) = 10 = 3 + 7 \pmod{16}$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- The Discrete Logarithm Problem (DLP) asks for $x \in \mathbb{Z}_q$ given $h = g^x$ in a cyclic group $G = \langle g \rangle$.
- Modular reduction destroys monotonicity, making $x \mapsto g^x$ a candidate one-way function.
- Generic black-box attacks take $\Omega(\sqrt{q})$ steps, though $(\mathbb{Z}/p\mathbb{Z})^\times$ also admits sub-exponential Index Calculus attacks.

</div>

## References

- J. Katz, Y. Lindell. *Introduction to Modern Cryptography*, 3rd ed., CRC Press, 2020, Chapter 9.
- V. Shoup. "Lower Bounds for Discrete Logarithms and Related Problems", *EUROCRYPT 1997*.
