---
layout: post
title: "Modern applications: Cryptography in daily life: HTTPS, digital wallets, messaging"
chapter: '00'
order: 8
lang: en
categories:
- chapter00
excerpt: "Three systems used every day and the cryptographic primitives inside them: TLS 1.3 behind the HTTPS padlock, chip cards and one-time codes in payments, the Signal protocol in messaging apps."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- list the main steps of an HTTPS (TLS 1.3) connection and the security goal each step serves;
- explain why chip cards are harder to clone than magnetic-stripe cards, and how a time-based one-time code (TOTP) is computed;
- describe end-to-end encryption and the forward-secrecy properties of the Signal protocol;
- point to the chapter of this course that explains each component.

</div>

This lesson does not go into algorithmic details; its purpose is to show where the concepts of Lessons 00.01–00.04 appear in systems you use every day.

## Opening Problem

Every time you load an HTTPS page, tap a chip payment card, or send an end-to-end encrypted message, dozens of cryptographic primitives cooperate in milliseconds. Seeing this architecture upfront in Chapter 00 shows exactly where every later chapter fits in real systems.

**Question:** How do everyday systems like TLS 1.3, EMV chip cards, and Signal combine symmetric encryption, public-key exchange, MACs, and digital signatures to meet multiple security goals simultaneously?

## Intuition and Exploration

No single primitive does everything well: public-key cryptography solves *identity authentication* and *session-key agreement* between strangers, while symmetric AEAD handles bulk *confidentiality and integrity* at gigabit speeds.

## Formal Definitions and Main Results

<div class="textbook-statement" markdown="1">
**Hybrid Cryptography.** Almost all practical protocols split into two phases: (1) a handshake using public-key exchange (e.g., ECDHE) plus digital signatures (ECDSA/Ed25519) to authenticate peers and establish a shared session key; (2) a record layer using symmetric authenticated encryption (AEAD such as AES-GCM or ChaCha20-Poly1305) for fast confidentiality and integrity.
</div>

## Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (Primitive map of an HTTPS connection).** When a browser connects to a bank over TLS 1.3, an X.509 certificate signature authenticates the server; ephemeral X25519 establishes a forward-secret shared secret; HKDF-SHA256 derives traffic keys; and AES-128-GCM or ChaCha20-Poly1305 protects all HTTP traffic in both directions.
</div>

## Applications

### HTTPS: TLS 1.3

When the browser shows a padlock next to an `https://` address, the connection went through the TLS protocol. The current version is TLS 1.3 (RFC 8446). The handshake has these main steps:

1. **Key exchange.** Browser and server each send an ephemeral public key (usually X25519, Chapter 11; since 2024 major browsers also use the hybrid X25519MLKEM768, Chapter 15). From these both compute a shared secret that an eavesdropper cannot compute (Diffie–Hellman, Chapter 09).
2. **Server authentication.** The server sends a certificate (signed by a certificate authority) and signs the whole handshake transcript with its private key (digital signature, Chapter 12). The browser checks the signature and the certificate chain.
3. **Key derivation.** From the shared secret, HKDF (Chapter 07) derives separate keys for each direction.
4. **Record encryption.** All later data is protected with AEAD: AES-GCM or ChaCha20-Poly1305 (Chapter 06), with a different nonce for each record.

| Step | Primitive | Goal |
|---|---|---|
| Ephemeral key exchange | ECDH (X25519), ML-KEM | key agreement, forward secrecy |
| Certificate and handshake signature | ECDSA, RSA-PSS, Ed25519 | server authentication |
| Key derivation | HKDF with SHA-256 | separate keys per purpose |
| Records | AES-GCM, ChaCha20-Poly1305 | confidentiality, integrity |

<div class="textbook-definition" markdown="1">
**Definition 1 (Forward secrecy).** A protocol has **forward secrecy** if a future compromise of a party's long-term key does not help decrypt sessions that ended before.
</div>

TLS 1.3 has forward secrecy because session keys come from *ephemeral* Diffie–Hellman keys that are erased after the session; the server's long-term key is only used for signing. In TLS 1.2 with RSA key transport (removed in TLS 1.3), someone who records traffic today and obtains the server's RSA key next year can decrypt every old session.

### Payments: chip cards, tokens and OTP

A **magnetic-stripe card** stores fixed data; read it once and the card can be cloned. An **EMV chip card** holds a secret key that never leaves the chip. For each transaction the chip computes a **transaction cryptogram** with a MAC-like function over the amount, the date, a random number from the terminal and a transaction counter. The issuing bank, which holds the same key, verifies it. Copying the data readable from the chip does not help produce a cryptogram for a new transaction: this is MAC authentication (Lesson 00.01) plus a random challenge against replay.

