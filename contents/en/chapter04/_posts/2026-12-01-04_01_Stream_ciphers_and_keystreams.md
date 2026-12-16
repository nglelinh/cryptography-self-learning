---
layout: post
title: "Stream Ciphers and Pseudorandom Keystreams"
chapter: '04'
order: 1
lang: en
categories:
- chapter04
excerpt: "Stream ciphers replace the true random pad of the one-time pad with a pseudorandom keystream derived from a short key and a nonce; IND-EAV/IND-CPA security and reduction from a PRG."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson, you will be able to:

- explain how a stream cipher overcomes the key-length barrier of the one-time pad using a pseudorandom generator (PRG) and a nonce;
- distinguish synchronous stream ciphers from self-synchronizing stream ciphers;
- state IND-EAV and IND-CPA security for nonce-based stream ciphers and prove the security reduction from a PRG;
- explain why a bare stream cipher provides confidentiality only and not integrity.

</div>

## Opening Problem

In Chapter 02, Shannon's theorem established a harsh lower bound: achieving perfect secrecy like the one-time pad requires a key at least as long as the total message length. If a video call streams 2 gigabytes of data, the two parties cannot pre-share a 2-gigabyte key.

**Question:** Using only a short 256-bit secret key, how can two parties encrypt gigabytes of data on the fly, byte by byte as it arrives, so that no polynomial-time eavesdropper can distinguish the ciphertext from random bits?

## Intuition and Exploration

The core idea of a **stream cipher** is simple: keep the fast XOR operation of the one-time pad, but replace the truly random pad with a **pseudorandom keystream** stretched from a short key $k$ (and a non-repeating initialization value called a **nonce** or **IV**).

- For a single message, a pseudorandom generator $G(k)$ stretches $k \in \{0, 1\}^n$ into an $\ell$-bit keystream, and encryption computes $c = m \oplus G(k)$.
- For multiple messages under the same key $k$, reusing $G(k)$ would be catastrophic; instead, the keystream generator takes a fresh public **nonce** $N$ for each message: $c = (N, m \oplus \mathsf{KS}(k, N))$.

In a **synchronous** stream cipher (such as RC4, ChaCha20, or AES-CTR), the keystream depends only on $(k, N)$ and bit position, not on prior plaintext or ciphertext. Flipping one bit in transit corrupts only that single plaintext bit (no error propagation), though losing a bit breaks alignment unless packets carry sequence numbers. By contrast, a **self-synchronizing** stream cipher (such as CFB mode, Chapter 06) feeds recent ciphertext bits back into the state so it resynchronizes automatically after a few blocks.

## Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">
**Definition 1 (One-Time Stream Cipher from a PRG).** Let $G : \{0, 1\}^n \to \{0, 1\}^{\ell(n)}$ be a pseudorandom generator (Lesson 03.02). The one-time stream cipher $\Pi_G = (\mathsf{Gen}, \mathsf{Enc}, \mathsf{Dec})$ on message space $\{0, 1\}^{\ell(n)}$ is defined by:

- $\mathsf{Gen}(1^n)$: sample $k \leftarrow \{0, 1\}^n$ uniformly.
- $\mathsf{Enc}_k(m) = G(k) \oplus m$.
- $\mathsf{Dec}_k(c) = G(k) \oplus c$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1 (IND-EAV Security of a PRG Stream Cipher).** If $G$ is a secure pseudorandom generator, then $\Pi_G$ is IND-EAV secure (Lesson 03.01). Specifically, for every polynomial-time adversary $\mathcal{A}$, there exists a distinguisher $\mathcal{D}$ running in comparable time such that

$$\mathrm{Adv}^{\mathsf{eav}}_{\Pi_G}(\mathcal{A}) \le \mathrm{Adv}^{\mathsf{prg}}_G(\mathcal{D}).$$
</div>

