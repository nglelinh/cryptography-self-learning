---
layout: post
title: "Proofs by reduction and the hybrid argument"
chapter: '03'
order: 4
lang: en
categories:
- chapter03
excerpt: "Two proof techniques of modern cryptography: a reduction turns an adversary against the system into an adversary against a component; the hybrid argument walks through a chain of intermediate distributions, losing a factor equal to the number of steps; applied to many PRG samples and to stretching PRG output."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you should be able to:

- write a proof by reduction following the standard template, tracking running time and advantage;
- state and prove the hybrid lemma;
- prove that $q$ independent PRG samples cannot be told apart from $q$ random strings, with a loss factor of $q$;
- prove that a PRG with 1 bit of stretch gives a PRG with any polynomial stretch;
- read the concrete meaning of "security loss" when choosing parameters.

</div>

## Opening Problem

In modern cryptography, we almost never prove unconditionally that a protocol is \"unbreakable.\" Instead, we prove something sharper: *if anyone breaks protocol $\Pi$, we can wrap that attacker as a black box to break the underlying primitive $P$*.

**Question:** How do **security reductions** and the **hybrid argument** work, and why does the concrete security loss factor in a reduction directly impact real-world key-size selection?

## Intuition and Exploration

A reduction builds a bridge by contrapositive: rather than solving the hard problem ourselves, we turn any adversary $\mathcal{A}$ breaking $\Pi$ into a wrapper $\mathcal{B}$ breaking the assumption $P$. When a protocol invokes a PRG or PRF $q$ times, a hybrid argument swaps one instance at a time from real to ideal across games $H_0, H_1, \dots, H_q$ so each adjacent pair differs by just one primitive call.

## Formal Definitions and Main Results

### The reduction template

We cannot prove that PRGs or PRFs exist (Lesson 03.01). Instead, we prove statements of the form: **if** component $P$ is secure, **then** the system $\Pi$ built from $P$ is secure. The proof is a constructive contradiction.

<div class="textbook-statement" markdown="1">
**Template.** Suppose an adversary $\mathcal{A}$ breaks $\Pi$ with advantage $\varepsilon$ in time $t$.

1. Build an algorithm $\mathcal{B}$ that uses $\mathcal{A}$ as a black box and attacks $P$.
2. $\mathcal{B}$ simulates the environment of $\Pi$ for $\mathcal{A}$, using the challenge it receives about $P$.
3. Show: when the challenge is "real", $\mathcal{A}$ sees exactly the experiment for $\Pi$; when the challenge is "random", $\mathcal{A}$ sees an experiment it cannot win with probability above $\tfrac12$.
4. Conclude: $\mathcal{B}$ has advantage at least $\varepsilon / L$ in time $t + t'$, where $L$ is the **loss** (usually a polynomial) and $t'$ the simulation time.

If $P$ is secure, $\varepsilon / L$ must be negligible, and so is $\varepsilon$ (Proposition 1 of Lesson 03.01).
</div>

The proof of Theorem 2 of Lesson 03.02 (the pseudo one-time pad) is an example with $L = 1$.

### The hybrid lemma

Many proofs need to move from the "real" distribution to the "ideal" one through many small steps, each replacing one component.

<div class="textbook-theorem" markdown="1">
**Lemma 1 (Hybrid).** Let $H_0, H_1, \dots, H_q$ be distributions and $D$ a distinguisher. Let $p_i = \Pr[D(H_i) = 1]$. Then:

1. $\lvert p_0 - p_q \rvert \le \sum_{i=1}^{q} \lvert p_{i-1} - p_i \rvert$;
2. if $\lvert p_0 - p_q \rvert = \delta$, choosing $i$ uniformly in $\{1, \dots, q\}$ gives $\mathbb{E}_i[p_{i-1} - p_i] = (p_0 - p_q)/q$, so some $i$ has $\lvert p_{i-1} - p_i \rvert \ge \delta / q$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** $p_0 - p_q = \sum_{i=1}^{q} (p_{i-1} - p_i)$ (a telescoping sum). (1) is the triangle inequality. (2): the average of the $q$ terms is $(p_0 - p_q)/q$, so at least one term has absolute value at least $\lvert p_0 - p_q \rvert / q$.
</div>

