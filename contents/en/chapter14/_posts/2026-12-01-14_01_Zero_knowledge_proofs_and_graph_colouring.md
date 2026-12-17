---
layout: post
title: "Zero-Knowledge Proofs and Graph Colouring"
chapter: '14'
order: 1
lang: en
categories:
- chapter14
excerpt: "Completeness, soundness, and zero-knowledge via simulators, illustrated by the interactive 3-colouring protocol."
---

<div class="textbook-objectives" markdown="1">

**Learning Objectives.** After this lesson, you will be able to:

- state the formal definitions of **completeness**, **soundness**, and **zero-knowledge**;
- explain how a **simulator** captures the idea that a verifier learns nothing;
- analyze the interactive **graph 3-colouring** protocol and its soundness amplification.

</div>

## Opening Problem

Alice wants to convince Bob that she knows a valid $3$-colouring of a $100$-vertex map so that no two adjacent vertices share a colour. Sending the colouring directly exposes her secret and lets Bob forward it to anyone else. How can Alice make Bob $99.999\%$ confident she holds a valid colouring while revealing zero information about it?

## Intuition and Discovery

The trick is **commit first, randomize every round**. In each round, Alice applies a fresh random permutation to the three colour labels, locks every vertex's permuted colour inside a sealed commitment box, and places all boxes on the table. Bob picks **one single edge** $(u, v)$ and asks Alice to open only boxes $u$ and $v$.

Because of the random permutation, Bob always sees two uniformly random distinct colours — revealing nothing about the underlying colouring. If Alice cheated (leaving at least one monochromatic edge), Bob catches her with probability at least $1/|E|$ per round.

## Definitions and Main Results

An interactive proof system $(P, V)$ for an $\mathrm{NP}$ language $L$ with witness $w$ satisfies:

1. **Completeness:** if $x \in L$ and $P$ holds a valid witness $w$, then $\Pr[\langle P(w), V \rangle(x) = 1] = 1$.
2. **Soundness:** if $x \notin L$, for every cheating prover $P^*$, $\Pr[\langle P^*, V \rangle(x) = 1]$ is negligible (or bounded by $\varepsilon < 1$, shrinking to $\varepsilon^t$ after $t$ independent rounds).
3. **Zero-Knowledge:** there exists a probabilistic polynomial-time **simulator** $S$ without access to $w$ whose output distribution $S(x)$ is indistinguishable (perfectly, statistically, or computationally) from $\mathrm{View}_V\langle P(w), V \rangle(x)$.

For **graph 3-colouring** on $G = (V, E)$, repeating the commit–challenge–open round $t = k|E|$ times reduces a cheating prover's success probability to:

$$\left(1 - \frac{1}{|E|}\right)^{k|E|} \le e^{-k}.$$

Zero-knowledge follows from the **hiding** property of the commitment: the simulator guesses an edge $(u, v)$, commits to two random distinct colours on $u, v$ and dummy values elsewhere, and **rewinds** whenever $V$ queries a different edge.

## Worked Example

For a graph with $|E| = 12$ edges, achieving soundness error at most $2^{-40} \approx e^{-27.73}$ requires:

$$t \ge 12 \cdot 40 \cdot \ln 2 \approx 332.7 \implies t = 333 \text{ rounds}.$$

Under a random permutation $\pi \in S_3$, any edge reveals one of the $6$ ordered pairs of distinct colours uniformly at random, independent of the true colouring.

## Applications

Because 3-colouring is **NP-complete**, the Goldreich–Micali–Wigderson (1986) theorem implies every statement in $\mathrm{NP}$ admits a zero-knowledge proof via reduction to 3-colouring. Although the reduction overhead is impractical directly, it establishes the theoretical foundation for modern private authentication and verifiable computation.

## Exercises and Extensions

### Tier 1: Computational

For a graph with $|E| = 20$ edges, how many independent rounds of the 3-colouring protocol guarantee soundness error below $e^{-10}$?

<details markdown="1">
<summary>Hint / Solution</summary>
Using $(1 - 1/20)^t \le e^{-t/20} \le e^{-10}$ gives $t \ge 200$ (precisely, $t \ge -10/\ln(0.95) \approx 194.96$, so $195$ rounds suffice).
</details>

### Tier 2: Proof / Application

Explain why the **binding** property of $\mathrm{Com}$ is essential for the soundness of the 3-colouring protocol.

<details markdown="1">
<summary>Hint / Solution</summary>
Without binding, a cheating prover could send dummy commitments and wait to see which edge $(u, v)$ Bob chooses before opening them to two distinct colours, succeeding with probability $1$ even on non-3-colourable graphs.
</details>

### Tier 3: Analysis

What fails in soundness if Alice can predict Bob's edge choice? What flavour of zero-knowledge is obtained when the commitment is only computationally hiding?

<details markdown="1">
<summary>Hint / Solution</summary>
If Alice knows $(u, v)$ in advance, she only colours those two vertices differently and succeeds with probability $1$. A computationally hiding commitment yields **computational zero-knowledge**.
</details>

### Tier 4: Practice / Coding

Write a short Python simulation running $1000$ rounds of the 3-colouring protocol on the cycle $C_5$ (3-colourable) and $K_4$ (not 3-colourable) to measure empirical acceptance rates.

<details markdown="1">
<summary>Hint / Solution</summary>
On $C_5$ the acceptance rate is $100\%$. On $K_4$ ($6$ edges), any 3-colouring leaves at least one monochromatic edge, so per-round acceptance is at most $5/6 \approx 83.3\%$.
</details>

### Tier 5: Exploratory

Compare perfect, statistical, and computational zero-knowledge. Why do practical systems strongly prefer constant-round proofs over $O(|E|)$-round protocols?

**Additional Practice.**

1. Compute the expected number of simulator attempts to generate $t = 50$ valid rounds when $|E| = 10$.
2. Show why omitting the random colour permutation leaks structural information about the colouring.

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- Zero-knowledge proofs satisfy **completeness**, **soundness**, and **zero-knowledge** (via a simulator $S$).
- The **3-colouring protocol** combines random colour permutations $\pi \in S_3$ with binding–hiding commitments to achieve soundness error $(1 - 1/|E|)^t$.
- By NP-completeness, every statement in $\mathrm{NP}$ has a zero-knowledge proof.

</div>

## References

- Goldwasser, S., Micali, S., & Rackoff, C. (1985). *The Knowledge Complexity of Interactive Proof-Systems*. STOC.
- Goldreich, O., Micali, S., & Wigderson, A. (1991). *Proofs that Yield Nothing but Their Validity*. Journal of the ACM.
- Boneh, D., & Shoup, V. *A Graduate Course in Applied Cryptography*.
