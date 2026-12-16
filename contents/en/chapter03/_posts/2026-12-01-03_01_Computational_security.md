---
layout: post
title: "Computational security, the security parameter and negligible advantage"
chapter: '03'
order: 1
lang: en
categories:
- chapter03
excerpt: "Giving up perfect secrecy in exchange for short keys: the adversary has bounded resources and an advantage small enough to ignore; the concrete (t, ε) formulation and the asymptotic one with a security parameter, polynomial time and negligible functions."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you should be able to:

- explain the two relaxations of perfect secrecy: bounded resources and a small allowed advantage;
- state security in the concrete $(t, \varepsilon)$ form and in the asymptotic form;
- define negligible functions and prove their closure properties;
- estimate brute-force time as a function of key length.

</div>

## Opening Problem

Chapter 02 proved an unbreakable barrier: perfect secrecy requires keys at least as long as the total plaintext. For the modern Internet to run on 128- or 256-bit keys, cryptography must relax Shannon's ideal model in exactly two practical ways.

**Question:** What are the two relaxations defining **computational security**, and how does the concrete $(t, \varepsilon)$ formulation differ from the asymptotic (PPT + negligible $\mathrm{negl}(n)$) formulation?

## Intuition and Exploration

Real adversaries do not possess infinite time, and a success probability of $2^{-128}$ is physically indistinguishable from zero. Restricting attackers to probabilistic polynomial time (PPT) and permitting advantages smaller than every inverse polynomial bypasses Shannon's key-length wall while preserving airtight proofs.

### Two relaxations

Chapter 02 ended at a wall: perfect secrecy needs a key as long as the message (Lesson 02.04). Modern cryptography gets past it with two relaxations, both already visible in the AES-128 example of Lesson 02.04:

1. **The adversary has bounded resources.** We do not need to resist someone who lists all $2^{128}$ keys, only adversaries with a "reasonable" running time.
2. **Winning with very small probability is allowed.** An adversary who guesses a 128-bit key at random succeeds with probability $2^{-128}$; no short-key scheme can rule this out, so we accept it.

Both relaxations are needed. Without bounding resources, Proposition 1 of Lesson 02.04 gives the adversary a large win. If we demand advantage exactly 0, the adversary who guesses the key in one step (very little time) already has positive advantage.

## Formal Definitions and Main Results

### The concrete formulation

<div class="textbook-definition" markdown="1">
**Definition 1 ($(t, \varepsilon)$-security).** A scheme is $(t, \varepsilon)$-secure (for a given game, for example $\mathsf{PrivK}^{\mathsf{eav}}$) if every adversary running in time at most $t$ has advantage at most $\varepsilon$.
</div>

<div class="textbook-example" markdown="1">
**Example 1.** Suppose the best attack on a scheme with $n$-bit keys is brute force. An adversary trying $t$ keys wins with probability about $t / 2^n$, so the scheme is $(t, t/2^n)$-secure. With $n = 128$ and $t = 2^{60}$ trials: $\varepsilon \approx 2^{-68}$.
</div>

Brute-force time for a system testing $10^{18}$ keys per second. This is a very large number: for comparison, the whole Bitcoin mining network in 2025 computed roughly $10^{20}$ to $10^{21}$ SHA-256 hashes per second, using hardware built for that single computation.

| Key length | Number of keys | Time |
|---|---|---|
| 56 bits (DES) | $$7.2 \cdot 10^{16}$$ | 0.07 seconds |
| 64 bits | $$1.8 \cdot 10^{19}$$ | 18 seconds |
| 80 bits | $$1.2 \cdot 10^{24}$$ | about 14 days |
| 128 bits | $$3.4 \cdot 10^{38}$$ | about $$10^{13}$$ years |
| 256 bits | $$1.2 \cdot 10^{77}$$ | about $$3.7 \cdot 10^{51}$$ years |

The age of the universe is about $1.4 \cdot 10^{10}$ years. This is why 128-bit keys are considered enough for symmetric ciphers, provided no attack does better than brute force.

The concrete formulation is what practitioners use to choose parameters. Its drawbacks: it depends on the machine model and the unit of time, and general theorems are awkward to state.

### The asymptotic formulation

Instead of fixing one key length, we view a scheme as a family indexed by a **security parameter** $n$ (usually the key length). Honest users run in time polynomial in $n$; so does the adversary; and the advantage must shrink faster than every inverse polynomial.

<div class="textbook-definition" markdown="1">
**Definition 2 (Negligible function).** A function $\varepsilon : \mathbb{N} \to \mathbb{R}_{\ge 0}$ is **negligible** if for every polynomial $p$ there is $N$ such that $\varepsilon(n) < 1/p(n)$ for all $n > N$. Equivalently: for every constant $c > 0$, $\varepsilon(n) < n^{-c}$ for all large enough $n$.
</div>