The point of (2): the distinguisher does not need to know which $i$ is good; picking $i$ at random already gives average advantage $\delta / q$.

## Worked Examples and Computation

### Application 1: many PRG samples

<div class="textbook-theorem" markdown="1">
**Theorem 1.** If $G$ is a PRG, then for every polynomial $q$, the distribution $(G(s_1), \dots, G(s_q))$ with independent uniform $s_i$ cannot be told apart from uniform $(r_1, \dots, r_q)$. Concretely, if every distinguisher running in time $t$ has advantage at most $\varepsilon$ on one sample, then every distinguisher running in time about $t$ has advantage at most $q \varepsilon$ on $q$ samples.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Define $H_i = (r_1, \dots, r_i, G(s_{i+1}), \dots, G(s_q))$: the first $i$ samples random, the rest from $G$. So $H_0$ is the "real" distribution and $H_q$ the "ideal" one. Suppose $D$ distinguishes $H_0$ from $H_q$ with advantage $\delta$.

Build $D'$ that receives a string $w$: pick $i$ uniformly in $\{1, \dots, q\}$, generate random $r_1, \dots, r_{i-1}$ and $G(s_{i+1}), \dots, G(s_q)$ itself (it knows $G$ and picks the seeds), put $w$ in position $i$ and run $D$. If $w = G(s)$, $D$ sees exactly $H_{i-1}$; if $w$ is random, $D$ sees exactly $H_i$. By Lemma 1(2), the advantage of $D'$ is $\delta / q$. Since that advantage is at most $\varepsilon$, we get $\delta \le q\varepsilon$.
</div>

<div class="textbook-example" markdown="1">
**Example 1 (lab).** A "leaky" PRG gives 16-bit samples whose last bit equals the parity of the rest with probability $2\varepsilon$, and is random otherwise. The one-sample distinguisher (check the parity) has advantage exactly $\varepsilon = 0.05$. With $q$ samples, the "majority" distinguisher outputs 1 when more than half of the samples match their parity:

| $$q$$ | 1 | 4 | 16 | 64 |
|---|---|---|---|---|
| Simulated advantage (20 000 trials) | 0.054 | 0.072 | 0.150 | 0.285 |
| Exact advantage | 0.050 | 0.075 | 0.154 | 0.288 |
| Hybrid bound $$q\varepsilon$$ | 0.05 | 0.2 | 0.8 | 3.2 |

The advantage grows with $q$ but much more slowly than the bound $q\varepsilon$ (here roughly like $\varepsilon\sqrt{q}$). The hybrid bound is a safe upper bound: it holds for **every** distinguisher, including ones better than majority.
</div>

~~~python
from lab03_prg_distinguisher import multi_sample_advantage_exact
print([round(multi_sample_advantage_exact(q, 0.05), 3) for q in (1, 4, 16, 64)])
# [0.05, 0.075, 0.154, 0.288]
~~~

### Application 2: stretching PRG output

<div class="textbook-theorem" markdown="1">
**Theorem 2.** Let $G : \{0,1\}^n \to \{0,1\}^{n+1}$ be a PRG. For a polynomial $p$, define $G^{(p)}(s)$: set $s_0 = s$; for $i = 1, \dots, p$, write $G(s_{i-1}) = s_i \,\|\, b_i$ ($s_i$ has $n$ bits, $b_i$ is one bit); output $b_1 b_2 \dots b_p$. Then $G^{(p)}$ is a PRG stretching $n$ bits to $p$ bits.
</div>

