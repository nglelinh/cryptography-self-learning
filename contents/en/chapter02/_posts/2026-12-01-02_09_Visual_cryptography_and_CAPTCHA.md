---
layout: post
title: "Modern Applications: Visual Cryptography and CAPTCHA Design"
chapter: '02'
order: 9
lang: en
categories:
- chapter02
excerpt: "2-out-of-2 XOR visual cryptography is a two-dimensional one-time pad; this lesson analyzes per-share perfect secrecy, statistical limits when both shares reach the client, and the principles of modern CAPTCHA design."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson, you will be able to:

- formulate 2-out-of-2 XOR visual cryptography as a two-dimensional one-time pad and prove that each individual share achieves perfect secrecy;
- explain why spatial pixel correlation exposes the alignment shift when both shares are sent to the client, without requiring semantic understanding;
- state the three foundational concepts of the CAPTCHA problem: cognitive asymmetry, AI-hard problems, and economic asymmetry;
- describe the four design pillars and three-tier defense-in-depth architecture (risk scoring, adaptive challenges, server-side zero-trust verification, and proof of work) for modern CAPTCHA systems.

</div>

In Lesson 02.03, we saw that the one-time pad (OTP) achieves perfect secrecy by XORing a message with a uniform random key. Extending that idea to two-dimensional binary images yields **visual cryptography** — a mathematically elegant construction that has also been explored in user verification and **CAPTCHA** challenges. This lesson examines both sides: the information-theoretic foundation of visual cryptography, its practical limits when deployed on the web, and how to design a resilient CAPTCHA system.

## Opening Problem

2-out-of-2 visual cryptography feels like a two-dimensional miracle of the One-Time Pad: each share alone is pure black-and-white noise, yet overlapping both shares reveals the hidden image directly to the human eye. When deployed inside a browser as a drag-and-drop CAPTCHA, however, does it stay unbreakable against automated bots?

**Question:** How does visual cryptography inherit the One-Time Pad's perfect secrecy, why does it collapse when both shares are delivered to the client, and which cryptographic and economic pillars must modern CAPTCHA systems combine to stop bots sustainably?

## Intuition and Exploration

Just like the One-Time Pad, visual cryptography's secrecy holds only while an observer sees **at most one** share. Once a browser receives both $S_1$ and $S_2$ for the user to align, a bot simply sweeps offsets $(\Delta x, \Delta y)$ and scores spatial correlation of $S_1 \oplus \mathrm{shift}(S_2)$ to snap onto the exact offset in milliseconds. Durable anti-bot defense shifts from hiding pixels to **cognitive asymmetry, Proof of Work (PoW), and zero-trust server verification**.

## Formal Definitions and Main Results

### 2-out-of-2 Visual Cryptography: A Two-Dimensional One-Time Pad

In 1994, Moni Naor and Adi Shamir introduced **visual cryptography**: splitting a secret image into multiple shares that each look like uniform random noise, so that no single share reveals anything, yet stacking them in alignment lets the human eye read the secret immediately.

The simplest binary-image variant applies pixel-wise XOR directly, forming a one-time pad on an $H \times W$ bit grid.

<div class="textbook-definition" markdown="1">
**Definition 1 (2-out-of-2 XOR Visual Cryptography).** Given a secret binary image $M \in \{0, 1\}^{H \times W}$, the 2-out-of-2 secret sharing scheme works as follows:

- Sample the first share $S_1$ uniformly at random from $\{0, 1\}^{H \times W}$ (each pixel independently $0$ or $1$ with probability $1/2$).
- Compute the second share $S_2 = S_1 \oplus M$ pixel-wise.
- Reconstruct the secret image by overlaying $M = S_1 \oplus S_2$.
</div>

