---
layout: post
title: "ElGamal Encryption and IND-CPA Security under DDH"
chapter: '09'
order: 4
lang: en
categories:
- chapter09
excerpt: "The ElGamal (1985) public-key encryption scheme, reduction of IND-CPA security to DDH, multiplicative homomorphism, and why raw ElGamal fails IND-CCA (motivating ECIES)."
---

<div class="textbook-objectives" markdown="1">

**Learning Objectives.** After this lesson, you will be able to:

- state the three algorithms $(\mathsf{Gen}, \mathsf{Enc}, \mathsf{Dec})$ of **ElGamal** public-key encryption over a cyclic group $G$;
- prove that ElGamal is **IND-CPA secure** if and only if **DDH** is hard in $G$;
- analyze ElGamal's **multiplicative homomorphism** and why raw ElGamal is not IND-CCA secure (motivating hybrid KEM-DEM / ECIES).

</div>

## Opening Problem

Diffie–Hellman requires both parties to be online exchanging $A = g^a$ and $B = g^b$. If Bob is offline, having only published a static public key $h = g^x$, how can Alice **encrypt a message $m$ to Bob in a single one-way message**? In 1985, Taher Elgamal turned Diffie–Hellman into a full public-key encryption scheme!

**Question:** How does ElGamal turn Diffie–Hellman into one-way encryption, why is it **IND-CPA secure** under DDH, and what malleability trap breaks it under chosen-ciphertext attacks?

## Intuition and Exploration

Bob publishes half of a Diffie–Hellman exchange in advance: $h = g^x$ (keeping $x$ secret). To encrypt $m \in G$:
1. Alice picks a fresh ephemeral secret $r \leftarrow \mathbb{Z}_q$ and computes $c_1 = g^r$ (her half of DH!).
2. Alice computes the DH shared secret $s = h^r = g^{xr}$ and masks $m$ by group multiplication: $c_2 = m \cdot h^r$.
3. Alice sends $(c_1, c_2)$. Bob later computes $s = c_1^x = (g^r)^x = g^{xr}$ and unmasks $m = c_2 \cdot s^{-1}$!

## Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">
**Definition 1 (ElGamal Encryption).** Over a cyclic group $G = \langle g \rangle$ of prime order $q$:
- $\mathsf{Gen}(1^\lambda)$: sample $x \leftarrow \mathbb{Z}_q$, set $pk = (G, q, g, h = g^x)$ and $sk = x$.
- $\mathsf{Enc}_{pk}(m)$ (for $m \in G$): sample $r \leftarrow \mathbb{Z}_q$, output $c = (c_1, c_2) = (g^r,\ m \cdot h^r)$.
- $\mathsf{Dec}_{sk}(c_1, c_2)$: output $m = c_2 \cdot (c_1^x)^{-1}$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1 (IND-CPA Security of ElGamal).** If **DDH is hard** in $G$, then ElGamal encryption is **IND-CPA secure**.
</div>

<div class="textbook-proof" markdown="1">
**Proof (Reduction to DDH).** Suppose $\mathcal{A}$ breaks ElGamal IND-CPA with advantage $\varepsilon$. Build a DDH distinguisher $\mathcal{D}$ on input $(g, h = g^x, c_1 = g^r, z)$ (where $z$ is either $g^{xr}$ or uniform $g^u$):
1. $\mathcal{D}$ gives $pk = (G, q, g, h)$ to $\mathcal{A}$ and receives challenge plaintexts $m_0, m_1 \in G$.
2. $\mathcal{D}$ samples $b \leftarrow \{0, 1\}$ and returns challenge ciphertext $(c_1, m_b \cdot z)$.
- If $z = g^{xr}$ (real DDH tuple): $(c_1, m_b \cdot z)$ is a valid encryption of $m_b$, so $\mathcal{A}$ guesses $b$ with probability $1/2 + \varepsilon$.
- If $z = g^u$ (random tuple): since $u$ is independent and uniform, $m_b \cdot g^u$ is **uniformly distributed over $G$** regardless of $m_b$ (a perfect group one-time pad!), so $\mathcal{A}$ succeeds with probability $1/2$.
Hence $\mathcal{D}$'s DDH distinguishing advantage is exactly $\varepsilon$!
</div>

## Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (ElGamal Encryption & Decryption in Python).**
In `labs/chapter09/lab09_dh_elgamal.py`, with $p = 2000000011, g = 2$, $sk = x$, $pk = 2^x \bmod p$:
- Encrypting $m = 123456789$ with $r = 987654321$ via `elgamal_encrypt(p, g, pk, m, r)` outputs $c_1 = g^r \bmod p$ and $c_2 = m \cdot pk^r \bmod p$.
- Decrypting via `elgamal_decrypt(p, sk, (c1, c2))` computes $s = c_1^{sk} \bmod p$, inverts $s^{-1} = s^{p-2} \bmod p$, and recovers $(c_2 \cdot s^{-1}) \bmod p = 123456789$.
</div>

## Applications

