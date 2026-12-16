---
layout: post
title: "Padding Oracle Attacks on CBC"
chapter: '06'
order: 4
lang: en
categories:
- chapter06
excerpt: "How a single bit of PKCS#7 padding feedback turns a server into a CCA decryption oracle, recovering full AES-CBC plaintexts byte-by-byte without the key."
---

<div class="textbook-objectives" markdown="1">

**Learning Objectives.** After this lesson, you will be able to:

- explain how CBC decryption $P_i = D_k(C_i) \oplus C_{i-1}$ lets an attacker steer individual bytes of $P_i$ by editing $C_{i-1}$;
- trace Vaudenay's algorithm recovering a full 16-byte block in at most $16 \times 256 = 4{,}096$ oracle queries;
- explain why MAC-then-Encrypt timing or error discrepancies led to real-world breaks like Lucky 13 and POODLE.

</div>

## Opening Problem

Suppose a web server encrypts session cookies with standard **AES-CBC** using a secret 128-bit key and a fresh random IV per cookie—achieving textbook IND-CPA security! When a client returns a cookie, the server decrypts it: if PKCS#7 padding fails, it returns HTTP `500 Invalid Padding`; if padding succeeds but the cookie JSON is invalid, it returns `403 Forbidden`.

**Question:** Using **only this 1-bit signal** (*valid vs. invalid padding*), how can an attacker decrypt the entire secret cookie in under a second without knowing a single bit of the AES key?

## Intuition and Exploration

Recall the CBC decryption equation for block $i$:

$$
P_i = I_i \oplus C_{i-1}, \qquad \text{where } I_i = D_k(C_i) .
$$

The intermediate state $I_i = D_k(C_i)$ is unknown, yet $C_{i-1}$ is completely attacker-controlled! By setting the last byte $C'_{i-1}[15] = g \in \{0, \dots, 255\}$ and submitting $(C'_{i-1}, C_i)$ to the server, the server computes $P'_i[15] = I_i[15] \oplus g$. Among all 256 guesses $g$, one forces $P'_i[15] = \text{0x01}$, triggering "valid padding"! At that instant the attacker learns $I_i[15] = g \oplus \text{0x01}$, and immediately recovers the true plaintext byte:

$$
P_i[15] = I_i[15] \oplus C_{i-1}[15] .
$$

Next, the attacker locks byte $15$ to `0x02` by setting $C'_{i-1}[15] = I_i[15] \oplus \text{0x02}$, and sweeps $C'_{i-1}[14]$ to hit `0x02 0x02`, walking backward across all 16 bytes!

## Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">
**Definition 1 (Padding Oracle).** A *Padding Oracle* is an oracle $\mathcal{O}(\mathrm{IV}, C) \in \{\mathsf{True}, \mathsf{False}\}$ that accepts any CBC ciphertext and returns $\mathsf{True}$ if and only if $\mathsf{Dec}_k(\mathrm{IV}, C)$ has valid PKCS#7 padding.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Vaudenay 2002).** Given any block pair $(C_{i-1}, C_i)$ under AES-CBC-PKCS#7, an adversary recovers all 16 bytes of $P_i$ using at most $16 \times 256 = 4{,}096$ queries ($\approx 2{,}048$ on average) to $\mathcal{O}$.
</div>

<div class="textbook-statement" markdown="1">
**Edge Case on the Last Byte.** While targeting `0x01` at index $15$, there is a $1/256$ chance that the modified block accidentally ends in `0x02 0x02` (or `0x03 0x03 0x03`). Flipping 1 bit of $C'_{i-1}[14]$ disambiguates immediately: if the oracle still returns $\mathsf{True}$, then $P'_i[15]$ is genuinely `0x01`.
</div>

## Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (Hand-Cracking the Final Byte).** Suppose $C_0[15] = \text{0x0f}$. Sweeping $g = 0, \dots, 255$ in $C'_0[15]$ on $(C'_0, C_1)$, the oracle returns $\mathsf{True}$ at $g = \text{0x08}$ (and remains $\mathsf{True}$ after flipping a bit in byte 14). Then:

$$
I_1[15] = \text{0x08} \oplus \text{0x01} = \text{0x09}, \qquad P_1[15] = I_1[15] \oplus C_0[15] = \text{0x09} \oplus \text{0x0f} = \text{0x06} .
$$