<div class="textbook-theorem" markdown="1">
**Proposition 1 (Perfect Secrecy of Each Share).** In 2-out-of-2 XOR visual cryptography, for every secret image $M \in \{0, 1\}^{H \times W}$, each individual share $S_1$ or $S_2$ is uniformly distributed over $\{0, 1\}^{H \times W}$ and independent of $M$. Knowing only $S_1$ or only $S_2$ reveals zero information about $M$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** By construction, $S_1$ is uniform on $\{0, 1\}^{H \times W}$ and independent of $M$. For $S_2$, fix any secret image $M$ and any $y \in \{0, 1\}^{H \times W}$. We have $S_2 = y$ if and only if $S_1 = y \oplus M$, a unique element of $\{0, 1\}^{H \times W}$. Since $S_1$ is uniform,

$\Pr[S_2 = y \mid M] = \Pr[S_1 = y \oplus M] = 2^{-HW},$

which does not depend on $M$. By Lesson 02.02 and Theorem 1 of Lesson 02.03, both $S_1$ and $S_2$ individually achieve perfect secrecy.
</div>

### The CAPTCHA Problem and Core Concepts

**CAPTCHA** (*Completely Automated Public Turing test to tell Computers and Humans Apart*) was formalized by Luis von Ahn, Manuel Blum, Nicholas Hopper, and John Langford in 2003. Unlike the classical Turing test (where a machine tries to convince a human judge that it is human), a CAPTCHA is a **Reverse Turing Test**: **the server acts as the judge** to separate human users from automated bots.

<div class="textbook-definition" markdown="1">
**Definition 2 (Three Foundational Concepts of CAPTCHA).** An effective CAPTCHA rests on three properties:

1. **Cognitive Asymmetry:** the challenge is fast and easy for humans (typically $2\text{--}5$ seconds, high pass rate) yet difficult for automated software.
2. **AI-Hard Problem:** solving the challenge reliably requires solving a hard open problem in visual perception, semantics, or reasoning.
3. **Economic Asymmetry:** the bot's cost to solve the challenge (GPU compute, latency, bandwidth, or human-solving farms) exceeds the economic benefit gained from spam or abuse: $C_{\text{bot}} > B_{\text{bot}}$.
</div>

As deep learning advanced, CAPTCHAs evolved through four generations:

1. **Generation 1 (2000s) — Distorted Text:** noisy, warped characters; eventually surpassed by convolutional neural networks (CNNs) and OCR models outperforming humans.
2. **Generation 2 (2010s) — Image Selection and Sliders:** object recognition or jigsaw alignment; narrowed by modern vision models and template matching.
3. **Generation 3 (2018+) — Invisible Behavioral Scoring:** risk scoring from device, network, mouse trajectory, and interaction cadence, surfacing interactive puzzles only for suspicious traffic.
4. **Generation 4 (Present) — Proof of Work and Privacy Pass:** cryptographic proof-of-work barriers combined with anonymous attestation tokens (such as RFC 9576) to minimize user friction while preserving privacy.

## Worked Examples and Computation

### Practical Limits When Both Shares Reach the Client

Proposition 1 only holds when an adversary sees **one** share. In interactive visual challenges (for example, asking a user to drag share $S_2$ over share $S_1$ until the hidden image $M$ appears), the browser must receive **both** $S_1$ and $S_2$. Once both ciphertext and key reside on the client, perfect secrecy no longer applies; security reduces to searching over the alignment space $(\Delta x, \Delta y)$.

Real secret images $M$ (letters, shapes, icons) exhibit high **spatial smoothness**: adjacent pixels usually share the same color. By contrast, at any misaligned offset $(\Delta x, \Delta y) \neq (0, 0)$, pixel $S_1(r, c)$ is XORed with $S_2(r - \Delta y, c - \Delta x)$, which uses an independent key bit, producing uniform noise where roughly $0.5$ of adjacent pixel pairs match.

<div class="textbook-example" markdown="1">
**Example 1 (toy experiment on an $8 \times 8$ grid).** Consider an $8 \times 8$ binary image $M$ containing a solid $4 \times 4$ square in the center. An $8 \times 8$ grid has $8 \cdot 7 + 7 \cdot 8 = 112$ adjacent pixel pairs (horizontal and vertical). Sampling $S_1$ with seed 42 and setting $S_2 = S_1 \oplus M$ gives:

