---
layout: post
title: "The RSA Problem, Key Generation, and CRT-RSA"
chapter: '10'
order: 1
lang: en
categories:
- chapter10
excerpt: "Definition of the RSA problem over Z/nZ, key generation (e, d) with large primes p and q, and CRT-RSA fast decryption."
---

<div class="textbook-objectives" markdown="1">

**Learning Objectives.** After this lesson, you will be able to:

- state the **RSA Problem** formally and explain its relationship to integer factorization;
- execute RSA key generation, select $e$, compute $\varphi(n)$ (or $\lambda(n)$), and derive $d = e^{-1} \bmod \varphi(n)$;
- implement and prove the correctness of **CRT-RSA** fast decryption (roughly $4\times$ faster than direct exponentiation modulo $n$).

</div>

## Opening Problem

In 1977, Ron Rivest, Adi Shamir, and Leonard Adleman at MIT published a mechanism allowing anyone to lock a message for Bob using a public key $(n, e)$, while only Bob holds the private exponent $d$ to unlock it. Multiplying two $1024$-bit primes takes microseconds, whereas factoring $n = p \cdot q$ back into $p$ and $q$ remains infeasible.

**Question:** Why does knowing $(n, e)$ and $c = m^e \bmod n$ not suffice to recover $m$, and how does Bob decrypt efficiently when $d$ is a $2048$-bit integer?

## Intuition and Exploration

RSA builds a **trapdoor permutation** on $(\mathbb{Z}/n\mathbb{Z})^\times$:

- **Forward (easy):** For small $e$ (typically $e = 65537 = 2^{16}+1$), computing $c = m^e \bmod n$ takes only $17$ modular multiplications.
- **Inverse without the trapdoor (hard):** Extracting $e$-th roots modulo a composite $n$ requires knowing the group order $\varphi(n) = (p-1)(q-1)$, which is equivalent to factoring $n = pq$.
- **Inverse with the trapdoor (CRT-RSA):** Instead of computing $c^d \bmod n$ at $2048$ bits, Bob splits the exponentiation into two $1024$-bit moduli $p$ and $q$ with reduced exponents $d_p = d \bmod (p-1)$ and $d_q = d \bmod (q-1)$, then recombines via the Chinese Remainder Theorem (CRT).

## Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">

**Definition 1 (RSA Key Generation).** Given security parameter $k$ (e.g., $\log_2 n \approx 2048$):

1. Sample two distinct random primes $p, q$ of roughly $k/2$ bits each and set $n = pq$.
2. Compute $\varphi(n) = (p-1)(q-1)$ (or Carmichael's function $\lambda(n) = \operatorname{lcm}(p-1, q-1)$).
3. Choose $e$ with $1 < e < \varphi(n)$ and $\gcd(e, \varphi(n)) = 1$.
4. Compute $d = e^{-1} \bmod \varphi(n)$ (so $ed \equiv 1 \pmod{\varphi(n)}$).

The public key is $pk = (n, e)$; the private key is $sk = (n, d)$ (or CRT tuple $(p, q, d_p, d_q, q_{\mathrm{inv}})$).

</div>

<div class="textbook-theorem" markdown="1">

**Theorem 1 (RSA Correctness).** For every $m \in \mathbb{Z}/n\mathbb{Z}$ and $ed \equiv 1 \pmod{\lambda(n)}$,

$$
(m^e)^d \equiv m \pmod{n}.
$$

</div>

<div class="textbook-proof" markdown="1">

*Proof.* Since $ed - 1 = t \cdot \lambda(n)$ is divisible by both $p-1$ and $q-1$, check modulo $p$: if $p \nmid m$, Fermat's Little Theorem gives $m^{p-1} \equiv 1 \pmod p$, so $m^{ed} = m \cdot (m^{p-1})^{t'} \equiv m \pmod p$. If $p \mid m$, both sides are $0 \pmod p$. By symmetry the congruence holds modulo $q$, and since $\gcd(p,q)=1$, it holds modulo $n = pq$. $\blacksquare$

</div>

<div class="textbook-definition" markdown="1">

**Definition 2 (The RSA Problem).** Given a valid public key $(n, e)$ and $y \xleftarrow{\$} (\mathbb{Z}/n\mathbb{Z})^\times$, find $x \in (\mathbb{Z}/n\mathbb{Z})^\times$ such that $x^e \equiv y \pmod n$.

</div>

<div class="textbook-statement" markdown="1">

**CRT-RSA Decryption.** Precompute $d_p = d \bmod (p-1)$, $d_q = d \bmod (q-1)$, and $q_{\mathrm{inv}} = q^{-1} \bmod p$. On ciphertext $c$:

1. $m_p = c^{d_p} \bmod p$, $m_q = c^{d_q} \bmod q$.
2. $h = q_{\mathrm{inv}} \cdot (m_p - m_q) \bmod p$.
3. $m = m_q + h \cdot q$.

