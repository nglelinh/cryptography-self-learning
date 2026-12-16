---
layout: post
title: "RSA-OAEP Padding and IND-CCA2 Security"
chapter: '10'
order: 3
lang: en
categories:
- chapter10
excerpt: "The 2-round Feistel structure of RSA-OAEP using MGF1, PKCS#1 v2.2 encoding/decoding, and IND-CCA2 security in the Random Oracle Model."
---

<div class="textbook-objectives" markdown="1">

**Learning Objectives.** After this lesson, you will be able to:

- describe the **OAEP (Optimal Asymmetric Encryption Padding)** 2-round Feistel transform in PKCS#1 v2.2;
- explain the roles of the label $L$, padding string `PS`, random `seed`, and mask generation function `MGF1`;
- explain why OAEP destroys RSA's multiplicative malleability and achieves **IND-CCA2** security in the Random Oracle Model.

</div>

## Opening Problem

In 1994, Mihir Bellare and Phillip Rogaway asked how to turn a deterministic trapdoor permutation like $x \mapsto x^e \bmod n$ into an **IND-CCA2** encryption scheme without excessive ciphertext expansion. Their answer, **OAEP**, remains the standard RSA encryption padding across modern cryptography.

**Question:** How do the two XOR rounds with hash-based masks $G$ and $H$ prevent ciphertext tampering?

## Intuition and Exploration

OAEP applies an invertible 2-round Feistel transform to pack message $M$ and random $r$ into a $k$-byte block $EM = \texttt{0x00} \parallel \text{maskedSeed} \parallel \text{maskedDB}$ ($EM < n$):

1. **Randomizing the data block:** $DB = \mathsf{Hash}(L) \parallel PS \parallel \texttt{0x01} \parallel M$ is XORed with $G(r)$ to produce $\text{maskedDB}$.
2. **Binding the seed:** $\text{maskedSeed} = r \oplus H(\text{maskedDB})$. Flipping even a single bit of $\text{maskedDB}$ scrambles $r$ through $H$, which scrambles $G(r)$ and causes `lHash' == Hash(L)` and the `0x01` delimiter check to fail.

## Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">

**Definition 1 (MGF1).** Given a cryptographic hash $\mathsf{Hash}$ (output length $hLen$), seed $Z$, and target length $\ell$ bytes:

$$
\mathsf{MGF1}(Z, \ell) = \operatorname{Trunc}_\ell\Big(\mathsf{Hash}(Z \parallel C_0) \parallel \mathsf{Hash}(Z \parallel C_1) \parallel \dots\Big),
$$

where $C_i$ is the $4$-byte big-endian counter $i = 0, 1, \dots$.

</div>

<div class="textbook-definition" markdown="1">

**Definition 2 (RSA-OAEP — RFC 8017).** For $k$-byte modulus $n$, message $M$ ($mLen \le k - 2hLen - 2$), and optional label $L$:

1. Form $DB = \mathsf{Hash}(L) \parallel PS \parallel \texttt{0x01} \parallel M$ of length $k - hLen - 1$.
2. Sample $seed \xleftarrow{\$} \{0,1\}^{8 \cdot hLen}$.
3. Set $maskedDB = DB \oplus \mathsf{MGF1}(seed, k - hLen - 1)$ and $maskedSeed = seed \oplus \mathsf{MGF1}(maskedDB, hLen)$.
4. Output $EM = \texttt{0x00} \parallel maskedSeed \parallel maskedDB$ and encrypt $c = m^e \bmod n$.

</div>

<div class="textbook-theorem" markdown="1">

**Theorem 1 (IND-CCA2 Security — Fujisaki, Okamoto, Pointcheval, Stern 2001).** Under the RSA assumption and modeling $G, H$ as independent random oracles, RSA-OAEP is **IND-CCA2** secure.

</div>

**Implementation note:** Decryption must run in **constant time** and return a single generic error if any check fails, preventing Manger's timing/error side-channel attack (2001).

## Worked Examples and Computation

<div class="textbook-example" markdown="1">

**Example 1.** For RSA-$2048$ ($k = 256$ bytes) with SHA-256 ($hLen = 32$ bytes), the maximum payload is $256 - 2(32) - 2 = 190$ bytes. Hence applications encrypt a $32$-byte AES key with RSA-OAEP rather than bulk data.

</div>

## Applications

RSA-OAEP with SHA-256 is used in Web Crypto API (`RSA-OAEP`), JSON Web Encryption (`RSA-OAEP-256`), OpenSSL, and cloud KMS services. See `labs/chapter10/lab10_rsa_oaep.py` for a full reference implementation.

## Exercises and Extensions

### Tier 1: Computational

For RSA-$3072$ ($k = 384$ bytes) and SHA-256 ($hLen = 32$ bytes), what is $mLen_{\max}$?

<details markdown="1">
<summary>Answer</summary>

$384 - 64 - 2 = 318$ bytes.

</details>

### Tier 2: Conceptual

Why is the leading byte of $EM$ fixed to `0x00`?

<details markdown="1">
<summary>Answer</summary>

To guarantee the integer representation of $EM$ satisfies $EM < 2^{8(k-1)} < n$.

</details>

### Tier 3: Analytical & Proofs

Why did Shoup (2001) show OAEP fails for arbitrary trapdoor permutations, yet FOPS (2001) proved RSA-OAEP secure?

<details markdown="1">
<summary>Answer</summary>

OAEP requires partial-domain one-wayness, which does not hold for generic trapdoor permutations but reduces to standard one-wayness for RSA thanks to RSA's multiplicative structure.

</details>

### Tier 4: Comparative & Critical Thinking

Compare RSA-OAEP with PKCS#1 v1.5 encryption padding. Why is PKCS#1 v1.5 vulnerable to Bleichenbacher's padding oracle?

<details markdown="1">
<summary>Answer</summary>

PKCS#1 v1.5 lacks cryptographic integrity binding across the block; multiplying $c$ by $s^e \bmod n$ preserves structural validity often enough to leak $m$ via oracle queries, whereas OAEP ties every bit to `lHash` through `MGF1`.

</details>

### Tier 5: Exploratory

Flip a single bit of $c$ in `labs/chapter10/lab10_rsa_oaep.py` and trace which OAEP check catches the tampering.

**Additional Practice.** Run `python3 labs/chapter10/test_lab10.py` to verify RSA-OAEP encryption, decryption, and label mismatch rejection.

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- RSA-OAEP uses a 2-round Feistel padding with `MGF1` to randomize and bind the entire encoded message.
- RSA-OAEP achieves IND-CCA2 security in the Random Oracle Model under the RSA assumption.
- Constant-time validation and uniform error reporting are essential to prevent Manger's attack.

</div>

## References

- M. Bellare, P. Rogaway, *Optimal Asymmetric Encryption*, EUROCRYPT 1994.
- E. Fujisaki, T. Okamoto, D. Pointcheval, J. Stern, *RSA-OAEP Is Secure under the RSA Assumption*, CRYPTO 2001.
- J. Manger, *A Chosen Ciphertext Attack on RSA OAEP*, CRYPTO 2001.