Examples: $2^{-n}$, $2^{-\sqrt{n}}$, $n^{-\log_2 n}$ are negligible; $n^{-10}$ and $1/n$ are not.

<div class="textbook-definition" markdown="1">
**Definition 3 (Asymptotic security).** A scheme is secure if for every probabilistic polynomial-time (PPT) adversary $\mathcal{A}$ there is a negligible function $\mathsf{negl}$ such that the advantage of $\mathcal{A}$ at parameter $n$ is at most $\mathsf{negl}(n)$.
</div>

<div class="textbook-theorem" markdown="1">
**Proposition 1 (Closure).** If $\varepsilon_1, \varepsilon_2$ are negligible and $p$ is a polynomial, then:

1. $\varepsilon_1 + \varepsilon_2$ is negligible;
2. $p \cdot \varepsilon_1$ is negligible.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** (1) Fix a constant $c$. For large $n$, $\varepsilon_1(n) < n^{-(c+1)}$ and $\varepsilon_2(n) < n^{-(c+1)}$, so the sum is below $2n^{-(c+1)} \le n^{-c}$ when $n \ge 2$.

(2) Suppose $p(n) \le n^d$ for large $n$. Given $c$, take $n$ large enough that $\varepsilon_1(n) < n^{-(c+d)}$; then $p(n)\varepsilon_1(n) < n^{-c}$.
</div>

What (2) means: an adversary who repeats an experiment with negligible success probability a polynomial number of times still succeeds only with negligible probability. This is why the asymptotic definition is "stable": combining secure components in a polynomial way gives a secure system.

<div class="textbook-example" markdown="1">
**Example 2 (asymptotics can mislead).** Is $n^{-10}$ negligible? No: take $c = 11$, then $n^{-10} > n^{-11}$ for all $n > 1$. And $2^{-n}$ is negligible. Yet for $n < 59$ we have $2^{-n} > n^{-10}$: for instance $n = 32$ gives $2^{-32} \approx 2.3 \cdot 10^{-10}$ but $32^{-10} \approx 8.9 \cdot 10^{-16}$. Asymptotic statements only speak about large enough $n$; when picking real parameters you must go back to concrete numbers.
</div>

### Why "polynomial time"?

- Honest algorithms (key generation, encryption, decryption) run in polynomial time; the adversary should not be restricted more than honest users.
- Polynomials are closed under composition: an adversary that calls a polynomial-time procedure a polynomial number of times is still polynomial. This is what makes proofs by reduction (Lesson 03.04) work.
- Increasing $n$ makes honest work grow polynomially while the adversary's work (brute force) grows exponentially. Doubling the key length makes encryption a few times slower but brute force $2^n$ times slower.

<div class="textbook-statement" markdown="1">
**Remember.** Computational security cannot be proved unconditionally with current knowledge: a proof that a secure PRG exists would also prove $\mathrm{P} \ne \mathrm{NP}$. Modern cryptography therefore proves conditional statements: "if problem X is hard, then scheme Y is secure". Lesson 03.04 presents this proof technique.
</div>

## Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (Testing negligible functions).** Consider $f_1(n) = n^{100} \cdot 2^{-n}$ and $f_2(n) = n^{-10}$. Here $f_1$ is **negligible** because exponential $2^n$ eventually dominates every polynomial $n^{c+100}$; by contrast, $f_2$ is **not** negligible because $f_2(n) = 1/p(n)$ for $p(n) = n^{10}$. Concretely, if AES-128 achieves $(t, \varepsilon) = (2^{80}, 2^{-48})$ security, then $t/\varepsilon = 2^{128}$ corresponds to 128-bit security.
</div>

## Applications

Standards bodies like **NIST (SP 800-57)** and the **IETF** translate concrete $(t, \varepsilon)$ security directly into bit-security levels (128-, 192-, 256-bit) to align AES-128, SHA-256, X25519, and RSA-3072 inside a balanced TLS 1.3 cipher suite.

## Exercises and Extensions

### Tier 1: Computational

**Exercise 1.** Which of the following functions of $n$ are negligible ($\mathrm{negl}(n)$): (a) $2^{-\sqrt{n}}$; (b) $n^{-5}$; (c) $2^{-50}$ (constant); (d) $n^3 \cdot 2^{-n/2}$?

<details markdown="1">
<summary>Solution</summary>

(a) and (d) are negligible (decaying faster than every $1/n^c$). (b) is an inverse polynomial and (c) does not vanish as $n \to \infty$, so neither is negligible.

</details>

### Tier 2: Conceptual

**Exercise 2.** State the two relaxations that separate computational security from Shannon's perfect secrecy.

<details markdown="1">
<summary>Solution</summary>

(1) Security is required only against **computationally bounded** (PPT / time-$t$) adversaries; (2) the adversary may succeed with a **negligible** probability ($\varepsilon$ or $\mathrm{negl}(n)$) instead of strictly $0$.

