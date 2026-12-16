---
layout: post
title: "Twisted Edwards Curves and Ed25519"
chapter: '11'
order: 6
lang: en
categories:
- chapter11
excerpt: "Twisted Edwards curves ax² + y² = 1 + dx²y², exception-free complete addition laws, and deterministic Ed25519 (RFC 8032)."
---

<div class="textbook-objectives" markdown="1">

**Learning Objectives.** After this lesson, you will be able to:

- write the **Twisted Edwards** equation $ax^2 + y^2 = 1 + dx^2y^2$ and verify its identity $(0, 1)$;
- explain why a **complete addition law** eliminates special-case branches;
- trace **Ed25519 (RFC 8032)** deterministic Schnorr-style signing and verification.

</div>

## Opening Problem

Weierstrass addition requires branching on $\mathcal{O}$, $P = -Q$, and $P = Q$. **Twisted Edwards curves** replace these branches with a single exception-free formula.

**Question:** How does a twisted Edwards curve achieve complete addition, and why is Ed25519 safer and faster than ECDSA?

## Intuition and Exploration

1. **Complete Addition:** On $ax^2 + y^2 = 1 + dx^2y^2$ with square $a$ and non-square $d$, the denominators $1 \pm d x_1 x_2 y_1 y_2$ never vanish, so one formula handles addition, doubling, and $(0, 1)$ uniformly.
2. **Ed25519:** Combines Edwards25519 (birationally equivalent to Curve25519) with deterministic Schnorr signatures $S = r + H(R, A, M)s \bmod \ell$, requiring no modular inversions.

## Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">

**Definition 1 (Edwards25519 — RFC 8032).** Over $p = 2^{255}-19$, $-x^2 + y^2 \equiv 1 + dx^2y^2 \pmod p$ with $d = -121665/121666 \bmod p$ (non-square), yielding a complete addition law.

</div>

<div class="textbook-statement" markdown="1">

**Ed25519:** Derive $s$ and $\text{prefix}$ via SHA-512 of the $32$-byte seed, compute $A = [s]B$, deterministic $r = \mathsf{SHA512}(\text{prefix} \parallel M) \bmod \ell$, $R = [r]B$, $S = (r + \mathsf{SHA512}(R \parallel A \parallel M)s) \bmod \ell$. Verify $[8S]B = [8]R + [8k]A$.

</div>

## Worked Examples and Computation

<div class="textbook-example" markdown="1">

**Example 1.** Adding $(x_1, y_1)$ and $(-x_1, y_1)$ yields $x_3 = 0$ and $y_3 = \frac{y_1^2 + ax_1^2}{1 + dx_1^2y_1^2} = 1$, returning $(0, 1)$ directly.

</div>

## Applications

Ed25519 powers OpenSSH, Signal, WireGuard, TLS 1.3, and modern blockchains with $32$-byte public keys, $64$-byte signatures, and fast batch verification.

## Exercises and Extensions

### Tier 1: Computational

On $-x^2 + y^2 \equiv 1 + 5x^2y^2 \pmod{101}$, what is the inverse of $(2, 10)$?

<details markdown="1">
<summary>Answer</summary>

$(-2 \bmod 101, 10) = (99, 10)$.

</details>

### Tier 2: Conceptual

Why does Ed25519 need no modular inversion mod $\ell$ during signing or verification?

<details markdown="1">
<summary>Answer</summary>

The Schnorr equation $S = r + ks \bmod \ell$ is purely linear in $r$ and $s$.

</details>

### Tier 3: Analytical & Proofs

Why is $(0, 1)$ the identity element in the unified Edwards addition formula?

<details markdown="1">
<summary>Answer</summary>

Substituting $(x_2, y_2) = (0, 1)$ yields $(x_1/1, y_1/1) = (x_1, y_1)$.

</details>

### Tier 4: Comparative & Critical Thinking

Why must consensus protocols enforce canonical $0 \le S < \ell$ in Ed25519?

<details markdown="1">
<summary>Answer</summary>

Without canonical bounds, $S + \ell$ remains valid modulo $\ell$, creating signature malleability.

</details>

### Tier 5: Exploratory

Examine the birational map between Curve25519 and Edwards25519 in RFC 7748 / RFC 8032.

**Additional Practice.** Run `test_twisted_edwards()` in `labs/chapter11/test_lab11.py`.

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- Twisted Edwards curves with square $a$ and non-square $d$ admit complete, branchless addition.
- Ed25519 pairs Edwards25519 with deterministic Schnorr signatures ($64$ bytes).
- Widely adopted across OpenSSH, WireGuard, Signal, and modern PKI.

</div>

## References

- D. J. Bernstein et al., *Twisted Edwards Curves*, AFRICACRYPT 2008.
- RFC 8032.
