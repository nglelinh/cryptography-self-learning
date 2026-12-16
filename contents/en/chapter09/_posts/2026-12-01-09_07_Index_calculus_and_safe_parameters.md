---
layout: post
title: "Index Calculus and Choosing Safe Group Parameters"
chapter: '09'
order: 7
lang: en
categories:
- chapter09
excerpt: "Index Calculus and the Number Field Sieve (NFS) solving DLP in Z_p* in sub-exponential L_p[1/3] time, explaining 2048+ bit FFDHE sizes and the shift to ECC."
---

<div class="textbook-objectives" markdown="1">

**Learning Objectives.** After this lesson, you will be able to:

- describe the two phases of **Index Calculus** (collecting $B$-smooth relations and solving linear equations modulo $p-1$);
- contrast exponential $\sqrt{q}$ hardness (elliptic curves) with **sub-exponential $L_p[1/3]$** hardness in $(\mathbb{Z}/p\mathbb{Z})^\times$;
- select standard NIST / RFC 7919 group sizes (FFDHE-2048, FFDHE-3072 vs. P-256 / Curve25519).

</div>

## Opening Problem

In a prime-order-$q$ group with $q \approx 2^{256}$, both BSGS and Pollard's Rho take $2^{128}$ steps. Yet if we pick a 512-bit prime $p$ with a 256-bit subgroup $q \mid (p - 1)$, does $(\mathbb{Z}/p\mathbb{Z})^\times$ achieve 128-bit security? In reality, **Logjam (2015)** shattered 512-bit Diffie–Hellman groups in minutes on standard clusters!

**Question:** Why do **Index Calculus** and the **Number Field Sieve (NFS)** turn 512-bit primes into tissue paper, and how must we size $(p, q)$ safely?

## Intuition and Exploration

Unlike elliptic-curve points (which have no notion of "small prime factors"), integers in $(\mathbb{Z}/p\mathbb{Z})^\times$ can be **$B$-smooth**: factoring completely over a small factor base $\mathcal{B} = \{2, 3, 5, \dots, p_k\}$.
1. **Phase 1 (Relation Collection — Precomputation):** Pick random $r_j$ and compute $g^{r_j} \bmod p$. Whenever it factors smoothly as $\prod p_i^{e_{j,i}}$, taking discrete logs yields a linear equation:
   $$r_j \equiv \sum_{i=1}^k e_{j,i} \log_g(p_i) \pmod{p-1}.$$
   Collect $> k$ relations and solve the linear system for $\log_g(p_i)$ for **all** primes in $\mathcal{B}$! Crucially, Phase 1 **depends only on $(p, g)$** and can be precomputed once for millions of connections!
2. **Phase 2 (Individual DLP):** Try random $s$ until $h \cdot g^s \bmod p$ is $B$-smooth ($\prod p_i^{c_i}$), then read off $\log_g(h) \equiv \sum c_i \log_g(p_i) - s \pmod{p-1}$ immediately!

## Formal Definitions and Main Results

<div class="textbook-statement" markdown="1">
**Sub-exponential Complexity $L_p[\alpha, c]$.** Defined as:
$$L_p[\alpha, c] = \exp\!\Big((c + o(1)) (\ln p)^\alpha (\ln \ln p)^{1 - \alpha}\Big).$$
- **Basic Index Calculus:** $\alpha = 1/2$, $L_p[1/2, \sqrt{2}]$.
- **Number Field Sieve (NFS):** $\alpha = 1/3$, $L_p[1/3, (64/9)^{1/3}]$—dramatically faster than exponential!
</div>

<div class="textbook-statement" markdown="1">
**Standard Parameter Sizes (NIST SP 800-57 / RFC 7919):**

| Security Level | $(\mathbb{Z}/p\mathbb{Z})^\times$ (`FFDHE`, $p$) | Subgroup order $q$ | Elliptic Curve (ECC) |
|---|---|---|---|
| **80-bit** (deprecated) | 1024-bit | 160-bit | 160-bit |
| **112-bit** | 2048-bit | 224-bit | 224-bit |
| **128-bit** (Modern standard) | **3072-bit** | **256-bit** | **256-bit** (Curve25519 / P-256) |
| **192-bit** | 7680-bit | 384-bit | 384-bit (P-384) |
</div>

## Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (Index Calculus with Factor Base $\mathcal{B} = \{2, 3, 5\}$ on $p = 101, g = 2$).**
Suppose Phase 1 yields relations giving $\log_2(2)=1$, $\log_2(3)=69$, $\log_2(5)=60 \pmod{100}$ (check: $2^{29} \equiv 15 = 3 \cdot 5 \pmod{101}$ and $69 + 60 = 129 \equiv 29 \pmod{100}$!).
Now in Phase 2, to find $\log_2(17)$, try random shifts until hitting a smooth product: at $s = 14$, $17 \cdot 2^{14} \bmod 101 = 75 = 3 \cdot 5^2$, giving $\log_2(17) \equiv 69 + 2(60) - 14 = 175 \equiv 75 \pmod{100}$ immediately!
</div>