<div class="textbook-proof" markdown="1">
**Proof.** We use a reduction (Lesson 03.04). Given an adversary $\mathcal{A}$ against $\Pi_G$, construct a distinguisher $\mathcal{D}$ receiving input $w \in \{0, 1\}^{\ell(n)}$ (either $G(k)$ for uniform $k$, or a truly uniform $r \in \{0, 1\}^{\ell(n)}$):

1. $\mathcal{D}$ runs $\mathcal{A}$ to obtain two equal-length messages $(m_0, m_1)$.
2. $\mathcal{D}$ samples $b \leftarrow \{0, 1\}$, computes $c = w \oplus m_b$, and gives $c$ to $\mathcal{A}$.
3. $\mathcal{A}$ outputs a guess $b'$; $\mathcal{D}$ outputs $1$ if $b' = b$ and $0$ otherwise.

When $w = G(k)$, $\mathcal{A}$'s view is identical to $\mathsf{PrivK}^{\mathsf{eav}}_{\mathcal{A}, \Pi_G}$, so $\Pr[\mathcal{D}(G(k)) = 1] = \frac{1}{2} + \mathrm{Adv}^{\mathsf{eav}}_{\Pi_G}(\mathcal{A})$. When $w = r$ is uniform, $c = r \oplus m_b$ is a one-time pad with perfect secrecy (Lesson 02.03), so $\Pr[\mathcal{D}(r) = 1] = \frac{1}{2}$. Subtracting yields $\mathrm{Adv}^{\mathsf{prg}}_G(\mathcal{D}) = \mathrm{Adv}^{\mathsf{eav}}_{\Pi_G}(\mathcal{A})$, which is negligible because $G$ is a PRG.
</div>

To encrypt **many** messages (IND-CPA security), the keystream generator takes a fresh **nonce** $N$ that must never repeat under the same key $k$.

<div class="textbook-definition" markdown="1">
**Definition 2 (Nonce-Based Stream Cipher).** A nonce-based stream cipher $\Pi = (\mathsf{Gen}, \mathsf{Enc}, \mathsf{Dec})$ with key space $\mathcal{K}$ and nonce space $\mathcal{N}$ sets $\mathsf{Enc}_k(N, m) = \mathsf{KS}(k, N, \lvert m \rvert) \oplus m$, where $\mathsf{KS}(k, N, \ell)$ outputs an $\ell$-bit keystream. Usage requirement: for a given key $k$, each nonce $N \in \mathcal{N}$ is used at most once.
</div>

<div class="textbook-statement" markdown="1">
**Core security rule.** Synchronous stream ciphers are **malleable**, just like the one-time pad: XORing a mask $\Delta$ into the ciphertext gives $c' = c \oplus \Delta$, which decrypts to $m' = m \oplus \Delta$. Real-world stream ciphers must **always** be paired with a MAC to form an AEAD scheme (such as ChaCha20-Poly1305, Chapter 06).
</div>

## Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (Malleability of a stream cipher).** Suppose a payment record has ASCII plaintext $m = \text{"PAY 0100"}$ (8 bytes), encrypted as $c = m \oplus \mathsf{KS}(k, N)$. An active attacker who does not know $k$ knows that byte 4 (0-indexed) holds `'0'` (`0x30`) and wants to change it to `'9'` (`0x39`).

The attacker computes $\Delta_4 = \texttt{0x30} \oplus \texttt{0x39} = \texttt{0x09}$ and replaces $c'_4 = c_4 \oplus \texttt{0x09}$. Decryption yields:

$$m'_4 = c'_4 \oplus \mathsf{KS}_4 = (m_4 \oplus \mathsf{KS}_4 \oplus \texttt{0x09}) \oplus \mathsf{KS}_4 = \texttt{0x30} \oplus \texttt{0x09} = \texttt{0x39} = \text{'9'}.$$

The amount changes from `0100` to `9100` without ever recovering $k$.
</div>

## Applications

Stream ciphers power high-throughput, low-latency protocols and platforms without dedicated AES hardware:

- **Mobile networks and IoT:** low-gate-count packet encryption (historically A5/1; modern standards use SNOW 3G, ZUC, and ChaCha20).
- **Modern Internet (TLS 1.3, QUIC, WireGuard):** the AEAD suite **ChaCha20-Poly1305** runs at high speed in constant time (resisting cache-timing attacks) on mobile CPUs lacking AES-NI instructions.