<div class="textbook-proof" markdown="1">
**Proof sketch.** Hybrid $H_j$: the first $j$ bits truly random, the state $s_j$ uniform, the rest generated from $s_j$ as in $G^{(p)}$. $H_0$ is $G^{(p)}(s)$; $H_p$ is $p$ random bits. $H_{j-1}$ and $H_j$ differ in a single call to $G$: in $H_{j-1}$ the pair $(s_j, b_j) = G(s_{j-1})$ with uniform $s_{j-1}$; in $H_j$ that pair is $n+1$ uniform bits. A distinguisher for $H_{j-1}, H_j$ gives a distinguisher for $G$. By Lemma 1, the total advantage is at most $p$ times the advantage against $G$.
</div>

Theorem 2 shows that 1 bit of stretch is enough: any polynomial stretch can be reached. This is also the structure of stateful stream ciphers: update the state and output part of it at each step (Chapter 04).

## Applications

### The concrete meaning of loss

<div class="textbook-statement" markdown="1">
**Security loss.** A reduction with loss $L$ says: the advantage against the system is at most $L$ times the advantage against the component. To get $2^{-64}$ for the system when $L = q = 2^{30}$ (say $2^{30}$ sessions), the component must reach $2^{-94}$. This is why standards leave a wide margin (128- or 256-bit keys) and limit the amount of data encrypted under one key.
</div>

## Exercises and Extensions

### Tier 1: Computational

**Exercise 1.** In a hybrid argument with $q = 2^{20}$ steps ($H_0, H_1, \dots, H_q$), suppose every adjacent pair $H_{i-1}, H_i$ has distinguishing advantage at most $\varepsilon_{\mathrm{PRG}} = 2^{-80}$. Apply the hybrid lemma to bound the advantage between $H_0$ and $H_q$.

<details markdown="1">
<summary>Solution</summary>

$\lvert \Pr[D(H_0)=1] - \Pr[D(H_q)=1] \rvert \le \sum_{i=1}^q \lvert \Pr[D(H_{i-1})=1] - \Pr[D(H_i)=1] \rvert \le q \cdot \varepsilon_{\mathrm{PRG}} = 2^{20} \cdot 2^{-80} = 2^{-60}$.

</details>

### Tier 2: Conceptual

**Exercise 2.** To prove protocol $\Pi$ is secure assuming primitive $P$ is secure, which direction must the reduction go: \"given $\mathcal{A}$ breaking $\Pi$, build $\mathcal{B}$ breaking $P$,\" or the reverse? Explain.

<details markdown="1">
<summary>Solution</summary>

It must go **\"given $\mathcal{A}$ breaking $\Pi$, build $\mathcal{B}$ breaking $P$.\"** By contrapositive, this says \"if $P$ is secure, then $\Pi$ is secure.\" The reverse direction would only prove the useless statement that $P$ is secure if $\Pi$ is.

</details>

### Tier 3: Analytical & Proofs

**Exercise 3.** Given a 1-bit-stretching PRG $G : \{0, 1\}^n \to \{0, 1\}^{n+1}$, explain how a $k$-step hybrid argument on the Blum–Micali iteration (stretching $n$ bits to $n+k$ bits) bounds the distinguishing advantage by $k \cdot \varepsilon_G$.

<details markdown="1">
<summary>Solution</summary>

Define hybrids $H_0, \dots, H_k$ where $H_i$ replaces the first $i$ output bits with truly random bits and the current state with a uniform seed $s_i \leftarrow \{0, 1\}^n$, then runs the remaining $k - i$ steps. Adjacent hybrids $H_{i-1}$ and $H_i$ differ by a single replacement of $G(s_{i-1})$ with a uniform $(n+1)$-bit string, so each gap is at most $\varepsilon_G$, summing to at most $k \cdot \varepsilon_G$.

</details>

### Tier 4: Comparative & Critical Thinking

**Exercise 4.** One reduction has a loose loss factor of $q^2$ (for $q = 2^{30}$ users), while another is tight (loss factor $1$). How does this change the underlying key strength required to guarantee 128-bit concrete security?