Because modular multiplication scales quadratically (or $O(k^{1.585})$ with Karatsuba) and exponent length halves, CRT-RSA is roughly $4\times$ faster than full-modulus exponentiation.

</div>

## Worked Examples and Computation

<div class="textbook-example" markdown="1">

**Example 1.** Take $p = 61$, $q = 53$, $e = 17$, and $m = 65$.

1. $n = 3233$, $\varphi(n) = 60 \cdot 52 = 3120$.
2. Extended Euclid gives $d = 17^{-1} \bmod 3120 = 2753$.
3. Encryption: $c = 65^{17} \bmod 3233 = 2790$.
4. CRT-RSA decryption:
   - $d_p = 2753 \bmod 60 = 53$, $d_q = 2753 \bmod 52 = 49$, $q_{\mathrm{inv}} = 53^{-1} \bmod 61 = 38$.
   - $m_p = 2790^{53} \bmod 61 = 4$, $m_q = 2790^{49} \bmod 53 = 12$.
   - $h = 38 \cdot (4 - 12) \bmod 61 = 1$, so $m = 12 + 1 \cdot 53 = 65$.

</div>

## Applications

Production libraries (OpenSSL, BoringSSL, PKCS#1 v2.2 / RFC 8017) store RSA private keys in CRT form $(p, q, d_p, d_q, q_{\mathrm{inv}})$. Hardware implementations must also guard against **Bellcore fault attacks**: if a voltage glitch corrupts $m_p$ while $m_q$ remains valid, $\gcd(\tilde{m}^e - c, n) = q$ immediately factors $n$. Therefore libraries re-verify $\tilde{m}^e \equiv c \pmod n$ before outputting the plaintext.

## Exercises and Extensions

### Tier 1: Computational

Given $p = 11$, $q = 17$, $e = 7$, compute $n$, $\varphi(n)$, $d$, and encrypt $m = 9$.

<details markdown="1">
<summary>Answer</summary>

$n = 187$, $\varphi(n) = 160$, $d = 23$, and $c = 9^7 \bmod 187 = 70$.

</details>

### Tier 2: Conceptual

Why is $e = 65537$ standard for public keys while small private exponents (such as $d = 3$) are catastrophic?

<details markdown="1">
<summary>Answer</summary>

$e$ is public, and $65537 = 2^{16}+1$ has Hamming weight $2$, making public operations very fast. By contrast, $d$ is secret: if $d < n^{1/4}/3$, Wiener's continued-fraction attack on $e/n$ recovers $d$ in polynomial time.

</details>

### Tier 3: Analytical & Proofs

Prove that knowing both $n$ and $\varphi(n)$ suffices to factor $n = pq$ in polynomial time.

<details markdown="1">
<summary>Answer</summary>

Since $\varphi(n) = n - (p+q) + 1$, we obtain $S = p+q = n - \varphi(n) + 1$, so $p, q$ are the roots of $x^2 - Sx + n = 0$: $p, q = \frac{S \pm \sqrt{S^2 - 4n}}{2}$.

</details>

### Tier 4: Comparative & Critical Thinking

Compare using $\varphi(n)$ versus Carmichael's $\lambda(n) = \operatorname{lcm}(p-1, q-1)$ for computing $d$. Which yields smaller valid $d$, and what does FIPS 186-5 require?

<details markdown="1">
<summary>Answer</summary>

Since $p, q$ are odd, $\lambda(n) \le \varphi(n)/2$, so $d \bmod \lambda(n)$ can be smaller than $d \bmod \varphi(n)$. FIPS 186-5 permits $\lambda(n)$ and enforces $d > 2^{n_{\text{bits}}/2}$.

</details>

### Tier 5: Exploratory

Analyze what happens in CRT-RSA of Example 1 if a hardware fault changes $m_p$ to $m_p + 1$ while $m_q$ stays exact, and check $\gcd(\tilde{m}^e - c, n)$.

**Additional Practice.** Implement a Python check in `labs/chapter10/lab10_rsa_oaep.py` demonstrating that a single-branch fault factors $n$.

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- RSA defines a trapdoor permutation on $(\mathbb{Z}/n\mathbb{Z})^\times$ with $n = pq$ and $ed \equiv 1 \pmod{\lambda(n)}$.
- Security relies on the RSA Problem; factoring $n$ immediately breaks RSA.
- CRT-RSA speeds decryption by roughly $4\times$, provided the output is verified against Bellcore fault attacks.

</div>

## References

- R. Rivest, A. Shamir, L. Adleman, *A Method for Obtaining Digital Signatures and Public-Key Cryptosystems*, CACM, 1978.
- D. Boneh, V. Shoup, *A Graduate Course in Applied Cryptography*, Chapter 10.
- RFC 8017, *PKCS #1: RSA Cryptography Specifications Version 2.2*.
