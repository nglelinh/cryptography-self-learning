---
layout: post
title: "Interactive library of the chapter"
chapter: '02'
order: 6
lang: en
categories:
- chapter02
excerpt: "An interactive for computing the entropy and min-entropy of a text, one-time pad encryption and crib dragging on a two-time pad."
---

This page collects the interactives of Chapter 02. The interactive is a self-contained page that runs in the browser and sends no data anywhere; its interface is in Vietnamese. Keys are generated with the browser's crypto.getRandomValues.

## Entropy, one-time pad and two-time pad

The interactive has two parts.

**Part 1** counts the letter frequencies of a text you enter, draws a chart and computes the single-letter entropy $H$ and the min-entropy $H_\infty$ (Lesson 02.01). For the default text (167 letters), $H \approx 4.05$ bits and $H_\infty \approx 3.14$ bits, both below $\log_2 26 \approx 4.70$.

**Part 2** encrypts two sentences by XOR with the same random key and shows the key, both ciphertexts and $c_1 \oplus c_2$ in hex. You then slide a crib along $c_1 \oplus c_2$; positions yielding only lowercase letters and spaces are highlighted in green (Lesson 02.03).

{% include interactive-frame.html path="interactives/chapter02/otp_lab.html" title="Interactive: entropy and the two-time pad" description="Compute the entropy of a text; encrypt two sentences with the same key and drag a crib." height="1000px" %}

<div class="textbook-statement" markdown="1">
**What to take away.** Press "new key" several times: the key and both ciphertexts change completely, but the line $c_1 \oplus c_2$ **does not change**. The key has cancelled out, and everything the attacker needs is in $m_1 \oplus m_2$.
</div>

## Questions to explore

1. Paste into part 1 a text made only of repeated "a", then a text of random key presses. How does the entropy change? Compare with Theorem 1 of Lesson 02.01.
2. In part 2, use the crib " the " and then "ing ". Which highlighted positions are real? How can you check without knowing the plaintext?
3. Set $m_2$ to a string of spaces as long as $m_1$. What do you see in $c_1 \oplus c_2$?
4. Why can't the interactive show "the one-time pad broken" with a single ciphertext?

<details>
<summary>Hints</summary>

1. All "a": $H = 0$. Random key presses: $H$ close to $4.7$ but usually lower because human typing is not uniform.
2. A correct position extends: grow the crib with letters guessed from the fragment you found; if the other side still gives meaningful text, the position is right.
3. $c_1 \oplus c_2 = m_1 \oplus$ (spaces), that is $m_1$ with every lowercase letter turned uppercase: the plaintext is fully exposed.
4. With one ciphertext, every plaintext of the same length has exactly one key decrypting to it (Theorem 1 of Lesson 02.03); there is nothing to exploit.

</details>

## Companion labs

- labs/chapter02/lab02_entropy_otp.py: entropy, conditional entropy, exact perfect-secrecy checks with fractions, the one-time pad, two-time pad attacks, unicity distance, the short-key adversary.
- labs/chapter02/lab02_entropy_source.py: the von Neumann extractor, min-entropy estimation, health tests for entropy sources following NIST SP 800-90B (Lesson 02.08).

Run the tests with pytest labs -q from the course root.
