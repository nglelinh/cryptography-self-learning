---
layout: post
title: "Modern Applications: TLS 1.3, XTS Disk Encryption, and AES-GCM-SIV"
chapter: '06'
order: 9
lang: en
categories:
- chapter06
excerpt: "How TLS 1.3 constructs implicit nonces, why full-disk encryption uses XTS-AES without tag expansion, and how AES-GCM-SIV achieves nonce misuse-resistance."
---

<div class="textbook-objectives" markdown="1">

**Learning Objectives.** After this lesson, you will be able to:

- explain how TLS 1.3 derives per-record nonces (`iv ^ seq`) without transmitting them on the wire;
- explain the zero-expansion constraint of full-disk encryption (BitLocker, FileVault, LUKS) and the tweak mechanism of **XTS-AES**;
- describe the two-pass design of **AES-GCM-SIV (RFC 8452)** that neutralizes accidental nonce reuse.

</div>

## Opening Problem

Standard AEAD (AES-GCM) expects a secret key, a strictly unique nonce, and 16 extra bytes per message to store the authentication tag $T$. Two major real-world environments violate these assumptions:
1. **Full-Disk Encryption:** every 512- or 4096-byte disk sector must stay the exact same size on disk—zero room for a 12-byte IV or 16-byte tag!
2. **Distributed / stateless services:** what if two servers accidentally pick the same AES-GCM nonce?

**Question:** How do TLS 1.3, full-disk encryption (XTS-AES), and **AES-GCM-SIV** adapt symmetric modes to these constraints?

## Intuition and Exploration

- **In TLS 1.3:** peers never send a 12-byte nonce per record; instead, both derive a secret 12-byte `iv` from the handshake and compute record $\text{seq}$'s nonce as $N = \text{iv} \oplus \langle \text{seq} \rangle_{96}$. Strict sequence numbers guarantee $N$ **never repeats** within a session!
- **In Disk Encryption (XTS-AES):** without space for random IVs or tags, the **sector index $i$** acts as a deterministic *tweak* so identical data in different sectors encrypts differently while preserving the exact 512/4096-byte size.
- **In AES-GCM-SIV:** instead of feeding a raw nonce straight into CTR, a first pass with **POLYVAL** derives a **synthetic IV/tag $S$ depending on $(N, M, A)$**. If $(N, M, A)$ repeats, the ciphertext repeats, revealing *only equality of plaintexts*—never $M_1 \oplus M_2$ or any authentication key!

## Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">
**Definition 1 (XTS-AES Mode — IEEE 1619).** Using two independent keys $(K_1, K_2)$:
1. Compute the initial sector tweak from sector index $i$: $T_0 = E_{K_2}(i)$.
2. For block $j = 0, 1, \dots$ inside the sector, set $T_j = T_0 \cdot \alpha^j$ in $\mathrm{GF}(2^{128})$ (where $\alpha = x$).
3. Encrypt block $j$ as:

$$
C_j = E_{K_1}(P_j \oplus T_j) \oplus T_j .
$$
</div>

<div class="textbook-statement" markdown="1">
**Limitations of XTS-AES.** XTS-AES provides no integrity tag (no room for expansion) and is deterministic per sector: an attacker taking disk snapshots at times $t_1$ and $t_2$ learns which sectors changed. XTS is strictly for **fixed-size data-at-rest storage**, never a substitute for network AEAD!
</div>

<div class="textbook-definition" markdown="1">
**Definition 2 (AES-GCM-SIV — RFC 8452).** A **nonce misuse-resistant** AEAD:
- Pass 1: Derive per-nonce keys $(K_{\mathrm{auth}}, K_{\mathrm{enc}})$ from $(K, N)$, and compute synthetic tag/IV $S = E_{K_{\mathrm{enc}}}(\mathrm{POLYVAL}_{K_{\mathrm{auth}}}(A, M) \oplus N)$.
- Pass 2: Encrypt $M$ with AES-CTR initialized from $S$ (with MSB set to 1).
The output $(C, S)$ achieves standard AEAD security for unique $N$ and **leaks only $(M, A)$ equality** even if $N$ repeats!
</div>

## Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (TLS 1.3 Implicit Nonce).** Suppose `client_write_iv` from HKDF is `0x00112233445566778899aabb`. On record $\text{seq} = 5$, neither side transmits an IV; both compute:

$$
N_5 = \text{0x00112233445566778899aabb} \oplus \text{0x000000000000000000000005} = \text{0x00112233445566778899aabe} .
$$

XORing with the 64-bit sequence counter guarantees uniqueness and saves 12 bytes per packet.
</div>

