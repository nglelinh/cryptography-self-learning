---
layout: post
title: "Modern Applications: Git, Certificate Transparency, Password Storage, and Signal HKDF"
chapter: '07'
order: 9
lang: en
categories:
- chapter07
excerpt: "How cryptographic hashes, Merkle trees, Argon2id, and HKDF power Git object storage, Certificate Transparency logs, password backends, and Signal's Double Ratchet."
---

<div class="textbook-objectives" markdown="1">

**Learning Objectives.** After this lesson, you will be able to:

- explain content-addressed storage in Git and why Git introduced SHA-256 object formats;
- describe how Certificate Transparency (CT) combines append-only Merkle logs and SCTs to catch rogue CA certificates;
- trace how Signal's Double Ratchet **KDF chain** (using HKDF) delivers both forward secrecy and post-compromise recovery.

</div>

## Opening Problem

Every developer tool and messaging app relies on Chapter 07's four pillars: **Git** addresses every source file by hash; **browsers** query Merkle logs to catch rogue TLS certificates; **auth servers** lock passwords with Argon2id; and **Signal** ratchets HKDF keys after every single message.

**Question:** How do cryptographic hashes, Merkle trees, Argon2id, and HKDF fit together inside these four production systems?

## Intuition and Exploration

### Git and Content-Addressed Storage

In Git, every `blob`, `tree`, and `commit` is addressed by the hash of its type header plus payload (`"commit 215\x00..."`), forming a Merkle DAG. Knowing the latest commit hash authenticates the entire repository history! Following SHAttered (2017), Git added collision detection and native **SHA-256** repositories (`git init --object-format=sha256`).

### Certificate Transparency (CT)

Historically, a compromised CA could silently issue a valid certificate for `google.com` without the domain owner noticing. **Certificate Transparency** mandates logging every public HTTPS certificate into append-only Merkle trees: browsers require **SCTs (Signed Certificate Timestamps)** backed by Merkle inclusion proofs, exposing misissued certificates immediately.

## Formal Definitions and Main Results

<div class="textbook-statement" markdown="1">
**HKDF Ratchet Chain in Signal's Double Ratchet.**
On every message, Signal advances its symmetric **Chain Key** $CK_i$ via HKDF:

$$
(CK_{i+1},\, MK_i) = \mathrm{HKDF}(CK_i,\, \text{constant})
$$

using $MK_i$ for a single message and **erasing it immediately**, while overwriting $CK_i$ with $CK_{i+1}$. Because HKDF is one-way, stealing $CK_{10}$ never reveals past keys $MK_0, \dots, MK_9$ (forward secrecy), and the next Diffie–Hellman step (Root Ratchet) injects fresh entropy for **post-compromise security**!
</div>

## Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (How Git Hashes a Blob).** For a 6-byte file containing `"hello\n"`, Git prepends the domain-separating header `b"blob 6\x00hello\n"`:

$$
\mathrm{SHA1}(\text{"blob 6\textbackslash x00hello\textbackslash n"}) = \text{ce013625030ba8dba906f756967f9e9ca394464a} .
$$

With `--object-format=sha256`, Git hashes the identical header-prefixed byte string using SHA-256.
</div>

## Applications

- **Production Auth Stacks:** Combine `Argon2id` (password storage) + `AES-GCM`/`HMAC-SHA256` (session tokens) + `HKDF` (deriving per-purpose API and E2EE keys).
- **Software Supply Chain (Sigstore / Rekor):** Applies Certificate Transparency's append-only Merkle log architecture to record signatures on npm, PyPI, and container artifacts transparently.

## Exercises and Extensions

### Tier 1: Computational

**Exercise 1.** In a repository initialized with `git init --object-format=sha256`, how many hexadecimal characters long is each commit ID, compared to 40 hex characters in SHA-1 Git?

<details markdown="1">
<summary>Solution</summary>

SHA-256 is $256$ bits $= 32$ bytes $= 64$ hex characters ($1.6\times$ longer than SHA-1's 40 hex characters).

</details>

### Tier 2: Conceptual

**Exercise 2.** Why does Git's `"blob <size>\x00"` vs. `"commit <size>\x00"` header serve the exact same security purpose as `0x00`/`0x01` prefixes in standard Merkle trees?

<details markdown="1">
<summary>Solution</summary>

It provides **domain separation**, ensuring a raw file (`blob`) crafted to mimic commit syntax can never hash to the same object ID as an authentic `commit` object.

</details>

### Tier 3: Analytical & Proofs

**Exercise 3.** In Signal's KDF chain ($CK_{i+1}, MK_i = \mathrm{HKDF}(CK_i, \text{const})$), suppose malware steals Alice's $CK_{50}$ at step $50$. Why can the attacker not decrypt message $49$ ($MK_{49}$), yet *can* decrypt message $51$ until a fresh Diffie–Hellman ratchet step occurs?

<details markdown="1">
<summary>Solution</summary>

Because $\mathrm{HKDF}$ (built on HMAC-SHA256) is one-way, $CK_{50}$ cannot be inverted to recover $CK_{49}$ or $MK_{49}$ (forward secrecy). However, the attacker can evaluate $\mathrm{HKDF}(CK_{50}, \text{const})$ forward to derive $MK_{50}, CK_{51}, MK_{51}, \dots$ until a new Diffie–Hellman Root Ratchet mixes fresh secret entropy into the chain.

</details>

### Tier 4: Comparative & Critical Thinking

**Exercise 4.** Contrast **Git** (a static per-commit Merkle DAG) with **Certificate Transparency** (a continuously growing append-only Merkle log). Why does CT require $O(\log N_2)$ **Consistency Proofs** whereas Git inspects commit `parent` pointers directly?

<details markdown="1">
<summary>Solution</summary>

Git users clone commit history locally and verify `parent` links directly. CT logs hold billions of certificates that clients cannot download; monitors hold an earlier root `root_1` of size $N_1$ and request an $O(\log N_2)$ Consistency Proof verifying that `root_2` strictly *appends* entries without altering or deleting past certificates.

</details>

### Tier 5: Exploratory

**Exercise 5.** Explore **Sigstore / Rekor** (used by npm, PyPI, and Kubernetes) and see how it combines ephemeral code-signing certificates (Fulcio), OIDC identity, and an append-only Merkle transparency log (Rekor).

**Additional Practice.**

**Exercise 6.** Compute Git's SHA-256 object ID for `"hello\n"` in Python via `hashlib.sha256(b"blob 6\x00hello\n").hexdigest()`.

<details markdown="1">
<summary>Solution</summary>

The resulting hex digest is the exact SHA-256 Git object ID for a file containing `"hello\n"`.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- **Git** is a domain-separated content-addressed Merkle DAG transitioning from SHA-1 to SHA-256.
- **Certificate Transparency** uses append-only Merkle trees with inclusion and consistency proofs to audit public HTTPS certificates.
- **Signal's Double Ratchet** advances an **HKDF** chain on every message for forward secrecy and pairs with Diffie–Hellman ratchets for post-compromise recovery.

</div>

## References

- M. Marlinspike, T. Perrin. *The Double Ratchet Algorithm*, Signal Specifications, 2016.
- B. Laurie, A. Langley, E. Kasper. RFC 6962 / RFC 9162, *Certificate Transparency*.
- Git Documentation: *Git Internals — Git Objects & Object Format Transition (SHA-256)*.
