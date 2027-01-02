---
layout: post
title: Course Contents
chapter: home
lang: en
order: 2
---

## Chapter Overview

The course consists of **9 parts, 16 chapters** (Chapters 00 to 15), roughly 95 core lessons and 48 chapter-closing lessons. A single semester covers Chapters 00 to 12; Chapters 13 to 15 are self-study extensions.

---

## Part I. Foundations (Chapters 00–03)

### [Chapter 00: Introduction to Cryptography and Adversary Models]({{ site.baseurl }}/contents/en/chapter00/) (5 core + 3 closing lessons)

What cryptography protects and what assumptions it relies on. Sets the foundation for the entire course: Kerckhoffs's principle, the four adversary models (COA, KPA, CPA, CCA), and formalizing security via adversary–challenger games.

### [Chapter 01: Classical Ciphers and Cryptanalysis]({{ site.baseurl }}/contents/en/chapter01/) (6 core + 3 closing lessons)

Caesar, monoalphabetic substitution, Vigenère, Hill, and Enigma: each cipher is constructed and then broken using frequency analysis, index of coincidence, Kasiski examination, or known-plaintext attacks. Closes with steganography.

### [Chapter 02: Shannon's Information Theory]({{ site.baseurl }}/contents/en/chapter02/) (5 core + 3 closing lessons)

Entropy measures uncertainty in keys and messages. Defines perfect secrecy, proves the one-time pad achieves it, and establishes its fundamental limit: the key must be at least as long as the message. Unicity distance determines when ciphertext uniquely determines plaintext.

### [Chapter 03: Computational Security and Randomness]({{ site.baseurl }}/contents/en/chapter03/) (5 core + 3 closing lessons)

Perfect secrecy is too costly, so modern cryptography relies on computational security: polynomial-time adversaries win with only negligible advantage. Introduces PRGs, PRFs, PRPs, reduction proofs, hybrid arguments, and cryptographically secure random number generators.

---

## Part II. Modern Symmetric Cryptography (Chapters 04–06)

### [Chapter 04: Stream Ciphers]({{ site.baseurl }}/contents/en/chapter04/) (5 core + 3 closing lessons)

Stream ciphers expand a short key into a pseudorandom keystream. LFSRs and the Berlekamp–Massey algorithm, biases in RC4, the ARX design of ChaCha20, and why keystream reuse (the two-time pad) breaks everything.

### [Chapter 05: Block Ciphers]({{ site.baseurl }}/contents/en/chapter05/) (7 core + 3 closing lessons)

Block ciphers are keyed pseudorandom permutations. Feistel networks and DES, 3DES and meet-in-the-middle attacks, the finite field GF(2^8), round-by-round AES, differential and linear cryptanalysis, and side-channel attacks.

### [Chapter 06: Modes of Operation and Authenticated Encryption]({{ site.baseurl }}/contents/en/chapter06/) (6 core + 3 closing lessons)

A block cipher alone is not an encryption scheme. ECB leaks structure, CBC and CTR achieve IND-CPA, padding oracle attacks break unauthenticated CBC, and AEAD (Encrypt-then-MAC, AES-GCM, ChaCha20-Poly1305) provides both confidentiality and integrity.

---

## Part III. Integrity and Authentication (Chapter 07)

### [Chapter 07: Hash Functions, MACs, and Key Derivation]({{ site.baseurl }}/contents/en/chapter07/) (6 core + 3 closing lessons)

Cryptographic hash functions and their three security properties, Merkle–Damgård construction and length-extension attacks, sponge constructions and SHA-3, the birthday paradox, HMAC and Poly1305, key derivation functions (HKDF, Argon2), and Merkle trees.

---

## Part IV. Number-Theoretic and Algebraic Foundations (Chapter 08)

### [Chapter 08: Number-Theoretic and Algebraic Foundations]({{ site.baseurl }}/contents/en/chapter08/) (6 core + 3 closing lessons)

Mathematical tools for public-key cryptography: extended Euclidean algorithm, cyclic groups and Lagrange's theorem, Fermat, Euler, and the Chinese Remainder Theorem, fast modular exponentiation, Miller–Rabin primality testing, finite fields, and quadratic residues.

---

## Part V. Classical Public-Key Cryptography (Chapters 09–10)

### [Chapter 09: Discrete Logarithms and Key Exchange]({{ site.baseurl }}/contents/en/chapter09/) (6 core + 3 closing lessons)

The discrete logarithm problem, Diffie–Hellman with CDH and DDH assumptions, ElGamal encryption, man-in-the-middle attacks, and DLP algorithms: baby-step giant-step, Pollard rho, and Pohlig–Hellman.

### [Chapter 10: RSA]({{ site.baseurl }}/contents/en/chapter10/) (7 core + 3 closing lessons)

The RSA problem, key generation and CRT-RSA, why textbook RSA is insecure, OAEP and CCA security, integer factorization algorithms, and Wiener, Håstad, Coppersmith, and Bleichenbacher attacks.

---

## Part VI. Elliptic Curves (Chapter 11)

### [Chapter 11: Elliptic Curve Cryptography]({{ site.baseurl }}/contents/en/chapter11/) (7 core + 3 closing lessons)

Elliptic curves over the reals and over prime finite fields, Hasse's theorem, the ECDLP, Montgomery curves and X25519, ECDSA and the PS3 repeated-nonce failure, Ed25519, and an introduction to pairings and BLS signatures.

---

## Part VII. Digital Signatures, PKI, and Protocols (Chapters 12–13)

### [Chapter 12: Digital Signatures and PKI]({{ site.baseurl }}/contents/en/chapter12/) (5 core + 3 closing lessons)

Digital signature definitions and EUF-CMA security, RSA-PSS, Schnorr signatures and the Fiat–Shamir transform, X.509 certificates, PKI and Certificate Transparency, and hash-based signatures.

### [Chapter 13: Secure Protocols in Practice]({{ site.baseurl }}/contents/en/chapter13/) (5 core + 3 closing lessons)

TLS 1.3 and its key schedule, forward secrecy and 0-RTT, Signal with X3DH and the Double Ratchet, SSH, WireGuard and the Noise framework, WebAuthn and passkeys. Historical vulnerabilities such as Heartbleed, POODLE, and Logjam are analyzed in the closing lessons.

---

## Part VIII. Advanced Cryptography (Chapter 14)

### [Chapter 14: Advanced Cryptography]({{ site.baseurl }}/contents/en/chapter14/) (7 core + 3 closing lessons)

Zero-knowledge proofs from graph coloring to Σ-protocols and an overview of zk-SNARKs (R1CS, Groth16, PLONK), Shamir secret sharing, oblivious transfer and Yao's garbled circuits for MPC, homomorphic encryption (Paillier, BFV, CKKS, FHE), commitments, and ring signatures.

---

## Part IX. Post-Quantum Cryptography (Chapter 15)

### [Chapter 15: Post-Quantum Cryptography]({{ site.baseurl }}/contents/en/chapter15/) (7 core + 3 closing lessons)

What Shor's and Grover's algorithms threaten, lattices and SVP/CVP, the LLL algorithm, LWE and Module-LWE, the three NIST standards ML-KEM (FIPS 203), ML-DSA (FIPS 204), and SLH-DSA (FIPS 205), hybrid migration with X25519MLKEM768, and comparison with QKD/BB84.
