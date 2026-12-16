---
layout: post
title: "Generic DLP Algorithms: Baby-Step Giant-Step and Pollard's Rho"
chapter: '09'
order: 5
lang: en
categories:
- chapter09
excerpt: "Shanks's Baby-Step Giant-Step in O(√q) time and space, Pollard's Rho with Floyd's cycle-finding reducing memory to O(1), and the 256-bit subgroup requirement."
---

<div class="textbook-objectives" markdown="1">

**Learning Objectives.** After this lesson, you will be able to:

- implement Shanks's **Baby-Step Giant-Step (BSGS)** to solve DLP in $O(\sqrt{q})$ time and $O(\sqrt{q})$ memory;
- explain how **Pollard's Rho** combines pseudorandom walks with Floyd's tortoise-and-hare cycle detection to achieve $O(\sqrt{q})$ time in **$O(1)$ memory**;
- justify why prime-order subgroups need $q \ge 2^{256}$ for 128-bit security against BSGS and Rho.

</div>

## Opening Problem

In a prime-order-$q$ group with $q \approx 2^{256}$, brute-forcing $x$ takes $2^{256}$ steps (impossible). Can a generic black-box algorithm cut the complexity down to the square root $O(\sqrt{q}) = 2^{128}$? Yes: **Baby-Step Giant-Step** and **Pollard's Rho** both achieve Shoup's optimal $\Omega(\sqrt{q})$ lower bound!

**Question:** How do these two algorithms slash DLP complexity from $O(q)$ down to $O(\sqrt{q})$, and why do real attackers strongly prefer Pollard's Rho over BSGS?

## Intuition and Exploration

- **Baby-Step Giant-Step (Meet-in-the-Middle):** Set $m = \lceil \sqrt{q} \rceil$ and write $x = i \cdot m + j$ ($0 \le i, j < m$). Then:
  $$g^x = h \iff g^{i m + j} = h \iff h \cdot (g^{-m})^i = g^j!$$
  Store $m$ baby steps $g^j$ in a hash table, then take giant steps multiplying by $g^{-m}$ until hitting a match!