The attacker now knows $P_1$ ends in `0x06` (6 bytes of PKCS#7 padding!) without touching the AES key.
</div>

Run the full attack in `labs/chapter06/lab06_padding_oracle.py`:

~~~python
from lab06_padding_oracle import make_padding_oracle, attack_cbc_ciphertext

oracle = make_padding_oracle(key)
recovered = attack_cbc_ciphertext(oracle, iv, ct)  # Recovers full plaintext!
~~~

## Applications

- **Historic Exploits:** The **ASP.NET Padding Oracle (2010)** decrypted and forged authentication cookies across major web apps; **POODLE (2014)** broke SSL 3.0 CBC; and **Lucky 13 (2013)** turned microsecond HMAC timing differences in TLS *MAC-then-Encrypt* into a timing-based Padding Oracle.
- **Defense:** Never leak padding vs. authentication errors, and above all: **always verify ciphertext integrity before decrypting** (Encrypt-then-MAC or AEAD, Lesson 06.05).

## Exercises and Extensions

### Tier 1: Computational

**Exercise 1.** In a Padding Oracle attack, $C_{i-1}[15] = \text{0x3a}$, and $C'_{i-1}[15] = \text{0x4f}$ triggers valid `0x01` padding (verified not to be length $\ge 2$). Compute $I_i[15]$ and $P_i[15]$.

<details markdown="1">
<summary>Solution</summary>

$I_i[15] = \text{0x4f} \oplus \text{0x01} = \text{0x4e}$. Thus $P_i[15] = \text{0x4e} \oplus \text{0x3a} = \text{0x74}$ (ASCII `'t'`).

</details>

### Tier 2: Conceptual

**Exercise 2.** A developer merges `500 Invalid Padding` and `403 Invalid Cookie` into a single generic `400 Bad Request` page, yet padding check returns in $1\,\mu\text{s}$ whereas JSON signature parsing takes $2\,\text{ms}$. Is the Padding Oracle eliminated?

<details markdown="1">
<summary>Solution</summary>

**No!** The attacker measures response latency ($1\,\mu\text{s}$ vs. $2\,\text{ms}$) as a **timing side channel** to distinguish valid from invalid padding even when HTTP status and body are identical.

</details>

### Tier 3: Analytical & Proofs

**Exercise 3.** Suppose you have already recovered $I_i[15] = \text{0x91}$ and $I_i[14] = \text{0x2b}$. To recover $P_i[13]$, we want the last three bytes of $P'_i$ to form `0x03 0x03 0x03`. Compute the exact values to place in $C'_{i-1}[14]$ and $C'_{i-1}[15]$.

<details markdown="1">
<summary>Solution</summary>

Set $C'_{i-1}[14] = I_i[14] \oplus \text{0x03} = \text{0x2b} \oplus \text{0x03} = \text{0x28}$ and $C'_{i-1}[15] = I_i[15] \oplus \text{0x03} = \text{0x91} \oplus \text{0x03} = \text{0x92}$, then sweep the 256 guesses for $C'_{i-1}[13]$.

</details>

### Tier 4: Comparative & Critical Thinking

**Exercise 4.** Why does the **IND-CPA** game fail to catch CBC's Padding Oracle vulnerability, whereas **IND-CCA** catches it immediately?

<details markdown="1">
<summary>Solution</summary>

IND-CPA grants only an *encryption* oracle and never lets the adversary submit modified ciphertexts for decryption. Real servers act as partial *decryption* oracles (IND-CCA): even a single leaked valid/invalid bit suffices to decrypt the challenge ciphertext.

</details>

### Tier 5: Exploratory

**Exercise 5.** Research why, even after constant-time PKCS#7 + MAC-then-Encrypt patches for Lucky 13 in TLS 1.2, the cryptography community chose to remove CBC modes completely from TLS 1.3.

**Additional Practice.**

**Exercise 6.** Run `test_padding_oracle()` in `labs/chapter06/test_lab06.py` and count the total number of `oracle(...)` calls needed to decrypt a 3-block (48-byte) cookie.

<details markdown="1">
<summary>Solution</summary>

At $\approx 128$ queries per byte on average, 48 bytes take around $6{,}100$ queries (at most $12{,}288$), finishing in well under 0.1 seconds.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- Padding Oracle attacks exploit $P_i = D_k(C_i) \oplus C_{i-1}$ to steer padding bytes of $P_i$ via edits to $C_{i-1}$.
- Even 1 bit of padding feedback (including via response timing) suffices to decrypt a 16-byte block in at most $4{,}096$ queries.
- The only principled fix is **verifying ciphertext integrity before decrypting** (AEAD / Encrypt-then-MAC).

</div>

## References

- S. Vaudenay. "Security Flaws Induced by CBC Padding — Applications to SSL, IPSEC, WTLS...", *EUROCRYPT 2002*.
- N. AlFardan, K. Paterson. "Lucky Thirteen: Breaking the TLS and DTLS Record Protocols", *IEEE S&P 2013*.
- J. Katz, Y. Lindell. *Introduction to Modern Cryptography*, 3rd ed., CRC Press, 2020, Chapter 3.
