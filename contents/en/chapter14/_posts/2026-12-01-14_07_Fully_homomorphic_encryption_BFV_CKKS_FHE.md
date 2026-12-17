---
layout: post
title: "Fully Homomorphic Encryption: BFV, CKKS, and FHE"
chapter: '14'
order: 7
lang: en
categories:
- chapter14
excerpt: "From Ring-LWE noise management to Gentry's bootstrapping and choosing between BFV/BGV, CKKS, and TFHE."
---

<div class="textbook-objectives" markdown="1">

**Learning Objectives.** After this lesson, you will be able to:

- explain why **FHE** must manage **noise growth** across additions and multiplications;
- describe the core idea behind **Gentry's bootstrapping (2009)**;
- choose appropriately between **BFV/BGV**, **CKKS**, and **TFHE**.

</div>

## Opening Problem

Paillier only adds ciphertexts; ElGamal only multiplies them. Running arbitrary programs or ML inference on encrypted cloud data requires **both addition and multiplication without limit** — solved in 2009 by Craig Gentry's bootstrapping construction.

## Intuition and Discovery

Modern FHE schemes rely on **Ring-LWE**, adding a small error term $e$ to mask the message. Additions grow noise slowly ($e_1 + e_2$), while multiplications compound it rapidly ($e_1 e_2$). **Bootstrapping** evaluates the decryption circuit *homomorphically* under an encryption of the secret key, refreshing noise back to a small baseline.

## Definitions and Main Results

| Scheme | Data Type | Strength | Typical Use |
| :--- | :--- | :--- | :--- |
| **BFV / BGV** | Exact integers mod $t$ | SIMD batching | Encrypted databases, finance |
| **CKKS** | Approximate real/complex | Fast rescaling | Privacy-preserving ML |
| **TFHE** | Bits / small ints | Fast gate bootstrapping ($<10$ ms) | Comparisons, `ReLU`, logic |

Key maintenance steps after multiplication include **relinearization** (reducing $3$ polynomials back to $2$) and **modulus switching / rescaling**.

## Worked Example

With a $100$-bit noise budget where each multiplication consumes $25$ bits, a leveled circuit of multiplicative depth $d = 3$ uses $75 < 100$ bits cleanly; reaching depth $d = 4$ requires larger parameters or a bootstrapping refresh.

## Applications

FHE enables **Private Information Retrieval (PIR)**, encrypted medical imaging inference, and SIMD vector dot products packing $N/2 = 16\,384$ reals into one CKKS ciphertext.

## Exercises and Extensions

### Tier 1: Computational

How many slots does a BFV vs. CKKS ciphertext pack when $N = 8192$?

<details markdown="1">
<summary>Hint / Solution</summary>
BFV packs $N = 8192$ integers; CKKS packs $N/2 = 4096$ real/complex numbers.
</details>

### Tier 2: Proof / Application

Why does ciphertext multiplication grow a $2$-polynomial ciphertext into $3$ polynomials before relinearization?

<details markdown="1">
<summary>Hint / Solution</summary>
$(c_0 + c_1 s)(c'_0 + c'_1 s)$ produces an $s^2$ term requiring a third polynomial component.
</details>

### Tier 3: Analysis

Why is CKKS suited for neural networks but unsuitable for exact bank ledger accounting?

<details markdown="1">
<summary>Hint / Solution</summary>
CKKS blends LWE noise into floating-point rounding error, giving small approximate error that is fine for ML but unacceptable for exact balances.
</details>

### Tier 4: Practice / Coding

Simulate a toy LWE ciphertext addition ($q = 2^{20}, t = 16$) in Python and verify rounding recovers $3 + 5 = 8$ cleanly.

<details markdown="1">
<summary>Hint / Solution</summary>
Small summed noise $|e_1 + e_2| \ll \Delta/2$ rounds away during decryption.
</details>

### Tier 5: Exploratory

Compare **leveled FHE** against **TFHE gate bootstrapping** for comparison-heavy workloads.

**Additional Practice.**

1. Why are Ring-LWE-based FHE schemes considered post-quantum secure?
2. Why is `ReLU` typically approximated by a Chebyshev polynomial in CKKS?

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- Modern FHE relies on **Ring-LWE**: noise grows slowly under addition and rapidly under multiplication.
- **Bootstrapping** homomorphically runs decryption to reset noise.
- Choose **BFV/BGV** for exact integers, **CKKS** for approximate reals/ML, and **TFHE** for fast Boolean gates.

</div>

## References

- Gentry, C. (2009). *Fully Homomorphic Encryption Using Ideal Lattices*. STOC.
- Cheon, J. H., et al. (2017). *CKKS*. ASIACRYPT.
