---
layout: post
title: "Interactive library of the chapter"
chapter: '01'
order: 7
lang: en
categories:
- chapter01
excerpt: "Two interactives: frequency analysis to break the shift and Vigenère ciphers; hiding and extracting a message in an image with least significant bits."
---

This page collects the interactives of Chapter 01. Each one is a self-contained page that runs in the browser and sends no data anywhere. The interactive pages themselves are in Vietnamese.

## Frequency analysis: shift and Vigenère ciphers

The interactive has four parts:

1. **Encrypt** an English passage with the shift cipher or Vigenère under a key of your choice.
2. **Frequency chart** of the ciphertext next to English letter frequencies, with the index of coincidence (IC).
3. **Break the shift cipher**: try all 26 keys, ranked by $\chi^2$ (Lesson 01.01).
4. **Break Vigenère**: compute the average IC for each key length $L$, pick the first $L$ whose IC exceeds $0.058$, then break each column with $\chi^2$ (Lesson 01.03).

{% include interactive-frame.html path="interactives/chapter01/frequency_lab.html" title="Interactive: frequency analysis" description="Encrypt, view the frequency chart, break the shift and Vigenère ciphers." height="1100px" %}

<div class="textbook-example" markdown="1">
**Example.** For the default passage (260 letters) and the keyword LEMON, the average IC by key length is:

| $$L$$ | 1 | 2 | 3 | 4 | 5 | 6 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|
| Average IC | 0.0477 | 0.0466 | 0.0498 | 0.0481 | **0.0792** | 0.0486 | 0.0529 | **0.0809** |

$L = 5$ and its multiple $L = 10$ stand out. Breaking each of the 5 columns with $\chi^2$ recovers the key LEMON.
</div>

## Hiding data in an image

The second interactive (reused from the shared interactive library) hides a sentence in an image with the LSB method of Lesson 01.06, extracts it again, and shows how the bits change.

{% include interactive-frame.html path="interactives/chapter01/steganography_demo.html" title="Interactive: hiding data in an image" description="Hide and extract a message using pixel least significant bits." height="900px" %}

## Questions to explore

1. Encrypt the passage with the shift cipher and key 7. Does the IC of the ciphertext differ from that of the plaintext? Why?
2. With Vigenère, try a 12-letter keyword. Does part 4 still find the key length? What happens when the key is almost as long as the passage?
3. Shorten the passage to about 60 letters and break the shift cipher. Is the right key still at the top of the $\chi^2$ table?
4. In the image interactive, hide a short sentence and compare the images before and after. Why can't the eye see the difference, while the $\chi^2$ attack of Lesson 01.06 can still detect heavy embedding?

<details>
<summary>Hints</summary>

1. No change. The shift cipher only renames letters, so the multiset of frequencies is the same, and the IC depends only on that multiset (Lesson 01.03).
2. With 260 letters and a 12-letter key, each column has only about 21 letters: the per-column IC fluctuates a lot and $L$ may be chosen wrongly. When the key is random and as long as the passage, it is a one-time pad and no frequency analysis can break it (Chapter 02).
3. Usually still on top, but the $\chi^2$ gap to the second key narrows; with about 20 letters it may fail.
4. Each pixel moves by at most 1 (PSNR about 51 dB). But LSB embedding pulls the counts of values $2k$ and $2k+1$ towards each other, and the $\chi^2$ statistic measures exactly that.

</details>

## Companion labs

- labs/chapter01/lab01_caesar_freq.py: shift brute force, breaking substitution with frequencies and hill climbing.
- labs/chapter01/lab01_vigenere_kasiski.py: Kasiski, IC, recovering the Vigenère key.
- labs/chapter01/lab01_hill_kpa.py: recovering a Hill key from plaintext–ciphertext pairs.
- labs/chapter01/lab01_enigma.py: an Enigma I simulator and crib position filtering.
- labs/chapter01/lab01_stego_lsb.py and lab01_watermark.py: LSB embedding, the $\chi^2$ attack, spread-spectrum watermarking.

Run all tests with pytest labs -q from the course root.