- **Hybrid KEM-DEM Encryption (ECIES & PGP):** In practice, instead of encoding large files into group elements, systems derive a symmetric key $K = \mathsf{HKDF}(h^r \parallel g^r)$ and encrypt with AES-GCM or ChaCha20-Poly1305 (**ECIES**, achieving IND-CCA2!).
- **E-Voting & Homomorphic Tallying:** Because $\mathsf{Enc}(m_1) \cdot \mathsf{Enc}(m_2) = (g^{r_1+r_2}, (m_1 m_2) h^{r_1+r_2}) = \mathsf{Enc}(m_1 m_2)$ (or **Exponential ElGamal** using $g^m$ for additive homomorphism), ElGamal powers verifiable e-voting schemes like Helios.

## Exercises and Extensions

### Tier 1: Computational

**Exercise 1.** In $\mathbb{Z}_{23}^\times$ with $g = 5$, Bob has secret key $x = 6$ and public key $h = 5^6 \bmod 23 = 8$. Alice encrypts $m = 10$ using randomness $r = 3$. Compute $(c_1, c_2)$ and verify Bob's decryption.

<details markdown="1">
<summary>Solution</summary>

$c_1 = 5^3 \bmod 23 = 10$. $h^r = 8^3 \bmod 23 = 6$. $c_2 = 10 \times 6 \bmod 23 = 14$. Decryption: $s = c_1^6 = 10^6 \bmod 23 = 6$, $6^{-1} \bmod 23 = 4$, so $m = 14 \times 4 \bmod 23 = 10$.

</details>

### Tier 2: Conceptual

**Exercise 2.** What happens if Alice accidentally **reuses the same randomness $r$** to encrypt two different messages $m_1, m_2$ to Bob?

<details markdown="1">
<summary>Solution</summary>

An eavesdropper sees identical $c_1 = g^r$ with $c_{2,1} = m_1 h^r$ and $c_{2,2} = m_2 h^r$. Dividing gives $c_{2,1} \cdot c_{2,2}^{-1} = m_1 \cdot m_2^{-1} \pmod p$, immediately leaking the ratio (and $m_2$ completely if $m_1$ is known)—identical to nonce reuse in OTP/CTR!

</details>

### Tier 3: Analytical & Proofs

**Exercise 3.** Prove that raw ElGamal is **not IND-CCA secure** by showing how to maul the challenge ciphertext $(c_1, c_2)$ of $m_b$ into a distinct valid ciphertext $(c'_1, c'_2)$ of $2 m_b$ for the decryption oracle.

<details markdown="1">
<summary>Solution</summary>

Given challenge $(c_1, c_2) = (g^r, m_b h^r)$, query the decryption oracle on $(c'_1, c'_2) = (c_1, 2 c_2) \ne (c_1, c_2)$. The oracle returns $m' = 2 m_b$, immediately revealing $m_b = m' \cdot 2^{-1}$!

</details>

### Tier 4: Comparative & Critical Thinking

**Exercise 4.** Compare **raw ElGamal** ($m \cdot h^r$) with **Hashed ElGamal / ECIES** (deriving $K = H(g^r \parallel h^r)$ for AEAD): why does ECIES avoid encoding messages into group elements and achieve IND-CCA2 in the Random Oracle Model?

<details markdown="1">
<summary>Solution</summary>

Mapping arbitrary bitstrings into a prime-order subgroup (especially on elliptic curves) is awkward and error-prone. Hashed ElGamal hashes $K = H(g^r \parallel h^r)$ into an AEAD key (AES-GCM / ChaCha20-Poly1305): any ciphertext tampering is rejected by the AEAD tag, achieving full IND-CCA2 security!

</details>

### Tier 5: Exploratory

**Exercise 5.** Look up **Exponential ElGamal** ($c_2 = g^m \cdot h^r$), which turns ciphertext multiplication into **plaintext addition** $\mathsf{Enc}(m_1) \cdot \mathsf{Enc}(m_2) = \mathsf{Enc}(m_1 + m_2)$, and why decryption requires $m$ to be small (like election vote tallies).

**Additional Practice.**

**Exercise 6.** Run `test_dh_and_elgamal()` in `labs/chapter09/test_lab09.py` and multiply `ct[1]` by `2` modulo `p` to observe the decrypted message doubling.

<details markdown="1">
<summary>Solution</summary>

`elgamal_decrypt(p, a_sk, (ct[0], (ct[1] * 2) % p))` returns `(2 * msg) % p`.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- **ElGamal** turns Diffie–Hellman into one-way public-key encryption: $(c_1, c_2) = (g^r, m \cdot h^r)$.
- ElGamal is **IND-CPA secure** under **DDH**, but fails IND-CCA due to multiplicative malleability.
- Production systems use **Hashed ElGamal / ECIES** with AEAD for IND-CCA2 security.

</div>

## References

- T. Elgamal. "A Public Key Cryptosystem and a Signature Scheme Based on Discrete Logarithms", *IEEE Trans. Information Theory*, 1985.
- J. Katz, Y. Lindell. *Introduction to Modern Cryptography*, 3rd ed., CRC Press, 2020, Chapter 11.