## Applications

- **RFC 7919 (`ffdhe2048`, `ffdhe3072`, `ffdhe4096`):** TLS 1.3 forbids arbitrary custom DH primes, restricting FFDHE to audited named Safe Prime groups.
- **Migration to ECC (X25519):** Because FFDHE-3072 has larger handshake payloads and runs ~10× slower than X25519, over 90% of modern HTTPS traffic prefers ECDHE.

## Exercises and Extensions

### Tier 1: Computational

**Exercise 1.** Using $\log_2(2)=1, \log_2(3)=69, \log_2(5)=60 \pmod{100}$ from Example 1 ($p = 101$), compute $\log_2(75) \pmod{100}$ and $\log_2(45) \pmod{100}$.

<details markdown="1">
<summary>Solution</summary>

- $75 = 3 \cdot 5^2 \implies \log_2(75) \equiv 69 + 2(60) = 189 \equiv 89 \pmod{100}$ (check: $2^{89} \bmod 101 = 75$).
- $45 = 3^2 \cdot 5 \implies \log_2(45) \equiv 2(69) + 60 = 198 \equiv 98 \pmod{100}$.

</details>

### Tier 2: Conceptual

**Exercise 2.** Why is **Phase 1 precomputation** in Index Calculus so dangerous when millions of HTTPS servers share a single **1024-bit DH group** (such as pre-2015 Oakley Group 2)?

<details markdown="1">
<summary>Solution</summary>

Because Phase 1 (~99% of NFS work) depends **only on $(p, g)$**, not on any server's ephemeral key $A = g^a$! A well-funded adversary precomputes Phase 1 **once** for a popular 1024-bit group and then solves Phase 2 for any intercepted connection in seconds to minutes!

</details>

### Tier 3: Analytical & Proofs

**Exercise 3.** Explain the trade-off in choosing the smoothness bound $B$ in Index Calculus: what happens to Phase 1 and Phase 2 if $B$ is **too small** versus **too large**?

<details markdown="1">
<summary>Solution</summary>

If $B$ is too small, $\lvert \mathcal{B} \rvert$ is tiny (easy linear algebra) but $B$-smooth numbers become vanishingly rare, stalling relation collection. If $B$ is too large, smooth numbers are plentiful but $\lvert \mathcal{B} \rvert$ explodes, making the $O(\lvert \mathcal{B} \rvert^2)$ linear-algebra step infeasible. Balancing both phases yields $L_p[1/2]$ (or $L_p[1/3]$ for NFS).

</details>

### Tier 4: Comparative & Critical Thinking

**Exercise 4.** Upgrading from **128-bit** to **192-bit** security increases ECC key size by only 128 bits ($256 \to 384$), whereas $(\mathbb{Z}/p\mathbb{Z})^\times$ more than doubles ($3072 \to 7680$ bits!). Explain this scaling gap via their complexity formulas.

<details markdown="1">
<summary>Solution</summary>

On ECC, Pollard's Rho is exponential ($2^{n/2}$), so scaling $k$ from $128 \to 192$ scales $n = 2k$ linearly ($256 \to 384$). In $(\mathbb{Z}/p\mathbb{Z})^\times$, NFS scales sub-exponentially as $L_p[1/3]$ in $(\ln p)^{1/3}$, so raising security from $2^{128}$ to $2^{192}$ forces $\ln p$ up by roughly $(192/128)^3 \approx 3.375\times$ (in practice $3072 \to 7680$ bits)!

</details>

### Tier 5: Exploratory

**Exercise 5.** Look up the **Logjam attack (Adrian et al., CCS 2015)**, which downgraded TLS connections to 512-bit `DHE_EXPORT` and analyzed nation-state precomputation against 1024-bit DH groups.

**Additional Practice.**

**Exercise 6.** Verify in Python that `pow(2, 89, 101) == 75` and `pow(2, 98, 101) == 45` from Exercise 1.

<details markdown="1">
<summary>Solution</summary>

Both assertions evaluate to `True`.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- **Index Calculus** and **NFS** exploit $B$-smooth integers to solve DLP in $(\mathbb{Z}/p\mathbb{Z})^\times$ in sub-exponential $L_p[1/3]$ time.
- Phase 1 precomputation depends only on $(p, g)$, making shared 512–1024-bit DH groups vulnerable.
- Modern standards mandate **FFDHE $\ge 2048$–$3072$ bits** or **256-bit ECC** (Curve25519 / P-256).

</div>

## References

- D. Adrian et al. "Imperfect Forward Secrecy: How Diffie–Hellman Fails in Practice (Logjam)", *ACM CCS 2015*.
- RFC 7919. *Negotiated Finite Field Diffie–Hellman Ephemeral Parameters for TLS*, 2016.