## Applications

- **BitLocker (Windows), FileVault 2 (macOS), dm-crypt/LUKS (Linux):** All default to **XTS-AES-128** or **XTS-AES-256** for full-disk encryption.
- **Cloud Storage & Stateless Services:** **AES-GCM-SIV** is deployed in libraries like Google Tink to protect long-lived secrets where distributed servers share keys without global nonce coordination.

## Exercises and Extensions

### Tier 1: Computational

**Exercise 1.** When a disk volume uses `XTS-AES-256` (two independent keys $K_1, K_2$), how many total key bits are stored in memory? (Why do some tools label this `aes-xts-plain64` with 512-bit key size?)

<details markdown="1">
<summary>Solution</summary>

Each AES-256 key is $256$ bits, so $(K_1, K_2)$ totals $256 + 256 = 512$ bits (though effective brute-force security remains ~256 bits, not 512).

</details>

### Tier 2: Conceptual

**Exercise 2.** Why must **AES-GCM-SIV** read the entire plaintext $M$ in **two passes**, whereas **AES-GCM** operates in a single streaming pass?

<details markdown="1">
<summary>Solution</summary>

To resist nonce reuse, AES-GCM-SIV must hash all of $(A, M)$ in Pass 1 to derive the synthetic tag $S$, which then serves as the CTR IV in Pass 2. It therefore cannot stream ciphertext before seeing the end of $M$, trading single-pass streaming for safety against nonce reuse.

</details>

### Tier 3: Analytical & Proofs

**Exercise 3.** Suppose an attacker with offline disk access overwrites block $j$ of sector $i$ in an XTS-AES volume with an older ciphertext snapshot from before a password change. Explain why XTS-AES cannot detect this rollback/tampering.

<details markdown="1">
<summary>Solution</summary>

Because XTS-AES stores no per-sector MAC tag, any 16-byte block decrypts to some 16-byte plaintext without raising $\bot$. Replacing a sector with an older snapshot (rollback attack) succeeds silently at the encryption layer.

</details>

### Tier 4: Comparative & Critical Thinking

**Exercise 4.** Compare `AES-GCM` (TLS 1.3), `XTS-AES` (disk encryption), and `AES-GCM-SIV` (distributed storage) across: (a) ciphertext expansion; (b) integrity protection; (c) consequence of nonce/sector reuse.

<details markdown="1">
<summary>Solution</summary>

(a) `XTS-AES`: $0$ bytes; `AES-GCM` & `AES-GCM-SIV`: $+16$-byte tag (plus nonce if sent). (b) `AES-GCM` & `AES-GCM-SIV` provide INT-CTXT integrity; `XTS-AES` does not. (c) Nonce reuse in `AES-GCM` leaks $M_1 \oplus M_2$ and $H$; in `AES-GCM-SIV` leaks only plaintext equality; in `XTS-AES` on the same sector leaks which sectors changed across disk snapshots.

</details>

### Tier 5: Exploratory

**Exercise 5.** Look up **key rotation** in TLS 1.3 (`KeyUpdate` messages) and the $2^{24.5}$-record limit for `TLS_AES_128_GCM_SHA256` derived from Luykx–Paterson's multi-user security bounds.

**Additional Practice.**

**Exercise 6.** Explain why a live video-streaming service prefers single-pass `AES-GCM`, whereas a distributed key-wrapping service prefers `AES-GCM-SIV`.

<details markdown="1">
<summary>Solution</summary>

Live streaming needs single-pass encryption as chunks arrive and easily uses a sequential counter for unique nonces (`AES-GCM`). Short key-wrapping records fit easily in memory for two passes while eliminating catastrophic nonce-reuse risk across uncoordinated servers (`AES-GCM-SIV`).

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- TLS 1.3 derives implicit nonces via `iv ^ seq`, guaranteeing uniqueness with zero per-packet IV overhead.
- Full-disk encryption uses **XTS-AES** (tweaked by sector index) to avoid ciphertext expansion, trading off integrity tags.
- **AES-GCM-SIV** uses two passes (POLYVAL + CTR) to prevent catastrophic failures when nonces are accidentally reused.

</div>

## References

- IEEE Std 1619-2018 / NIST SP 800-38E. *The XTS-AES Mode for Confidentiality on Storage Devices*, 2010.
- S. Gueron, A. Langley, Y. Lindell. RFC 8452, *AES-GCM-SIV: Nonce Misuse-Resistant Authenticated Encryption*, 2019.
- E. Rescorla. RFC 8446, *The Transport Layer Security (TLS) Protocol Version 1.3*, 2018.