<details markdown="1">
<summary>Solution</summary>

With a tight reduction (loss $1$), a 128-bit primitive suffices. With loss $q^2 = 2^{60}$, guaranteeing $q^2 \varepsilon \le 2^{-128}$ demands $\varepsilon \le 2^{-188}$ from the primitive—forcing 192- or 256-bit keys if we rely strictly on the proven bound.

</details>

### Tier 5: Exploratory

**Exercise 5.** Explore why modern signature and key-exchange designs (such as Ed25519 and TLS 1.3) actively target **tight multi-user security reductions**.

**Additional Practice.**

**Exercise 1.** Explain why, in the proof of Theorem 1, $D'$ runs in polynomial time.

<details markdown="1">
<summary>Answer</summary>

$D'$ generates at most $q - 1$ strings (each in polynomial time: sample at random or compute $G$), then runs $D$ once. $q$ is a polynomial and $D$ runs in polynomial time, so the total is polynomial.

</details>

**Exercise 2.** Let $G$ be a PRG stretching $n$ to $2n$ bits. Prove that $G'(s) = G(G_0(s)) \,\|\, G_1(s)$ (with $G(s) = G_0(s) \,\|\, G_1(s)$) is a PRG stretching $n$ to $3n$ bits.

<details markdown="1">
<summary>Answer</summary>

Three distributions: $H_0 = G'(s)$; $H_1 = G(u) \,\|\, v$ with $(u, v)$ uniform on $2n$ bits; $H_2$ uniform on $3n$ bits. $H_0$ and $H_1$ differ only by replacing $G(s)$ with a uniform string: a distinguisher for them gives a distinguisher for $G$ (compute $G$ on the first half of the challenge). $H_1$ and $H_2$ differ by replacing $G(u)$ with a uniform string, again giving a distinguisher for $G$. The total advantage is at most $2\varepsilon$.

</details>

**Exercise 3.** In Example 1, why does the majority distinguisher not reach the bound $q\varepsilon$?

<details markdown="1">
<summary>Answer</summary>

The number of samples matching their parity is $\mathrm{Binomial}(q, \tfrac12 + \varepsilon)$ versus $\mathrm{Binomial}(q, \tfrac12)$. The means differ by $q\varepsilon$ but the standard deviation is about $\sqrt{q}/2$, so the ability to separate them grows like $\varepsilon\sqrt{q}$, not $q\varepsilon$. The hybrid bound does not know this structure, so it is looser.

</details>

**Exercise 4.** What does one hybrid step of Theorem 2 assume about $s_{j-1}$? What happens if $s_{j-1}$ is not uniform?

<details markdown="1">
<summary>Answer</summary>

It needs $s_{j-1}$ to be uniform and hidden from the distinguisher (in $H_{j-1}$ it is a fresh uniform seed). If it is not uniform, the PRG assumption does not apply to the call $G(s_{j-1})$ and the hybrid step fails. This is why, in a stream cipher, leaking the internal state destroys the security of all later output.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- Reduction: turn an adversary against the system into one against a component; track time and loss.
- Hybrid lemma: the advantage across $q$ steps is at most the sum of the per-step advantages; picking a random step gives advantage $\delta / q$.
- $q$ PRG samples lose a factor $q$; a PRG with 1 bit of stretch can be stretched arbitrarily.
- Loss is concrete: it determines key length and the amount of data allowed per key.

</div>

## References

- J. Katz, Y. Lindell. *Introduction to Modern Cryptography*, 3rd ed., CRC Press, 2020, chapters 3 and 8.
- D. Boneh, V. Shoup. *A Graduate Course in Applied Cryptography*, online edition, chapter 3.
- O. Goldreich. *Foundations of Cryptography, Volume 1: Basic Tools*, Cambridge University Press, 2001, chapter 3.
- M. Bellare, P. Rogaway. "The Security of Triple Encryption and a Framework for Code-Based Game-Playing Proofs". EUROCRYPT 2006.