</details>

### Tier 3: Analytical & Proofs

**Exercise 3.** Prove closure of negligible functions: if $\varepsilon_1(n), \varepsilon_2(n)$ are negligible and $p(n)$ is any positive polynomial, then both $\varepsilon_1(n) + \varepsilon_2(n)$ and $p(n)\varepsilon_1(n)$ are negligible.

<details markdown="1">
<summary>Solution</summary>

For any positive polynomial $q(n)$, there exist $N_1, N_2$ such that $\varepsilon_1(n) < \frac{1}{2q(n)}$ for $n \ge N_1$ and $\varepsilon_2(n) < \frac{1}{2q(n)}$ for $n \ge N_2$, so $\varepsilon_1(n) + \varepsilon_2(n) < \frac{1}{q(n)}$ for $n \ge \max(N_1, N_2)$. Applying the definition to $p(n)q(n)$ yields $N_3$ with $\varepsilon_1(n) < \frac{1}{p(n)q(n)} \Rightarrow p(n)\varepsilon_1(n) < \frac{1}{q(n)}$ for $n \ge N_3$.

</details>

### Tier 4: Comparative & Critical Thinking

**Exercise 4.** Compare the strengths and limitations of the **asymptotic** versus **concrete** $(t, \varepsilon)$ formulations. Which perspective guides choosing concrete key lengths like 128 or 256 bits in production?

<details markdown="1">
<summary>Solution</summary>

Asymptotic security makes composition proofs clean (closed under polynomial factors) but never tells you what specific $n$ is safe. Concrete $(t, \varepsilon)$ bounds directly determine real-world key lengths and attacker cost; engineers rely on asymptotic proofs to validate constructions and concrete bounds to pick parameters.

</details>

### Tier 5: Exploratory

**Exercise 5.** Look up **NIST SP 800-57 Part 1**'s comparable cryptographic strength table (explaining why 128-bit security pairs AES-128, 256-bit ECC, and 3072-bit RSA) and explain how best-known attack complexities differ across these families.

**Additional Practice.**

**Exercise 1.** Which functions are negligible: $\varepsilon_1(n) = 2^{-n/100}$, $\varepsilon_2(n) = n^{-100}$, $\varepsilon_3(n) = 2^{-\log_2^2 n}$, $\varepsilon_4(n) = 1/\log_2 n$?

<details markdown="1">
<summary>Answer</summary>

$\varepsilon_1$: yes (exponentially small in $n$). $\varepsilon_2$: no (an inverse polynomial). $\varepsilon_3 = n^{-\log_2 n}$: yes, since $\log_2 n$ eventually exceeds every constant $c$. $\varepsilon_4$: no, it decreases more slowly than $1/n$.

</details>

**Exercise 2.** A scheme is $\varepsilon$-secure with $\varepsilon = 2^{-40}$ per session. With $2^{30}$ independent sessions, what is an upper bound on the probability that the adversary wins at least one? Is it acceptable?

<details markdown="1">
<summary>Answer</summary>

By the union bound, at most $2^{30} \cdot 2^{-40} = 2^{-10} \approx 0.001$. One in a thousand is too high for a large system; this is why practical targets are usually $\varepsilon$ around $2^{-64}$ or smaller per session.

</details>

**Exercise 3.** With a system testing $10^{18}$ keys per second, how many key bits are needed so that brute force takes more than 100 years?

<details markdown="1">
<summary>Answer</summary>

100 years $\approx 3.16 \cdot 10^9$ seconds, i.e. $3.16 \cdot 10^{27}$ keys $\approx 2^{91.4}$. At least 92 bits; in practice 128 bits are used for a wide margin.

</details>

**Exercise 4.** Prove: if $\varepsilon$ is negligible then so is $\sqrt{\varepsilon}$.

<details markdown="1">
<summary>Answer</summary>

Fix $c$. For large $n$, $\varepsilon(n) < n^{-2c}$, so $\sqrt{\varepsilon(n)} < n^{-c}$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- Computational security: the adversary has bounded resources and an advantage small enough to ignore.
- Concrete: $(t, \varepsilon)$-security. Asymptotic: every PPT adversary has advantage negligible in the security parameter $n$.
- Negligible functions are closed under addition and multiplication by polynomials.
- A 128-bit key resists brute force for trillions of years; real security also depends on there being no attack better than brute force.

</div>

## References

- J. Katz, Y. Lindell. *Introduction to Modern Cryptography*, 3rd ed., CRC Press, 2020, chapter 3.
- D. Boneh, V. Shoup. *A Graduate Course in Applied Cryptography*, online edition, chapters 2 and 3.
- O. Goldreich. *Foundations of Cryptography, Volume 1: Basic Tools*, Cambridge University Press, 2001.
- NIST SP 800-57 Part 1 Rev. 5. *Recommendation for Key Management*, 2020.