| Image / Horizontal shift $$\Delta x$$ | Matching adjacent pairs | Smoothness ratio |
|---|---|---|
| Single share $$S_1$$ | 59 / 112 | 0.527 |
| Single share $$S_2$$ | 67 / 112 | 0.598 |
| Misaligned overlay $$\Delta x = 1$$ | 62 / 112 | 0.554 |
| Misaligned overlay $$\Delta x = 2$$ | 58 / 112 | 0.518 |
| Misaligned overlay $$\Delta x = 3$$ | 54 / 112 | 0.482 |
| Aligned overlay $$\Delta x = 0$$ | 96 / 112 | 0.857 |

Smoothness spikes from the noise baseline ($\approx 0.5$) to $0.857$ at the exact alignment $\Delta x = 0$. A simple statistical scan can locate this peak without any semantic image understanding.
</div>

~~~python
import random

M = [[1 if 2 <= r < 6 and 2 <= c < 6 else 0 for c in range(8)] for r in range(8)]
rng = random.Random(42)
S1 = [[rng.randint(0, 1) for _ in range(8)] for _ in range(8)]
S2 = [[S1[r][c] ^ M[r][c] for c in range(8)] for r in range(8)]

def smoothness(grid):
    same, total = 0, 0
    H, W = len(grid), len(grid[0])
    for r in range(H):
        for c in range(W):
            if c + 1 < W:
                total += 1
                same += (grid[r][c] == grid[r][c + 1])
            if r + 1 < H:
                total += 1
                same += (grid[r][c] == grid[r + 1][c])
    return same, total, same / total

assert [[S1[r][c] ^ S2[r][c] for c in range(8)] for r in range(8)] == M
for dx in (0, 1, 2, 3):
    shifted = [[S1[r][c] ^ S2[r][(c - dx) % 8] for c in range(8)] for r in range(8)]
    s, t, ratio = smoothness(shifted)
    print(f"dx={dx}: {s}/{t} ({ratio:.3f})")
~~~

<div class="textbook-statement" markdown="1">
**Security principle.** The perfect secrecy of an OTP or visual cryptography scheme only protects data when the key share is kept separate from the ciphertext share. When designing a protocol, always audit exactly what inputs an automated client already possesses.
</div>

{% include reel.html src="visual_cryptography_and_captcha.mp4" caption="2-out-of-2 XOR visual cryptography, per-share perfect secrecy, and statistical alignment analysis when both shares reach the client (Vietnamese audio)." %}

## Applications

### Proof of Work and Modern CAPTCHA Architecture

To enforce economic asymmetry even when vision models narrow the cognitive gap, many systems layer a cryptographic **Proof of Work (PoW)** built from hash functions (studied in detail in Chapter 07).

<div class="textbook-definition" markdown="1">
**Definition 3 (Hash-based Proof of Work).** The server sends a session-bound challenge $c$ and a difficulty parameter $d$ bits. The client must find a nonce $r$ such that

$\mathrm{SHA\text{-}256}(c \parallel r) < 2^{256 - d},$

meaning the first $d$ bits of the hash digest are all $0$.
</div>

For an ideal hash function, each trial succeeds with probability $2^{-d}$, requiring $2^d$ expected hashes on the client while the server verifies the answer in **1 hash evaluation**.

<div class="textbook-example" markdown="1">
**Example 2 (PoW difficulty scaling).**

| Difficulty $$d$$ (leading zero bits) | Expected hashes $$2^d$$ | Server verification cost |
|---|---|---|
| 16 | 65,536 | 1 hash |
| 20 | 1,048,576 | 1 hash |
| 24 | 16,777,216 | 1 hash |

Each extra bit doubles client work while keeping server verification constant. For a single legitimate user request, $d = 18\text{--}20$ takes a fraction of a second; for a bot attempting millions of parallel requests, CPU cost scales steeply.
</div>

<div class="textbook-statement" markdown="1">
**Modern CAPTCHA design rules.** A resilient CAPTCHA balances four pillars inside a three-tier defense-in-depth architecture:

