---
layout: post
title: "What is cryptography: confidentiality, integrity, authentication, non-repudiation"
chapter: '00'
order: 1
lang: en
categories:
- chapter00
excerpt: "The four security goals cryptography serves, which tool meets which goal, and what cryptography cannot do."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- state the four security goals: confidentiality, integrity, authentication, non-repudiation;
- given a concrete situation, say which goal is threatened;
- match each goal with the kind of cryptographic tool that meets it (encryption, MAC, digital signature, hash function);
- tell symmetric and public-key cryptography apart at the level of ideas;
- list what cryptography does not protect.

</div>

## Opening Problem

An sends Bình the command "transfer 5 million dong to account 0123" over the network. Between them sits Huy, who controls a router on the path. Huy can do four different things:

1. read the command and learn how much money An sends to whom;
2. change "5 million" into "50 million" or change the account number;
3. write a new command himself and sign it as An;
4. do nothing, but later An says "I never gave that command".

Each action corresponds to a different security goal. Action 1 breaks **confidentiality**, action 2 breaks **integrity**, action 3 breaks **authentication**, action 4 is a **non-repudiation** problem. A tool that solves action 1 does not necessarily solve action 2: encryption hides the content, but as Lesson 00.03 shows, many ciphers let you modify the ciphertext without knowing the key.

**Question:** How can we separate confidentiality, integrity, authentication, and non-repudiation sharply enough to choose the right cryptographic primitive for each real-world threat?

## Intuition and Exploration

The most common engineering mistake in security design is assuming that *encryption alone* protects against every attack. In reality, each security goal defends against a distinct adversary capability and requires its own mathematical primitive—ranging from fast shared-key symmetric tools to public-key primitives that convince a neutral third party.

## Formal Definitions and Main Results

### The four security goals

<div class="textbook-definition" markdown="1">
**Definition 1 (The four security goals).** Consider a message $m$ sent from a sender to a receiver over a channel that an adversary can read and tamper with.

- **Confidentiality:** anyone without the key learns nothing about $m$ beyond what is allowed to leak (usually the length of $m$).
- **Integrity:** the receiver detects whether $m$ was modified in transit.
- **Authentication:** the receiver can check that $m$ really was created by the sender. Message authentication implies integrity: a modified message is no longer the message the sender created.
- **Non-repudiation:** the receiver can convince a **third party** that the sender created $m$, so the sender cannot deny it.
</div>

The last three goals are often lumped together, but they differ in *who* can verify. For authentication only the receiver needs to be convinced. For non-repudiation an outside judge must be convinced too. This difference decides which tool to use, as Section 3 explains.

Besides these four there are other goals such as **availability** (the system keeps serving, resisting denial-of-service attacks) or **anonymity**. Availability is mostly a matter of network and systems engineering rather than cryptography; this course focuses on the four goals of Definition 1.

### Which tool for which goal

Cryptography provides a number of **primitives**, basic algorithms with a clear security definition. Two large families:

- **Symmetric cryptography:** both parties share one secret key $k$. Fast, short keys (128 or 256 bits). Difficulty: the two parties must already have $k$.
- **Public-key (asymmetric) cryptography:** each person has a key pair $(pk, sk)$. Everyone knows $pk$, only the owner knows $sk$. Much slower, but it solves the problem of two people who have never met.

| Goal | Symmetric | Public key |
|---|---|---|
| Confidentiality | symmetric encryption (AES, ChaCha20; Chapters 04–06) | public-key encryption, KEM (RSA-OAEP, ML-KEM; Chapters 10, 15) |
| Integrity and authentication | MAC (HMAC, Poly1305; Chapter 07) | digital signature (ECDSA, Ed25519; Chapter 12) |
| Non-repudiation | not achievable | digital signature |
| Confidentiality and authentication together | authenticated encryption AEAD (AES-GCM; Chapter 06) | key exchange followed by AEAD (TLS; Chapter 13) |