- **Pollard's Rho (Birthday Paradox + Tortoise & Hare):** Storing $\sqrt{q}$ entries exhausts RAM ($2^{128}$ bytes is impossible!). Pollard's Rho takes a pseudorandom walk $x_k = g^{a_k} h^{b_k}$. By the birthday paradox, a collision $x_k = x_{2k}$ occurs in $O(\sqrt{q})$ steps (detected with 2 pointers in $O(1)$ memory via Floyd's algorithm!), yielding $g^{a_k} h^{b_k} = g^{a_{2k}} h^{b_{2k}} \implies x \equiv (a_{2k} - a_k)(b_k - b_{2k})^{-1} \pmod q$!

## Formal Definitions and Main Results

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Complexity of BSGS & Pollard's Rho).** For any cyclic group $G = \langle g \rangle$ of order $q$:
1. **BSGS (Shanks 1971):** Solves DLP deterministically in $O(\sqrt{q})$ time and $O(\sqrt{q})$ space.
2. **Pollard's Rho (1978):** Solves DLP in expected $O(\sqrt{\pi q / 2}) \approx 1.25\sqrt{q}$ time and **$O(1)$ space**.
</div>

<div class="textbook-statement" markdown="1">
**Group Sizing Rule for ECC / Schnorr.** Because BSGS and Pollard's Rho work in **every** cyclic group (including elliptic curves), achieving $k$-bit security ($2^k$ work) requires a prime subgroup order $q$ of at least **$2k$ bits** ($q \ge 2^{256}$ for 128-bit security).
</div>

## Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (Solving $4^x \equiv 1823 \pmod{2039}$ via BSGS and Pollard's Rho).**
In `labs/chapter09/lab09_dlp_attacks.py` with $p = 2039$, $q = 1019$, $g = 4$:
- **BSGS:** Set $m = \lceil\sqrt{1019}\rceil = 32$. Store $32$ baby steps $4^0, \dots, 4^{31} \bmod 2039$. At giant step $i = 22$, $1823 \cdot (4^{-32})^{22} \bmod 2039$ matches baby step $j = 27 \implies x = 22 \times 32 + 27 = \mathbf{731}$!
- **Pollard's Rho:** Partition $G$ into 3 regions by $x \bmod 3$: square $x$ (branch $0$), multiply by $g$ (branch $1$), multiply by $h$ (branch $2$). Tortoise $(x, a, b)$ and hare $(X, A, B)$ collide in a few dozen steps, yielding $x = 731$ with zero hash table!
</div>

## Applications

- **Parallel Pollard's Rho (van Oorschot–Wiener 1999):** Using *Distinguished Points* (storing only points ending in many zero bits), thousands of GPUs search in parallel, setting world records against 112-bit and 114-bit elliptic curves.
- **Setting Safe Margins:** To keep even $10^9$ parallel GPUs far away, Curve25519 uses $q \approx 2^{252}$.

## Exercises and Extensions

### Tier 1: Computational

**Exercise 1.** Use Baby-Step Giant-Step with $m = 4$ to solve $2^x \equiv 9 \pmod{13}$ (group order $q = 12$).

<details markdown="1">
<summary>Solution</summary>

Baby steps ($j=0..3$): $2^0=1, 2^1=2, 2^2=4, 2^3=8 \pmod{13}$. Since $2^4=3$, $2^{-4} \equiv 3^{-1} \equiv 9 \pmod{13}$. Giant steps: $i=0 \to 9$; $i=1 \to 81 \equiv 3$; $i=2 \to 27 \equiv 1 = 2^0$! Match at $i=2, j=0 \implies x = 2 \times 4 + 0 = 8$ (check: $2^8 = 256 \equiv 9 \pmod{13}$).

</details>

### Tier 2: Conceptual

**Exercise 2.** A server with 64 GB RAM runs BSGS against a group of order $q \approx 2^{80}$. Why does BSGS **crash with Out-Of-Memory (OOM)** long before finishing, whereas Pollard's Rho runs smoothly?

<details markdown="1">
<summary>Solution</summary>

BSGS must store $\sqrt{2^{80}} = 2^{40} \approx 1.1 \times 10^{12}$ table entries (~17.6 TB of RAM at 16 bytes each, vastly exceeding 64 GB!). Pollard's Rho holds only $O(1)$ state variables (< 1 KB of RAM).

</details>

### Tier 3: Analytical & Proofs

**Exercise 3.** In Pollard's Rho, suppose tortoise and hare collide with $g^{a_1} h^{b_1} \equiv g^{a_2} h^{b_2} \pmod p$ in a prime-order-$q$ subgroup. Prove that whenever $b_1 \not\equiv b_2 \pmod q$, we recover $x = \log_g h$.

<details markdown="1">
<summary>Solution</summary>

Substitute $h = g^x$: $g^{a_1 + x b_1} = g^{a_2 + x b_2} \implies a_1 + x b_1 \equiv a_2 + x b_2 \pmod q \implies x (b_1 - b_2) \equiv a_2 - a_1 \pmod q$. Because $q$ is prime and $b_1 \not\equiv b_2 \pmod q$, $(b_1 - b_2)$ is invertible modulo $q$, giving $x \equiv (a_2 - a_1)(b_1 - b_2)^{-1} \pmod q$.

</details>

### Tier 4: Comparative & Critical Thinking

**Exercise 4.** Why does `pollard_rho_dlog` in `lab09_dlp_attacks.py` include a **squaring branch** ($x \mapsto x^2$) alongside multiplying by $g$ and $h$, rather than only multiplying by $g$ or $h$?

<details markdown="1">
<summary>Solution</summary>

Multiplying only by $g$ or $h$ acts like a slow linear walk with poor mixing. Including the squaring step $x \mapsto x^2$ (doubling exponents $(2a, 2b)$) mixes the state rapidly so the iteration behaves much closer to a random mapping, triggering the $O(\sqrt{q})$ birthday collision reliably.

</details>

### Tier 5: Exploratory

**Exercise 5.** Look up **Pollard's Kangaroo (Lambda) algorithm**, which solves DLP in $O(\sqrt{B - A})$ steps when $x$ is known to lie in a narrow interval $[A, B]$.

**Additional Practice.**

**Exercise 6.** Run `test_bsgs_and_pollard_rho()` in `labs/chapter09/test_lab09.py` to verify that both `baby_step_giant_step` and `pollard_rho_dlog` recover `secret = 731`.

<details markdown="1">
<summary>Solution</summary>

Both functions return `731`.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- **Baby-Step Giant-Step (BSGS)** solves DLP deterministically in $O(\sqrt{q})$ time and $O(\sqrt{q})$ space.
- **Pollard's Rho** achieves the same $O(\sqrt{q})$ time in **$O(1)$ space** using the birthday paradox and Floyd's cycle-finding.
- Reaching 128-bit security against BSGS/Rho requires a prime subgroup order $q$ of at least **256 bits**.

</div>

## References

- J. Pollard. "Monte Carlo Methods for Index Computation (mod p)", *Mathematics of Computation*, 1978.
- J. Katz, Y. Lindell. *Introduction to Modern Cryptography*, 3rd ed., CRC Press, 2020, Chapter 10.