- **Four pillars:** (1) *Semantic gap* (require scene understanding rather than raw pixel matching); (2) *High entropy* (generate challenges dynamically on the server with a large enough pool to defeat hash lookup tables); (3) *Resource barriers* (combine PoW with rate limiting); (4) *UX and accessibility* (low friction for humans, plus audio or accessible alternatives).
- **Three-tier architecture:** *Tier 1* computes a risk score from behavioral and network signals; *Tier 2* serves adaptive challenges (PoW + semantic puzzle) only to high-risk traffic; *Tier 3* performs zero-trust server-side verification (cryptographic signature check, single-use short-lived tokens, replay protection). **Never trust a self-reported pass flag from the browser.**
</div>

Four classic design pitfalls to avoid: (1) leaking answers or invertible client-side challenge data to the browser; (2) reusing a small image pool vulnerable to hash-table lookup; (3) ignoring behavioral signals and rate limits; and (4) cranking up distortion until legitimate humans fail.

{% include reel.html src="captcha_design_and_fundamentals.mp4" caption="The CAPTCHA problem: foundational concepts, four generations of evolution, four design pillars, and three-tier defense-in-depth architecture (Vietnamese audio)." %}

## Exercises and Extensions

### Tier 1: Computational

**Exercise 1.** Given a $2 \times 2$ binary image $M = \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix}$ and random key share $S_1 = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$, compute the second share $S_2 = M \oplus S_1$ and verify $S_1 \oplus S_2$.

<details markdown="1">
<summary>Solution</summary>

$S_2 = \begin{pmatrix} 1 \oplus 1 & 0 \oplus 1 \\ 0 \oplus 0 & 1 \oplus 1 \end{pmatrix} = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$. Verification: $S_1 \oplus S_2 = \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix} = M$.

</details>

### Tier 2: Conceptual

**Exercise 2.** In 2-out-of-2 XOR visual cryptography, why does inspecting $S_2 = M \oplus S_1$ alone reveal neither the shapes nor even the black-pixel density of $M$?

<details markdown="1">
<summary>Solution</summary>

Because every pixel of $S_1$ is an independent uniform bit in $\{0, 1\}$, each pixel $S_2(r, c) = M(r, c) \oplus S_1(r, c)$ is also independent and uniform in $\{0, 1\}$—an exact pixelwise One-Time Pad.

</details>

### Tier 3: Analytical & Proofs

**Exercise 3.** When both $S_1$ and horizontally shifted $S_2$ (offset $x^* \in [0, W-1]$) reach the client, a bot scans every $\Delta x \in [0, W-1]$ and counts matching adjacent pixels in the overlay $I_{\Delta x}$. Explain why $I_{x^*}$ produces a sharp statistical spike compared to every $\Delta x \ne x^*$.

<details markdown="1">
<summary>Solution</summary>

At $\Delta x = x^*$, $I_{x^*} = M$ is a structured image with contiguous regions, so adjacent pixels match with high probability (typically $> 0.85$). For any $\Delta x \ne x^*$, $S_1$ fails to cancel and $I_{\Delta x}$ is uniform white noise with adjacent-match probability $\approx 0.5$, yielding an unmistakable peak at $x^*$.

</details>

### Tier 4: Comparative & Critical Thinking

**Exercise 4.** Analyze the economic inequality $C_{\text{bot}} > B_{\text{bot}}$ in modern CAPTCHA design. If human CAPTCHA-solving farms cost roughly $0.001$ USD per solve, is a visual puzzle alone enough to stop mass spam-account creation?

<details markdown="1">
<summary>Solution</summary>

No: whenever the bot's profit $B_{\text{bot}}$ per account exceeds $0.001$ USD, outsourcing to solving farms stays profitable. Systems must layer behavioral risk scoring, Proof-of-Work CPU costs, rate limiting, and single-use server tokens to push $C_{\text{bot}}$ above $B_{\text{bot}}$.

</details>

### Tier 5: Exploratory

