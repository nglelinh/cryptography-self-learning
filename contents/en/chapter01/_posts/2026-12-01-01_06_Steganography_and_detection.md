---
layout: post
title: "Steganography and its detection"
chapter: '01'
order: 6
lang: en
categories:
- chapter01
excerpt: "Steganography hides the very existence of a message; embedding in the least significant bits of an image, measuring distortion with PSNR, and the pairs-of-values chi-square attack that detects it."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you should be able to:

- distinguish the goal of steganography (not being detected) from the goal of encryption (not being readable);
- describe Simmons's prisoners' problem and define a stegosystem;
- embed and extract with the LSB method, and compute capacity and distortion (PSNR);
- prove that LSB replacement pulls the counts of values $2k$ and $2k+1$ towards each other, and use this for detection;
- explain why one should encrypt before embedding, and hide data in text with invisible characters.

</div>

## How steganography differs from encryption

Encryption turns a message into an unreadable ciphertext, but everyone can see that a secret message exists. In many situations sending ciphertext is itself suspicious. **Steganography** (Greek for "covered writing") hides the message inside an ordinary-looking carrier, such as an image, audio or text, so that outsiders do not know a message is there.

Simmons (1983) described this with the **prisoners' problem**: Alice and Bob are held in separate cells and may exchange letters through the warden Wendy. Wendy reads every letter; if one looks suspicious (for example it contains ciphertext) she blocks it and stops all communication. Alice and Bob must exchange their plan inside letters that look completely normal.

<div class="textbook-definition" markdown="1">
**Definition 1 (Stegosystem).** A stegosystem consists of two algorithms sharing a key $k$:

- $\mathsf{Embed}_k(x, m)$: takes a cover object $x$ and a message $m$, returns a stego object $y$;
- $\mathsf{Extract}_k(y)$: returns $m$.

The stegosystem is **secure** if an observer cannot distinguish (with non-negligible advantage) a normal cover $x$ from a stego object $y$.
</div>

The security definition has the same game form as in Lesson 00.04, but what is being distinguished is different: not two plaintexts, but "message present" versus "no message". Kerckhoffs's principle still applies: we must assume the observer knows the embedding method and only lacks the key.

## Least significant bit (LSB) embedding

An 8-bit grayscale image is a sequence of pixels, each with a value from 0 to 255. The least significant bit (LSB) of a pixel barely affects human perception: nobody notices 150 changed to 151.

<div class="textbook-definition" markdown="1">
**Definition 2 (LSB replacement).** For message bits $b_1, b_2, \dots, b_N$ and pixels $x_1, x_2, \dots$, set $y_i = 2\lfloor x_i / 2 \rfloor + b_i$ (replace the LSB of $x_i$ by $b_i$) for $i \le N$ and leave the other pixels unchanged. Extraction: $b_i = y_i \bmod 2$. The capacity is 1 bit per pixel.
</div>

In practice the key $k$ selects the **order** of the pixels (a pseudorandom permutation) instead of using the first pixels; we ignore that detail here.

Distortion is usually measured by the peak signal-to-noise ratio:

$$
\mathrm{PSNR} = 10 \log_{10} \frac{255^2}{\mathrm{MSE}}, \qquad \mathrm{MSE} = \frac{1}{n}\sum_{i=1}^{n} (x_i - y_i)^2 .
$$

<div class="textbook-example" markdown="1">
**Example 1.** Fill every pixel with random bits. Each LSB changes with probability $1/2$ and each change is off by 1, so $\mathrm{MSE} \approx 0.5$ and $\mathrm{PSNR} \approx 10\log_{10}(65\,025 / 0.5) \approx 51.1$ dB. On the synthetic $64 \times 64$ image of the lab, $48.9\%$ of pixels change and the measured PSNR is $51.2$ dB. Good-quality JPEG compression typically gives a PSNR around 35–45 dB against the original, so a 51 dB difference is invisible.
</div>

## Detection: the pairs-of-values chi-square attack