**Phone wallets** (Apple Pay, Google Pay, Samsung Pay) do not send the real card number to the merchant but a device-specific **token** together with a per-transaction cryptogram, on the same principle.

**One-time codes** in banking or authenticator apps usually follow TOTP (RFC 6238), built on HOTP (RFC 4226): the code is a few digits extracted from an HMAC (Chapter 07) of a secret key and a time counter.

<div class="textbook-definition" markdown="1">
**Definition 2 (HOTP and TOTP).** With secret key $K$ and an 8-byte counter $C$, let $h = \mathrm{HMAC}(K, C)$. Let $o$ be the low 4 bits of the last byte of $h$, read the 4 bytes $h[o..o+3]$ as an unsigned integer, clear the top bit, and reduce modulo $10^d$: that is $\mathrm{HOTP}(K, C)$ with $d$ digits. **TOTP** is HOTP with $C = \lfloor (t - T_0) / X \rfloor$, where $t$ is Unix time, usually $T_0 = 0$ and $X = 30$ seconds.
</div>

<div class="textbook-example" markdown="1">
**Example 1 (RFC 6238 test vectors).** The key is the 20 ASCII bytes "12345678901234567890", HMAC-SHA1, $d = 8$. At $t = 59$ seconds, $C = \lfloor 59/30 \rfloor = 1$ and the TOTP is 94287082. At $t = 1111111109$, $C = 37037036$ and the TOTP is 07081804. With $d = 6$ and $C = 0$, the HOTP is 755224 (RFC 4226).
</div>

~~~python
import hmac, hashlib, struct

def hotp(key: bytes, counter: int, digits: int = 6) -> str:
    h = hmac.new(key, struct.pack(">Q", counter), hashlib.sha1).digest()
    o = h[-1] & 0x0F
    code = (int.from_bytes(h[o:o + 4], "big") & 0x7FFFFFFF) % 10**digits
    return str(code).zfill(digits)