**Exercise 5.** Investigate the **Privacy Pass protocol (RFC 9576)** using blind signatures to reduce repeated CAPTCHAs for legitimate users without cross-site tracking, and compare it with traditional tracking-cookie risk scores.

**Additional Practice.**

**Exercise 1.** In 2-out-of-2 XOR visual cryptography on an $H \times W$ image, suppose the same key share $S_1$ is reused for two different secret images $M_1$ and $M_2$: $S_{2,1} = S_1 \oplus M_1$ and $S_{2,2} = S_1 \oplus M_2$. What happens if an adversary obtains both $S_{2,1}$ and $S_{2,2}$? Relate this to Lesson 02.03.

<details markdown="1">
<summary>Answer</summary>

$S_{2,1} \oplus S_{2,2} = (S_1 \oplus M_1) \oplus (S_1 \oplus M_2) = M_1 \oplus M_2$. The key share $S_1$ cancels out completely, exposing the XOR overlay of $M_1$ and $M_2$. This is a two-dimensional two-time pad attack.

</details>

**Exercise 2.** In Example 1, why does the adjacent-pixel smoothness ratio of the misaligned overlay $S_1 \oplus \mathrm{shift}(S_2, \Delta x)$ stay near $0.5$ whenever $\Delta x \neq 0$?

<details markdown="1">
<summary>Answer</summary>

At each position $(r, c)$, the resulting bit is $S_1(r, c) \oplus S_1(r, c - \Delta x) \oplus M(r, c - \Delta x)$. Because $S_1$ consists of independent uniform bits, for $\Delta x \neq 0$ the two bits of $S_1$ come from different columns and are independent, so every pixel of the misaligned overlay is uniform on $\{0, 1\}$, giving probability $1/2$ that two adjacent pixels match.

</details>

**Exercise 3.** A server sets PoW difficulty to $d = 20$ bits. A bot evaluates $5 \times 10^6$ SHA-256 hashes per second on one CPU core. How long does it take on average to solve one challenge on one core? How does the expected time change if the server raises $d$ to $22$ bits?

<details markdown="1">
<summary>Answer</summary>

For $d = 20$, the expected number of hashes is $2^{20} = 1\,048\,576$, taking $1\,048\,576 / (5 \times 10^6) \approx 0.21$ seconds on average. Raising $d$ from $20$ to $22$ multiplies expected work by $2^2 = 4$ to $4\,194\,304$ hashes, increasing average solve time to about $0.84$ seconds.

</details>

**Exercise 4.** Why must Tier 3 of a CAPTCHA architecture verify a **single-use, short-lived cryptographic token** on the server rather than trusting a `passed = true` flag sent by the browser?

<details markdown="1">
<summary>Answer</summary>

A client-supplied `passed = true` flag can be forged directly in an HTTP request without solving any challenge. If a token is not single-use or lacks a short expiration, an attacker can solve (or outsource) one challenge and replay the same token across thousands of automated requests.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- 2-out-of-2 XOR visual cryptography is a two-dimensional one-time pad: each share individually has perfect secrecy, but security collapses if both shares are exposed to one party or if a key share is reused.
- CAPTCHA is a Reverse Turing Test built on cognitive asymmetry, AI-hard problems, and economic asymmetry ($C_{\text{bot}} > B_{\text{bot}}$).
- Modern CAPTCHA design combines four pillars (semantic gap, high entropy, PoW and rate limiting, accessible UX) inside a three-tier defense-in-depth architecture with zero-trust server verification.

</div>

## References

- M. Naor, A. Shamir. "Visual Cryptography". *EUROCRYPT 1994*, Lecture Notes in Computer Science 950, Springer, 1995.
- L. von Ahn, M. Blum, N. J. Hopper, J. Langford. "CAPTCHA: Using Hard AI Problems for Security". *EUROCRYPT 2003*, LNCS 2656, Springer, 2003.
- A. Back. "Hashcash — A Denial of Service Counter-Measure", 2002.
- A. Davidson, J. Iyengar, C. A. Wood. RFC 9576, *The Privacy Pass Architecture*, 2024.
