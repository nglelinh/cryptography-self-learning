---
layout: post
title: "ECDSA Signatures and the PS3 Repeated-Nonce Failure"
chapter: '11'
order: 5
lang: en
categories:
- chapter11
excerpt: "ECDSA signing and verification, why nonce k must never repeat, the PlayStation 3 (2010) private key recovery, and deterministic ECDSA (RFC 6979)."
---

<div class="textbook-objectives" markdown="1">

**Learning Objectives.** After this lesson, you will be able to:

- execute **ECDSA** signing and verification over a prime-order subgroup $n$;
- derive the exact algebraic key-recovery attack when two signatures share the same nonce $k$;
- explain the PS3 (2010) and Android Bitcoin (2013) incidents and how **RFC 6979** prevents them.

</div>

## Opening Problem

In 2010, Sony secured the PlayStation 3 with ECDSA firmware signatures—yet `fail0verflow` recovered Sony's root private key from two signed binaries because Sony used a constant nonce $k$.

**Question:** How does reusing a single nonce $k$ reduce $128$-bit ECDSA security to elementary algebra?

## Intuition and Exploration

With $s = k^{-1}(z + rd) \bmod n$, reusing $k$ on two distinct messages yields identical $r = x_R \bmod n$ and two linear equations in $(k, d)$ modulo $n$. Subtracting cancels $rd$, immediately exposing $k$ and $d$.

## Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">

**Definition 1 (ECDSA).** For base point $G$ of prime order $n$, private key $d$, public key $Q = [d]G$:
- **Sign:** Sample $k \xleftarrow{\$} [1, n-1]$, $R = [k]G$, $r = x_R \bmod n$, $s = k^{-1}(z + rd) \bmod n$.
- **Verify:** Check $1 \le r, s < n$, compute $w = s^{-1} \bmod n$, $u_1 = zw \bmod n$, $u_2 = rw \bmod n$, $X = [u_1]G + [u_2]Q$, and verify $x_X \bmod n == r$.

</div>

<div class="textbook-theorem" markdown="1">

**Theorem 1 (Repeated-Nonce Key Recovery).** Given $(r, s_1)$ on $z_1$ and $(r, s_2)$ on $z_2$ ($z_1 \not\equiv z_2 \pmod n$):

$$
k = (z_1 - z_2)(s_1 - s_2)^{-1} \bmod n, \qquad d = (s_1 k - z_1) r^{-1} \bmod n.
$$

</div>

## Worked Examples and Computation

<div class="textbook-example" markdown="1">

**Example 1.** On $E(\mathbb{F}_{17})$, $G=(5,1)$, $n=19$, $d=13$, $k=5$ ($r=9$): for $z_1=5, z_2=14$, we get $s_1=13, s_2=11$, from which $k = (-9)\cdot 2^{-1} \equiv 5 \pmod{19}$ and $d = (13\cdot 5 - 5)\cdot 9^{-1} \equiv 13 \pmod{19}$.

</div>

## Applications

Deterministic ECDSA (**RFC 6979**) derives $k = \mathsf{HMAC\text{-}DRBG}(d, \mathsf{Hash}(m))$ deterministically, eliminating RNG failures during signing.

## Exercises and Extensions

### Tier 1: Computational

Verify $(r, s_1) = (9, 13)$ for $z_1 = 5$, $n = 19$, $Q = [13]G$ by computing $w, u_1, u_2$.

<details markdown="1">
<summary>Answer</summary>

$w = 3$, $u_1 = 15$, $u_2 = 8$, giving $[15 + 104]G = [5]G = (9, 16)$ with $x_X \bmod 19 = 9 = r$.

</details>

### Tier 2: Conceptual

Why is deterministic RFC 6979 safe even if the same message $m$ is signed twice?

<details markdown="1">
<summary>Answer</summary>

Signing the exact same $m$ produces the exact same $(r, s)$ with $z_1 = z_2$, yielding no second independent equation.

</details>

### Tier 3: Analytical & Proofs

Prove that $[u_1]G + [u_2]Q = [k]G$ for a valid ECDSA signature.

<details markdown="1">
<summary>Answer</summary>

$u_1 + u_2 d \equiv s^{-1}(z + rd) \equiv k \pmod n$, so $[u_1]G + [u_2]([d]G) = [k]G$.

</details>

### Tier 4: Comparative & Critical Thinking

What happens if two *different* signers $A$ and $B$ happen to use the same nonce $k$?

<details markdown="1">
<summary>Answer</summary>

An outsider sees $3$ unknowns $(k, d_A, d_B)$, but $A$ (knowing $k$) can immediately recover $d_B = (s_B k - z_B)r^{-1} \bmod n$.

</details>

### Tier 5: Exploratory

Research ECDSA signature malleability $(r, s) \leftrightarrow (r, n-s)$ and Bitcoin's Low-$S$ rule.

**Additional Practice.** Run `test_ecdsa_and_ps3_attack()` in `labs/chapter11/test_lab11.py` and Tab 2 of Lesson 8's interactive lab.

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- ECDSA requires a fresh, unpredictable nonce $k$ per signature.
- Reusing $k$ leaks both $k$ and $d$ via simple modular arithmetic (PS3 2010).
- RFC 6979 prevents nonce reuse deterministically.

</div>

## References

- D. Johnson, A. Menezes, S. Vanstone, *The ECDSA*, IJIS, 2001.
- RFC 6979.
