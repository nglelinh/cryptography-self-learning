---
layout: post
title: "Keystream Reuse (Two-Time Pad) and Attacks"
chapter: '04'
order: 5
lang: en
categories:
- chapter04
excerpt: "Reusing a (key, nonce) pair in any stream cipher — even ChaCha20 — cancels the keystream upon XORing two ciphertexts, enabling crib-dragging attacks and breaking Poly1305 authentication."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson, you will be able to:

- explain why reusing $(K, N)$ in any synchronous stream cipher (including ChaCha20 or AES-CTR) reduces to a two-time pad $c_1 \oplus c_2 = m_1 \oplus m_2$;
- perform **crib dragging** in Python to separate two plaintexts from $c_1 \oplus c_2$;
- identify four common engineering causes of nonce reuse (counter resets, VM snapshots, short random nonces, bidirectional key reuse);
- apply standard defenses: separate directional keys, extended nonces (XChaCha20), misuse-resistant AEAD (AES-GCM-SIV), and key rotation.

</div>

## Opening Problem

ChaCha20 runs 20 heavily mixed rounds with no known practical cryptanalytic break. Yet a single implementation mistake — hardcoding `nonce = 0` or resetting a counter to 0 after a server reboot — can shatter confidentiality in milliseconds.

**Question:** If two distinct messages $m_1$ and $m_2$ are encrypted under **ChaCha20** with the same key $K$ and the same nonce $N$, does ChaCha20's 256-bit security preserve any confidentiality at all?

## Intuition and Exploration

The answer is **none**. Whether the keystream $z = \mathsf{KS}(K, N)$ comes from ChaCha20, AES-CTR, or a truly random one-time pad, XORing the two ciphertexts cancels $z$ completely:

$$c_1 \oplus c_2 = (m_1 \oplus z) \oplus (m_2 \oplus z) = m_1 \oplus m_2.$$

From $d = c_1 \oplus c_2$, an attacker needs neither $K$ nor $N$. Guessing a common word $w$ (a **crib**, such as `" the "`, `"HTTP/1.1"`, or `"meeting"`) and sliding $w$ across each offset $p$ yields $d[p..p+\lvert w \rvert - 1] \oplus w$. Whenever $w$ lands on its true position in one message, readable text from the other message pops out immediately, letting the attacker expand outward until both plaintexts are recovered.

## Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">
**Definition 1 (Crib Dragging).** Given two ciphertexts $c_1 = m_1 \oplus z$ and $c_2 = m_2 \oplus z$ sharing keystream $z$, set $d = c_1 \oplus c_2 = m_1 \oplus m_2$. For a guessed substring (crib) $w$ of length $r$, **crib dragging** evaluates for every offset $0 \le p \le \lvert d \rvert - r$:

$$u_p = d[p..p + r - 1] \oplus w.$$

Whenever $m_2[p..p + r - 1] = w$, we obtain $u_p = m_1[p..p + r - 1]$ (and vice versa).
</div>

<div class="textbook-theorem" markdown="1">
**Proposition 1 (Total Failure of Confidentiality and Integrity Under Nonce Reuse).** In a nonce-based stream cipher:

1. **Confidentiality collapses:** if one plaintext $m_1$ is known (KPA), the keystream is immediately exposed as $z = c_1 \oplus m_1$, decrypting every other $c_2$ under $(K, N)$ via $m_2 = c_2 \oplus c_1 \oplus m_1$.
2. **Integrity collapses (with Poly1305 / GHASH):** in ChaCha20-Poly1305 or AES-GCM, nonce reuse also reveals the one-time authenticator key (via polynomial equations over a finite field, Chapter 06), allowing **arbitrary tag forgeries** thereafter.
</div>

<div class="textbook-statement" markdown="1">
**Golden rule of nonces.** Never reuse a $(K, N)$ pair in any stream cipher or counter mode. In bidirectional protocols (Client $\leftrightarrow$ Server), derive **distinct keys** for each direction (as in TLS 1.3 and WireGuard), or partition the nonce space (e.g., even vs. odd) so the two sides can never collide.
</div>

## Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (Crib dragging two ChaCha20 ciphertexts with a reused nonce — verified in lab).** Suppose two messages are encrypted with ChaCha20 using the same key `00..1f`, `counter = 1`, and `nonce = 000000000000004a00000000`:

- $m_1 = \texttt{"Attack at dawn near the bridge!"}$
- $m_2 = \texttt{"Secret meeting at nine tonight."}$

An eavesdropper sees only $c_1, c_2$. Running `crib_drag(c1, c2, b"meeting")` from `labs/chapter04/lab04_chacha20.py` produces the readable ASCII string `b"at dawn"` at offset `pos = 7`. Expanding leftward and rightward recovers both messages completely.
</div>