## Exercises and Extensions

### Tier 1: Computational

**Exercise 1.** Given the first two keystream bytes `a5 3c` (hex) and plaintext `48 69` (`"Hi"`), compute the ciphertext and verify decryption.

<details markdown="1">
<summary>Answer</summary>

`0x48 ^ 0xa5 = 0xed`, `0x69 ^ 0x3c = 0x55`. Ciphertext is `ed 55`. Decrypting: `0xed ^ 0xa5 = 0x48`, `0x55 ^ 0x3c = 0x69`.

</details>

### Tier 2: Conceptual

**Exercise 2.** A noisy wireless link randomly flips 1 bit in transit (without dropping bits). Compare the effect of this 1-bit error on decryption in a synchronous stream cipher versus CBC block mode (where 1 flipped bit scrambles an entire 128-bit block).

<details markdown="1">
<summary>Answer</summary>

In a synchronous stream cipher, $m'_i = c'_i \oplus z_i$, so flipping 1 ciphertext bit flips only the matching plaintext bit with zero error propagation. However, this also means there is no integrity check without a MAC.

</details>

### Tier 3: Analytical & Proofs

**Exercise 3.** Suppose in Definition 1, the generator $G(k)$ always sets its last bit to the XOR parity of all preceding bits. Construct an adversary $\mathcal{A}$ that breaks IND-EAV security of $\Pi_G$ with advantage exactly $1/2$.

<details markdown="1">
<summary>Answer</summary>

Choose $m_0 = 0^{\ell}$ (even parity $0$) and $m_1 = 0^{\ell - 1}1$ (odd parity $1$). For every $k$, $G(k)$ has parity $0$, so the challenge ciphertext $c = G(k) \oplus m_b$ has parity equal to $b$. $\mathcal{A}$ simply XORs all bits of $c$ and outputs the result, winning with probability $1$ (advantage $\lvert 1 - 1/2 \rvert = 1/2$).

</details>

### Tier 4: Comparative & Critical Thinking

**Exercise 4.** Why can a deterministic stream cipher without a nonce ($\mathsf{Enc}_k(m) = G(k) \oplus m$) achieve IND-EAV security yet **never** achieve IND-CPA security?

<details markdown="1">
<summary>Answer</summary>

In the IND-CPA game, the adversary may query the encryption oracle first. Querying $m = 0^{\ell}$ returns $c = G(k) \oplus 0^{\ell} = G(k)$, revealing the entire keystream and allowing immediate decryption of any challenge ciphertext $c^* = G(k) \oplus m_b$. Multi-message security therefore requires a fresh nonce or randomized encryption.

</details>

### Tier 5: Exploratory

**Exercise 5.** Suppose a protocol encrypts billions of short packets under a single 256-bit session key. If the nonce is only 32 bits long and chosen uniformly at random per packet, use the birthday bound (Lesson 03.03) to estimate after how many packets a nonce collision exceeds $50\%$ probability, and compare counter-based nonces against 96-bit and 192-bit (XChaCha20) random nonces.

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- Stream ciphers replace the OTP's true random pad with a pseudorandom keystream derived from a short key and a nonce.
- If $G$ is a secure PRG, the one-time stream cipher $\Pi_G$ is IND-EAV secure with advantage bounded by $\mathrm{Adv}^{\mathsf{prg}}_G$.
- Multi-message security requires unique nonces; because synchronous stream ciphers are malleable, always combine them with a MAC (AEAD).

</div>

## References

- J. Katz, Y. Lindell. *Introduction to Modern Cryptography*, 3rd ed., CRC Press, 2020, Chapter 3.
- C. Paar, J. Pelzl. *Understanding Cryptography*, Springer, 2010, Chapter 2.
- D. Boneh, V. Shoup. *A Graduate Course in Applied Cryptography*, draft v0.6, Chapter 3.
