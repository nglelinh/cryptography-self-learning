---
layout: post
title: "WebAuthn, FIDO2, and Passkeys: Passwordless Authentication"
chapter: '13'
order: 7
lang: en
categories:
- chapter13
excerpt: "How WebAuthn and Passkeys defeat real-time AiTM phishing via browser-enforced origin binding, per-domain public keys, and local biometric unlocking."
---

<div class="textbook-objectives" markdown="1">

**Learning Objectives.** After this lesson, you will be able to:

- explain why passwords and 6-digit OTPs fail against real-time **AiTM phishing**;
- trace WebAuthn **Registration** and **Authentication** (`rpId`, `challenge`, `origin`);
- compare **device-bound** vs. **synced Passkeys**.

</div>

## Opening Problem

Even 2FA OTP codes fall to real-time Adversary-in-the-Middle (AiTM) phishing proxies. **WebAuthn / Passkeys** eliminate phishing mathematically through browser-enforced **origin binding** and per-domain public-key signatures.

**Question:** How does a WebAuthn signature fail automatically on a lookalike phishing domain?

## Intuition and Exploration

Every site receives a distinct ECDSA/Ed25519 keypair scoped to its `rpId`. During login, the browser itself injects the true `origin` into `clientDataJSON`; the authenticator refuses to sign with keys from any other origin, and biometrics stay strictly local inside the hardware enclave.

## Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">

**Definition 1 (WebAuthn Assertion).** Authenticator signs `authenticatorData (SHA256(rpId), UP/UV flags, signCount) || SHA256(clientDataJSON (challenge, origin))`. Server validates `origin`, `challenge`, and signature under stored `pk`.

</div>

## Worked Examples and Computation

<div class="textbook-example" markdown="1">

**Example 1.** On lookalike `https://my-bank.co`, the browser populates `origin = "https://my-bank.co"` and finds no key matching `rpId = "mybank.com"`, stopping phishing silently.

</div>

## Applications

WebAuthn/Passkeys are supported across major OSes and identity providers, with **device-bound** hardware keys (YubiKey) for high-security admins and **synced Passkeys** (iCloud / Google Password Manager) for everyday users.

## Exercises and Extensions

### Tier 1: Computational

Contrast `UP=1, UV=0` vs. `UP=1, UV=1` in WebAuthn `authenticatorData`.

<details markdown="1">
<summary>Answer</summary>

`UP=1, UV=0` confirms physical touch (user presence); `UP=1, UV=1` confirms local PIN/biometric identity check (user verification, required for passwordless passkeys).

</details>

### Tier 2: Conceptual

Does Face ID / fingerprint data ever leave your device during WebAuthn login?

<details markdown="1">
<summary>Answer</summary>

No—biometrics only unlock the local hardware authenticator to produce a digital signature.

</details>

### Tier 3: Analytical & Proofs

Why is a leaked database of WebAuthn public keys vastly safer than a leaked database of password hashes?

<details markdown="1">
<summary>Answer</summary>

Password hashes can be cracked offline; WebAuthn public keys cannot be inverted due to ECDLP hardness.

</details>

### Tier 4: Comparative & Critical Thinking

Compare trade-offs between device-bound hardware keys and cloud-synced Passkeys.

<details markdown="1">
<summary>Answer</summary>

Device-bound keys survive cloud account compromises but require physical backup keys; synced Passkeys trade that isolation for seamless cross-device recovery.

</details>

### Tier 5: Exploratory

Read about **DBSC (Device Bound Session Credentials)** protecting post-login session cookies using TPMs.

**Additional Practice.** Inspect `clientDataJSON` on `webauthn.io`.

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- WebAuthn binds unique public keys to `rpId` and signs browser-stamped `origin` data.
- AiTM phishing fails automatically because credentials never cross origins.

</div>

## References

- W3C WebAuthn Level 2/3 & FIDO2 CTAP2.