def totp(key: bytes, t: int, step: int = 30, digits: int = 8) -> str:
    return hotp(key, t // step, digits)

K = b"12345678901234567890"
assert hotp(K, 0) == "755224"
assert totp(K, 59) == "94287082"
assert totp(K, 1111111109) == "07081804"
~~~

<div class="textbook-statement" markdown="1">
**Limits of OTP.** An OTP proves you hold the key $K$ (in your phone) right now. It does not stop a phishing page that relays your code to the crook immediately. The WebAuthn/passkey standard (Chapter 13) binds the signature to the site's domain name and so resists this kind of phishing.
</div>

### Messaging: end-to-end encryption with Signal

In **end-to-end** encryption only the sender's and receiver's devices hold the keys; the server only relays ciphertexts. The Signal protocol (used in Signal and WhatsApp, and in the end-to-end mode of some other apps) has two parts:

- **Initial key agreement** X3DH, and since 2023 PQXDH with an added post-quantum component: several Diffie–Hellman operations between the identity keys and ephemeral keys of both parties, allowing a conversation to start even when the receiver is offline.
- **Double Ratchet**: each message uses a new key. The key is "ratcheted" forward with a key derivation function after each message, and mixed with a fresh Diffie–Hellman value whenever the parties take turns.

The result is two properties: **forward secrecy** (compromising today's keys does not decrypt old messages, because old keys were erased and the derivation function cannot be inverted) and **post-compromise security** (after the adversary loses access, the next fresh Diffie–Hellman step brings the conversation back to safety).

<div class="textbook-statement" markdown="1">
**Remember.** End-to-end encryption protects *content*, not *metadata* such as who messages whom and when, and it does not protect when the device itself is compromised. Users also need to compare "safety numbers" to be sure the public key they received really belongs to the other person and not to a man in the middle.
</div>

## Exercises and Extensions

### Tier 1: Computational

**Exercise 1.** In a TLS 1.3 connection using `TLS_AES_128_GCM_SHA256` with X25519 key exchange and Ed25519 signatures, match each primitive to its role: (a) key exchange; (b) server authentication; (c) authenticated bulk encryption; (d) hashing and key derivation.

<details markdown="1">
<summary>Solution</summary>

(a) X25519; (b) Ed25519; (c) AES-128-GCM; (d) SHA-256 (used in HKDF-SHA256 and handshake transcript hashing).

</details>

### Tier 2: Conceptual

**Exercise 2.** What does forward secrecy mean in TLS 1.3 and Signal, and why does ephemeral Diffie–Hellman provide it?

<details markdown="1">
<summary>Solution</summary>

Forward secrecy guarantees that even if a server's long-term secret key is compromised later, previously recorded sessions remain undecryptable—because each session uses fresh ephemeral Diffie–Hellman keys that are erased once the session ends.

</details>

### Tier 3: Analytical & Proofs

**Exercise 3.** Explain why EMV chip cards resist cloning far better than magnetic-stripe cards when a skimmer is attached to an ATM.

<details markdown="1">
<summary>Solution</summary>

A magnetic stripe stores static data that can be copied verbatim onto a fake card. An EMV chip keeps its secret key locked inside tamper-resistant hardware and computes a fresh dynamic cryptogram bound to each transaction's nonce/counter, making sniffed data unusable for replay.

</details>

### Tier 4: Comparative & Critical Thinking

**Exercise 4.** Compare the trust model of HTTPS (client-to-server encryption) with end-to-end encryption (E2EE, as in Signal). In which case can the service provider's server read message contents?

<details markdown="1">
<summary>Solution</summary>

In standard HTTPS, encryption terminates at the service server, so the server sees the plaintext even though the network link is encrypted. In E2EE like Signal, message keys live only on the endpoints' devices; the relay server sees only ciphertext.

</details>

### Tier 5: Exploratory

**Exercise 5.** Inspect the TLS certificate details in your browser for a major website and record the negotiated TLS version, AEAD cipher suite, key-exchange group, and certificate signature algorithm.

**Additional Practice.**

**Exercise 1.** An adversary records all TLS 1.3 traffic of a bank in 2026, then in 2028 steals the server's long-term signing key. Can it read the 2026 sessions? What if it has a large enough quantum computer in 2035?

<details markdown="1">
<summary>Answer</summary>

In 2028: no, thanks to forward secrecy; the signing key only allows impersonating the server in the future. In 2035: if the sessions used plain X25519, a quantum computer solves the discrete logarithm problem from the recorded ephemeral keys, so yes. This is why the hybrid X25519MLKEM768 key exchange is being deployed now ("harvest now, decrypt later").

</details>

**Exercise 2.** Compute the TOTP counter $C$ (30-second step) at $t = 1{,}234{,}567{,}890$.

<details markdown="1">
<summary>Answer</summary>

$C = \lfloor 1{,}234{,}567{,}890 / 30 \rfloor = 41{,}152{,}263$. (RFC 6238 gives the 8-digit SHA-1 TOTP at this time as 89005924.)

</details>

**Exercise 3.** Why must a chip card's cryptogram include a random number generated by the terminal, not just the amount and the date?

<details markdown="1">
<summary>Answer</summary>

To prevent replay: otherwise a crook who records the cryptogram of one transaction could resend it for another transaction with the same amount on the same date. A fresh random number for each transaction makes old cryptograms useless.

</details>

**Exercise 4.** Match each property with a goal of Lesson 00.01: (a) the server signs the handshake transcript; (b) AEAD on TLS records; (c) comparing safety numbers in Signal.

<details markdown="1">
<summary>Answer</summary>

(a) server authentication; (b) confidentiality and integrity; (c) authentication of the other party's public key (against a man in the middle).

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- HTTPS = ephemeral key exchange + a signature authenticating the server + HKDF + AEAD; ephemeral keys give forward secrecy.
- Chip cards and phone wallets use a secret key inside the device to produce a per-transaction cryptogram; an OTP is an HMAC of a key and the time.
- Signal uses X3DH/PQXDH and the Double Ratchet for end-to-end encryption with forward secrecy and post-compromise security.

</div>

## References

- E. Rescorla. RFC 8446, *The Transport Layer Security (TLS) Protocol Version 1.3*, 2018.
- D. M'Raihi et al. RFC 4226, *HOTP: An HMAC-Based One-Time Password Algorithm*, 2005; RFC 6238, *TOTP: Time-Based One-Time Password Algorithm*, 2011.
- T. Perrin, M. Marlinspike. *The Double Ratchet Algorithm* and *The X3DH Key Agreement Protocol*, Signal specifications, 2016; E. Kret, R. Schmidt. *The PQXDH Key Agreement Protocol*, 2023.
- EMVCo. *EMV Integrated Circuit Card Specifications for Payment Systems*, Book 2: Security and Key Management.
- C. Paar, J. Pelzl. *Understanding Cryptography*, Springer, 2010, Chapter 13.