The eye cannot see it, but statistics can. LSB replacement only moves a pixel **within** the pair of values $\{2k, 2k+1\}$, never out of it. Let $h_v$ be the number of pixels with value $v$.

<div class="textbook-theorem" markdown="1">
**Theorem 1.** Assume the message bits are independent and uniform (for example, the message is encrypted) and every pixel is used. Let $h_v$ be the histogram of the cover and $h'_v$ that of the stego image. For every $k$:

$\mathbb{E}[h'_{2k}] = \mathbb{E}[h'_{2k+1}] = \tfrac{1}{2}(h_{2k} + h_{2k+1}).$
</div>

<div class="textbook-proof" markdown="1">
**Proof.** A pixel with original value $2k$ or $2k+1$ becomes $2k + b$, where the message bit $b$ is uniform on $\{0, 1\}$ and independent of the original value. So each of the $h_{2k} + h_{2k+1}$ pixels of the pair lands on $2k$ with probability $1/2$ and on $2k+1$ with probability $1/2$. Pixels from other pairs never enter this pair. Taking expectations of the sum of indicators gives the identity.
</div>

Natural images (especially ones with adjusted brightness or contrast) often have clearly different $h_{2k}$ and $h_{2k+1}$. Westfeld and Pfitzmann (1999) proposed comparing the measured histogram with the "pair average" using the statistic