<div class="textbook-theorem" markdown="1">
**Proposition 1 (A MAC gives no non-repudiation).** If sender and receiver share a key $k$ used to compute the tag $t = \mathsf{Mac}_k(m)$, then from the pair $(m, t)$ a third party cannot tell which of the two created $t$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** The algorithm $\mathsf{Mac}$ is public (Kerckhoffs's principle, Lesson 00.02) and both parties hold $k$. Hence the receiver can also compute exactly $t = \mathsf{Mac}_k(m)$ for any $m$. The distribution of the pair $(m, t)$ is the same whether the sender or the receiver produced it, so no test by a third party can distinguish the two cases.
</div>

Digital signatures fix this because only the sender holds the signing key $sk$; the receiver only has the verification key $pk$ and cannot sign.

A cryptographic hash function (SHA-256, SHA-3; Chapter 07) has no key and by itself provides neither confidentiality nor authentication. It is a building block for MACs and signatures, and it checks integrity when the hash value is obtained through a trusted channel (for example a download page that publishes the SHA-256 value over HTTPS).

<div class="textbook-statement" markdown="1">
**Remember.** Encryption only provides confidentiality. To detect modification you must add a MAC or a digital signature, or use authenticated encryption (AEAD) directly. For non-repudiation you need a digital signature.
</div>

## Worked Examples and Computation

### An example: encryption does not give integrity

<div class="textbook-example" markdown="1">
**Example 1 (flipping bits in an XOR ciphertext).** Suppose the command is encrypted by XOR with a secret keystream: $c = m \oplus k$ (this is the one-time pad, Chapter 02). Huy does not know $k$ but guesses the format: byte 7 (counting from 0) of $m$ is the first digit of the amount, currently "5" (ASCII $0x35$). Huy wants to turn it into "9" ($0x39$). He XORs byte 7 of $c$ with $\Delta = 0x35 \oplus 0x39 = 0x0C$. When Bình decrypts:

$$
(c_7 \oplus \Delta) \oplus k_7 = m_7 \oplus \Delta = 0x35 \oplus 0x0C = 0x39 .
$$

Bình receives "9 million" and has no way to know the ciphertext was modified. The cipher still has perfect secrecy (Huy learns nothing about $k$), but there is no integrity.
</div>

Check in Python:

~~~python
m = b"chuyen 5 trieu vao tk 0123"
k = bytes(range(17, 17 + len(m)))          # example keystream, unknown to Huy
c = bytes(a ^ b for a, b in zip(m, k))
i = m.index(b"5")                           # Huy only needs the position, not k
c2 = c[:i] + bytes([c[i] ^ (ord("5") ^ ord("9"))]) + c[i + 1:]
print(bytes(a ^ b for a, b in zip(c2, k)))  # b'chuyen 9 trieu vao tk 0123'
~~~

## Applications

### What cryptography cannot do

Cryptography protects data only when its assumptions hold: keys stay secret, algorithms are implemented correctly, randomness is good enough. Many real incidents do not come from breaking an algorithm:

- **Leaked keys** through source code, logs, malware-infected machines.
- **Implementation errors**: nonce reuse, comparing MAC tags the wrong way, leaks through running time (Chapters 05, 06).
- **Weak random number generators**: predictable keys (Chapter 03).
- **Metadata** (who talks to whom, when, how long the messages are) often still leaks even when content is encrypted.
- **People**: phishing for passwords and one-time codes.

<div class="textbook-statement" markdown="1">
**Rule of practice.** When using cryptography in a real product, use vetted libraries (libsodium, the language's standard crypto library, OpenSSL/BoringSSL) and standard protocols (TLS 1.3). Do not design your own cipher and do not implement algorithms yourself for real systems. The labs in this course implement algorithms only to understand how they work and how they break.
</div>

## Exercises and Extensions

### Tier 1: Computational

**Exercise 1.** Suppose a 1-byte plaintext `'A'` (ASCII `0x41`) is encrypted by XOR with an unknown key $k$. If an active attacker wants the decrypted byte to become `'C'` (`0x43`), compute the mask $\Delta$ to XOR into the ciphertext byte.

<details markdown="1">
<summary>Solution</summary>

We set $\Delta = \text{0x41} \oplus \text{0x43} = \text{0x02}$. Upon decryption, $(c \oplus \Delta) \oplus k = m \oplus \Delta = \text{0x41} \oplus \text{0x02} = \text{0x43}$ (`'C'`).

</details>

### Tier 2: Conceptual

**Exercise 2.** A banking app uses symmetric encryption alone (with no MAC or digital signature) to send transfer instructions. Which security goals can an active network attacker violate without learning the secret key?

<details markdown="1">
<summary>Solution</summary>

The attacker can violate **integrity** (and **authentication**), for example by flipping bits in the ciphertext (as in XOR/stream encryption) or replaying packets, because bare encryption provides only confidentiality.

</details>

### Tier 3: Analytical & Proofs

**Exercise 3.** Prove that in a two-party setting sharing a single symmetric key $k$, no message authentication scheme using only $k$ can achieve **non-repudiation** before a neutral judge.

<details markdown="1">
<summary>Solution</summary>

Because both sender Alice and receiver Bob possess the identical key $k$ and the algorithm is public (Kerckhoffs's principle), any valid pair $(m, t)$ Alice can generate can also be generated by Bob with the exact same probability distribution. Hence no test performed by a third-party judge can distinguish who created $(m, t)$.

</details>

### Tier 4: Comparative & Critical Thinking

**Exercise 4.** Compare the roles of an unkeyed cryptographic hash function (such as SHA-256) and a MAC (such as HMAC-SHA256). When is checking a SHA-256 digest sufficient for integrity, and when is a MAC or digital signature mandatory?

<details markdown="1">
<summary>Solution</summary>

SHA-256 has no secret key: it protects against accidental corruption or against an attacker who cannot alter the reference digest (e.g., when the digest is fetched over an already authenticated channel). When the attacker controls the entire channel and can replace both the file and its digest, a MAC (with a shared key) or digital signature (for public verification and non-repudiation) is required.

</details>

### Tier 5: Exploratory

**Exercise 5.** Inspect a real system you use daily (such as electronic invoice signing, bank Smart OTP approvals, or mobile app updates) and map out which concrete layer provides confidentiality, integrity, authentication, and non-repudiation.

**Additional Practice.**

**Exercise 1.** For each situation, name the threatened security goal: (a) a crook reads your salary email; (b) a website impersonating a bank; (c) a crook intercepts a software update file and inserts malware; (d) a party signs an electronic contract and then says they never signed.

<details markdown="1">
<summary>Answer</summary>

(a) confidentiality; (b) authentication (server authentication); (c) integrity and origin authentication; (d) non-repudiation.

</details>

**Exercise 2.** Why does a digital signature give non-repudiation while a MAC does not? Answer in one sentence based on who holds which key.

<details markdown="1">
<summary>Answer</summary>

With a MAC the receiver also holds the key and can also create tags; with a signature only the signer holds $sk$, the receiver only has $pk$ to verify.

</details>

**Exercise 3.** In Example 1, Huy wants to change the account number "0123" into "0129". Compute the $\Delta$ to XOR into the last byte of the ciphertext.

<details markdown="1">
<summary>Answer</summary>

$\Delta = $ "3" $\oplus$ "9" $= 0x33 \oplus 0x39 = 0x0A$.

</details>

**Exercise 4.** A download page publishes the SHA-256 value of a file on the same server that hosts the file. Which adversary does checking this hash protect against, and which does it not?

<details markdown="1">
<summary>Answer</summary>

It protects against transmission errors and against an adversary who can only modify the file on a mirror. It does not protect against someone who takes over the server, since they can change both the file and the hash. Defending against that needs a digital signature with a public key obtained through another channel.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- Four goals: confidentiality, integrity, authentication, non-repudiation. They are different and need different tools.
- Encryption only gives confidentiality; a MAC gives integrity and authentication between two parties sharing a key; a digital signature adds non-repudiation.
- Most real incidents come from key management, implementation and randomness, not from breaking the algorithm.

</div>

## References

- J. Katz, Y. Lindell. *Introduction to Modern Cryptography*, 3rd ed., CRC Press, 2020, Chapter 1.
- C. Paar, J. Pelzl. *Understanding Cryptography*, Springer, 2010, Chapters 1 and 10.
- A. Menezes, P. van Oorschot, S. Vanstone. *Handbook of Applied Cryptography*, CRC Press, 1996, Chapter 1.