~~~python
from lab04_chacha20 import chacha20_encrypt, crib_drag

key = bytes(range(32))
nonce = bytes.fromhex("000000000000004a00000000")
c1 = chacha20_encrypt(key, 1, nonce, b"Attack at dawn near the bridge!")
c2 = chacha20_encrypt(key, 1, nonce, b"Secret meeting at nine tonight.")

hits = dict(crib_drag(c1, c2, b"meeting"))
assert hits[7] == b"at dawn"
~~~

## Applications

Four recurring engineering mistakes cause nonce reuse in production:

- **Counter reset on reboot:** keeping a counter in RAM alongside a persistent key on disk resets the counter to 0 after a crash.
- **VM snapshots and clones:** two restored copies continue generating identical nonces under the same session key.
- **Short random nonces:** random 64-bit or 96-bit nonces hit birthday collisions at high volume (past $2^{32}$ messages for 96-bit nonces). For stateless random nonces, prefer **XChaCha20** (192-bit nonce) or **AES-GCM-SIV** (RFC 8452, nonce-misuse-resistant).
- **Sharing one key for both traffic directions** with counters starting at 0.

## Exercises and Extensions

### Tier 1: Computational

**Exercise 1.** Given $c_1 = \texttt{12 34 56}$, $c_2 = \texttt{78 9a bc}$ under the same keystream, and $m_1 = \texttt{41 42 43}$ (`"ABC"`), compute $m_2$ in hex.

<details markdown="1">
<summary>Answer</summary>

$d = c_1 \oplus c_2 = \texttt{6a ae ea}$. Therefore $m_2 = d \oplus m_1 = (\texttt{6a}\oplus\texttt{41}, \texttt{ae}\oplus\texttt{42}, \texttt{ea}\oplus\texttt{43}) = \texttt{2b ec a9}$.

</details>

### Tier 2: Conceptual

**Exercise 2.** Why does upgrading from RC4 to ChaCha20 **not** protect against nonce reuse?

<details markdown="1">
<summary>Answer</summary>

Every synchronous stream cipher computes $c = m \oplus \mathsf{KS}(K, N)$. Repeating $(K, N)$ produces the identical keystream, so $c_1 \oplus c_2 = m_1 \oplus m_2$ regardless of how strong $\mathsf{KS}$ is.

</details>

### Tier 3: Analytical & Proofs

**Exercise 3.** A system chooses 96-bit nonces uniformly at random under a static key $K$. Using the birthday approximation $p \approx \frac{q^2}{2 \cdot 2^{96}}$, find the message limit $q$ keeping collision probability below $2^{-32}$.

<details markdown="1">
<summary>Answer</summary>

$\frac{q^2}{2^{97}} \le 2^{-32} \iff q^2 \le 2^{65} \iff q \le 2^{32.5} \approx 6 \times 10^9$ messages (hence NIST's practical cap of $q \le 2^{32}$ for random 96-bit nonces).

</details>

### Tier 4: Comparative & Critical Thinking

**Exercise 4.** A team proposes: "Instead of storing a nonce counter on disk, let's set `nonce = SHA-256(key || plaintext)`!" Identify one security benefit and one IND-CPA limitation of this approach.

<details markdown="1">
<summary>Answer</summary>

Benefit: distinct plaintexts almost always produce distinct nonces, preventing two-time pad failures (the idea behind SIV — Synthetic IV). Limitation: encryption becomes **deterministic**, so identical plaintexts yield identical ciphertexts, leaking message equality (breaking IND-CPA).

</details>

### Tier 5: Exploratory

**Exercise 5.** Study the World War II **Venona project** (breaking reused one-time pads) and compare it with the 2017 **KRACK** (Key Reinstallation Attack) nonce-reuse vulnerability in Wi-Fi WPA2.

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- Reusing $(K, N)$ in any stream cipher yields $c_1 \oplus c_2 = m_1 \oplus m_2$, enabling crib dragging and breaking Poly1305/GCM authentication.
- Prevent nonce reuse with persistent counters and directional keys, or adopt 192-bit nonces (XChaCha20) and nonce-misuse-resistant modes (AES-GCM-SIV).

</div>

## References

- J. Katz, Y. Lindell. *Introduction to Modern Cryptography*, 3rd ed., CRC Press, 2020, Chapter 3.
- M. Vanhoef, F. Piessens. "Key Reinstallation Attacks: Forcing Nonce Reuse in WPA2". *ACM CCS 2017*.
- S. Gueron, A. Langley, Y. Lindell. RFC 8452, *AES-GCM-SIV: Nonce Misuse-Resistant Authenticated Encryption*, 2019.