$$
\chi^2 = \sum_{k} \frac{\big(h'_{2k} - \tfrac{1}{2}(h'_{2k} + h'_{2k+1})\big)^2}{\tfrac{1}{2}(h'_{2k} + h'_{2k+1})},
$$

keeping only pairs whose average is large enough (here at least 5). By Theorem 1 a fully embedded image gives a small $\chi^2$, around the number of degrees of freedom or lower; a cover usually gives a much larger value.

<div class="textbook-example" markdown="1">
**Example 2 (lab).** The synthetic cover image was contrast-stretched, so its histogram has a comb shape. Results over 65 counted pairs:

| Fraction of pixels used | $$\chi^2$$ | $$\chi^2$$ / degrees of freedom | PSNR (dB) |
|---|---|---|---|
| 0% (cover) | 742.1 | 11.42 | – |
| 10% | 614.7 | 9.46 | 61.1 |
| 25% | 437.9 | 6.74 | 57.0 |
| 50% | 242.2 | 3.73 | 54.1 |
| 75% | 96.1 | 1.48 | 52.3 |
| 100% | 30.4 | 0.47 | 51.1 |

The statistic falls steadily as the embedding rate grows; at full embedding it drops below the number of degrees of freedom. Westfeld and Pfitzmann also scan the statistic over growing portions of the image to estimate the message length.
</div>

~~~python
from lab01_stego_lsb import (cover_image, bits_of, bytes_of, embed_lsb, extract_lsb,
                             random_bits, pair_chi_square, psnr)

cover = cover_image()
stego = embed_lsb(cover, bits_of(b"Gap nhau o cong sau luc 7 gio."))
print(bytes_of(extract_lsb(stego, 8 * 30)))          # b'Gap nhau o cong sau luc 7 gio.'
full = embed_lsb(cover, random_bits(len(cover), 1))
print(pair_chi_square(cover), pair_chi_square(full))  # (742.1..., 65) (36.6..., 65)
~~~

(The last value is 36.6 rather than 30.4 because a different set of random bits is used: the statistic varies with the message but stays small compared with the cover.)

<div class="textbook-statement" markdown="1">
**Remember.** (1) Always encrypt before embedding: an unencrypted message has non-uniform bits (ASCII text always has a zero high bit), which is easy to detect and can be read as soon as it is detected. (2) LSB replacement is detectable statistically even though the eye sees nothing. Better methods, such as randomly adding or subtracting 1 (LSB matching) and adaptive embedding in textured regions, resist the pairs attack but are still detected by machine-learning classifiers at high embedding rates.
</div>

## Hiding data in text

Text has less redundancy than images, but there are still ways:

- **Invisible characters.** Unicode has zero-width characters such as U+200B (zero width space) and U+200C (zero width non-joiner). Inserting them between letters encodes bits 0 and 1: the text looks identical, but its length in characters grows.
- **Trailing whitespace**, synonym choice, formatting changes.

~~~python
ZW = {"0": "\u200b", "1": "\u200c"}

def hide(cover: str, secret: bytes) -> str:
    bits = "".join(f"{b:08b}" for b in secret)
    return cover[0] + "".join(ZW[x] for x in bits) + cover[1:]

def reveal(text: str) -> bytes:
    bits = "".join("0" if ch == "\u200b" else "1" for ch in text if ch in "\u200b\u200c")
    return bytes(int(bits[i:i + 8], 2) for i in range(0, len(bits), 8))

t = hide("See you soon", b"OK")
print(t == "See you soon", len(t), reveal(t))   # False 28 b'OK'
~~~

Detection is trivial: look for zero-width characters in the text. This is an example of a method that is only secure while the observer does not know it, which violates Kerckhoffs's principle.

## Exercises

**Exercise 1.** How many bytes at most can a $1024 \times 768$ grayscale image hold with LSB embedding? What about using the 2 lowest bits, and what is the MSE when all 2 bits are filled with random data?

<details>
<summary>Answer</summary>

1 bit per pixel: $1024 \cdot 768 / 8 = 98\,304$ bytes. 2 bits: $196\,608$ bytes. With 2 bits, the new low two bits are uniform on $\{0,1,2,3\}$ and independent of the old ones; the difference $d$ takes values $-3..3$ and the mean of $d^2$ is $\frac{1}{16}\sum_{a,b \in \{0..3\}} (a-b)^2 = 2.5$. So MSE $= 2.5$, PSNR $\approx 44.2$ dB.

</details>

**Exercise 2.** Why does Theorem 1 need the message bits to be uniform and independent? What happens if the message is unencrypted ASCII text?

<details>
<summary>Answer</summary>

If the bits are not uniform, the pixels of a pair do not split evenly between $2k$ and $2k+1$. With ASCII, the first of every 8 bits is always 0, so 1/8 of the used pixels always have LSB 0: an obvious signature, and whoever detects it can read the message at once.

</details>

**Exercise 3.** LSB **matching**: if the LSB differs from the message bit, randomly add or subtract 1 (instead of overwriting the LSB). Explain why this method no longer moves pixels only within the pair $\{2k, 2k+1\}$.

<details>
<summary>Answer</summary>

A pixel of value $2k$ that needs LSB 1 can become $2k + 1$ or $2k - 1$; the value $2k - 1$ belongs to the pair $\{2k-2, 2k-1\}$. The histogram is no longer pulled towards each pair's average, so the pairs attack stops working (although other methods still detect it).

</details>

**Exercise 4.** In the prisoners' problem, why can't Alice and Bob simply encrypt their letters?

<details>
<summary>Answer</summary>

Wendy blocks every suspicious-looking letter; ciphertext is recognizable at a glance, so the letter is blocked even though Wendy cannot read it. The goal here is to hide the existence of the secret communication, not only its content.

</details>

## Summary

- Steganography hides the existence of a message; security means a stego object is indistinguishable from a normal cover.
- LSB embedding: 1 bit per pixel, PSNR about 51 dB at full embedding, invisible to the eye.
- LSB replacement pulls the pairs $h_{2k}, h_{2k+1}$ towards equality; the Westfeld–Pfitzmann chi-square attack detects this. Always encrypt before embedding.

## References

- G. J. Simmons. "The Prisoners' Problem and the Subliminal Channel". CRYPTO 1983.
- A. Westfeld, A. Pfitzmann. "Attacks on Steganographic Systems". Information Hiding 1999, LNCS 1768.
- J. Fridrich. *Steganography in Digital Media: Principles, Algorithms, and Applications*, Cambridge University Press, 2009.
- I. Cox, M. Miller, J. Bloom, J. Fridrich, T. Kalker. *Digital Watermarking and Steganography*, 2nd ed., Morgan Kaufmann, 2008.
