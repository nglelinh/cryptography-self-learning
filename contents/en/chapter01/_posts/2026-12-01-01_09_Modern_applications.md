---
layout: post
title: "Modern applications: Steganography and digital watermarking"
chapter: '01'
order: 9
lang: en
categories:
- chapter01
excerpt: "Digital watermarks mark content to prove origin or trace leaks; spread-spectrum watermarking and the correlation detector, robustness to noise, and applications such as printer tracking dots, watermarks for AI-generated content and C2PA."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you should be able to:

- distinguish steganography (hiding that a message exists) from digital watermarking (attaching a hard-to-remove mark to content);
- distinguish robust from fragile watermarks;
- embed and detect a spread-spectrum watermark, and compute the $z$ statistic and a detection threshold;
- recognize current applications: printer tracking dots, watermarks for AI-generated content, content provenance credentials.

</div>

## Opening Problem

Classical LSB steganography shatters the moment an image is JPEG-compressed, cropped, or rescaled. In the era of digital media and generative AI, we often want the opposite property: embedding an ownership mark or provenance tag inside an image, audio clip, or video so that it *survives* compression, filtering, and deliberate removal attempts.

**Question:** How does robust digital watermarking differ from steganography in its security goal, and how do spread-spectrum embedding and host-background removal enable reliable detection?

## Intuition and Exploration

Rather than hiding a bit in a single fragile pixel, spread-spectrum watermarking spreads a bit's energy across thousands of frequency coefficients using a pseudorandom sequence $w$: each coefficient shifts imperceptibly, yet correlating across the whole image sums the signal coherently above the background noise.

### Steganography and watermarking: same techniques, different goals

Both embed information in images, audio or text. They differ in what is protected:

| | Steganography | Robust watermark | Fragile watermark |
|---|---|---|---|
| Goal | Nobody knows a message exists | The mark survives editing | The mark breaks when content is edited |
| The attacker wants | To detect the message | To remove the mark without ruining the content | To edit the content while the mark still verifies |
| Example | LSB (Lesson 01.06) | Spread spectrum (this lesson) | Image integrity marks |

LSB embedding is very fragile: adding noise with standard deviation 1 to the lab image is enough to make the message "Gap nhau o cong sau luc 7 gio." unreadable. Robust watermarks need a different approach.

## Formal Definitions and Main Results

### Spread-spectrum watermarking

The idea of Cox, Kilian, Leighton and Shamoon (1997): spread a weak signal over the **whole** image so that each pixel changes very little, but the total can be detected by correlation. This is the same idea as spread-spectrum communication.

<div class="textbook-definition" markdown="1">
**Definition 1 (Simple spread-spectrum watermark).** A key $k$ generates a pseudorandom sequence $w_1, \dots, w_n \in \{-1, +1\}$. Embedding with strength $\alpha > 0$:

$y_i = x_i + \alpha w_i \quad (i = 1, \dots, n).$

Detection: for an image $v$ with mean $\bar v$ and standard deviation $s_v$, compute

$z = \dfrac{\sum_{i}(v_i - \bar v)\, w_i}{s_v \sqrt{n}}$

and declare "watermarked" when $z > \tau$ for a threshold $\tau$ fixed in advance.
</div>

<div class="textbook-theorem" markdown="1">
**Proposition 1.** Model the $w_i$ as independent, uniform on $\{-1, +1\}$, and independent of the image.

1. If $v$ does not carry the watermark for key $k$ (the original image, or a watermark under another key), then $\mathbb{E}[z] = 0$ and $\mathrm{Var}(z) = 1$; for large $n$, $z$ is approximately standard normal.
2. If $v = x + \alpha w$, then $\mathbb{E}[z] \approx \alpha \sqrt{n} / s_v$.
</div>

<div class="textbook-proof" markdown="1">
**Proof sketch.** (1) Let $u_i = (v_i - \bar v)/s_v$, so $\sum u_i^2 = n$. For fixed $u$, $z = n^{-1/2}\sum_i u_i w_i$ is a sum of independent zero-mean terms, so $\mathbb{E}[z] = 0$ and $\mathrm{Var}(z) = n^{-1}\sum_i u_i^2 = 1$; the central limit theorem gives the normal shape. (2) Substitute $v_i = x_i + \alpha w_i$: the sum splits into the part from $x$ (distributed as in (1), of size about $\pm 1$) plus $\alpha \sum_i w_i^2 / (s_v\sqrt{n}) = \alpha\sqrt{n}/s_v$, ignoring the small error from subtracting the mean.
</div>

From (1), the threshold $\tau = 4$ gives a false alarm probability of about $3 \cdot 10^{-5}$. From (2), detection needs $\alpha\sqrt{n}$ to be large compared with $s_v$: the more pixels, the smaller $\alpha$ can be. The image itself is the largest "noise" the detector faces.

<div class="textbook-example" markdown="1">
**Example 1 (lab).** A $64 \times 64$ image ($n = 4096$) with standard deviation $s \approx 34.7$.

| $$\alpha$$ | PSNR (dB) | Measured $$z$$ | $$\alpha\sqrt{n}/s$$ |
|---|---|---|---|
| 1 | 48.1 | 0.6 | 1.8 |
| 2 | 42.1 | 2.5 | 3.7 |
| 3 | 38.6 | 4.3 | 5.5 |
| 5 | 34.2 | 7.9 | 9.2 |

The measured $z$ is about 1.2 below the prediction because the original image alone gives $z = -1.21$ for this key: exactly the $\pm 1$ fluctuation of Proposition 1. Over 200 wrong keys, $z$ has mean $-0.12$, standard deviation $1.03$ and maximum $3.05$.
</div>

### Removing the background before detection

Since the image content inflates $s_v$, a better detector first removes the smooth part of the image: replace each pixel by its difference from the average of its 4 neighbours (a high-pass filter). The $\pm\alpha$ watermark changes quickly from pixel to pixel, so most of it survives, while the smooth background is subtracted away.

<div class="textbook-example" markdown="1">
**Example 2 (lab, $\alpha = 2$, PSNR 42.1 dB).**

| Test image | Plain $$z$$ | $$z$$ after high-pass filter |
|---|---|---|
| Watermarked image | 2.5 | 32.5 |
| Plus Gaussian noise, standard deviation 10 | – | 11.4 |
| Values rounded to multiples of 8 | – | 26.1 |
| Original image (no watermark) | – | $$-0.95$$ |

The plain detector does not pass the threshold 4, but after filtering the watermark is clear even after strong noise or coarse rounding. Meanwhile, the LSB message was already lost after noise with standard deviation 1.
</div>

~~~python
from lab01_stego_lsb import cover_image
from lab01_watermark import embed, detect, highpass, add_noise

x = cover_image()
y = embed(x, key=2026, alpha=2)
print(detect(y, 2026), detect(highpass(y), 2026))   # 2.5..., 32.5...
print(detect(highpass(add_noise(y, 10)), 2026))     # 11.4...
~~~

Real watermarking systems embed in a frequency domain (DCT, wavelets) instead of directly in pixels, choose coefficients according to what the eye tolerates, and must also resist geometric transforms such as cropping, rotation and scaling, which shift the positions of the $w_i$.

<div class="textbook-statement" markdown="1">
**Limits.** An attacker who knows the algorithm but not the key can still damage a watermark with strong enough noise or geometric distortion, at the cost of content quality. An attacker holding several copies of the same content with different watermarks can average them to weaken each mark (a collusion attack). So a watermark is supporting evidence, not cryptographic evidence like a digital signature (Chapter 12).
</div>

## Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (Correlation gain in spread spectrum).** Embedding a bit $b \in \{-1, +1\}$ across $N = 10{,}000$ coefficients with tiny amplitude $\alpha = 0.5$ and pseudorandom $w_i \in \{-1, +1\}$ alters each entry by only $\pm 0.5$. Yet the normalized inner product $\frac{1}{N} \sum_{i=1}^N (x_i + \alpha b w_i) w_i = \alpha b + \frac{1}{N} \sum_{i=1}^N x_i w_i$ yields signal $\pm 0.5$ while host-image interference shrinks by $1/\sqrt{N} = 1/100$.
</div>

## Applications

### Current applications

- **Printer tracking dots.** Many colour laser printers print a grid of tiny yellow dots encoding the serial number and print time. In 2005 the EFF published how to decode the dot grid of the Xerox DocuColor series.
- **Film and audio watermarks.** Prints sent to cinemas and screener copies carry a watermark specific to each recipient, so a leak can be traced. Audio on commercial Blu-ray discs may carry the Cinavia watermark so players can recognize unauthorized copies.
- **AI-generated content.** Systems such as SynthID (Google DeepMind, announced in 2023) embed invisible watermarks in images, audio and text produced by models. For text, the watermark is embedded by slightly shifting word-choice probabilities according to a key and detected with a statistical test of the same form as $z$ above.
- **Content provenance (C2PA).** Instead of hiding a mark in pixels, the C2PA standard attaches metadata about origin and edit history, signed with a digital signature. Metadata is easy to strip but cannot be forged; a watermark is harder to strip but proves nothing cryptographically. The two are often used together.
- **Steganography in malware.** Malware may hide configuration or code inside harmless-looking images to get past filters; steganalysis is part of digital forensics.

## Exercises and Extensions

### Tier 1: Computational

**Exercise 1.** In a spread-spectrum watermark over $N = 4{,}096$ coefficients where host interference has standard deviation $\sigma = 16$, compute the standard deviation of the normalized correlation noise $\sigma / \sqrt{N}$.

<details markdown="1">
<summary>Solution</summary>

$\sigma / \sqrt{N} = 16 / \sqrt{4096} = 16 / 64 = 0.25$.

</details>

### Tier 2: Conceptual

**Exercise 2.** State the core design difference between **steganography** and **robust digital watermarking**.

<details markdown="1">
<summary>Solution</summary>

Steganography prioritizes **statistical undetectability** (hiding that a message exists) and is usually fragile to lossy compression; robust watermarking assumes observers may know a mark is present and prioritizes **survival** under JPEG compression, cropping, resizing, and noise.

</details>

### Tier 3: Analytical & Proofs

**Exercise 3.** Explain why subtracting an estimated smooth background (e.g., via a median or low-pass filter) before correlating with $w$ dramatically boosts the signal-to-noise ratio (SNR) of a blind watermark detector.

<details markdown="1">
<summary>Solution</summary>

In blind detection (without the original cover $x$), the cover image itself acts as strong interference in $\langle x, w \rangle$. Natural images are mostly low-frequency smooth content whereas $w$ is wideband; subtracting a smoothed estimate removes most of $x$'s variance while keeping $\alpha b w$ largely intact, sharply raising SNR.

</details>

### Tier 4: Comparative & Critical Thinking

**Exercise 4.** Why must AI-generated content watermarks (such as Google DeepMind's SynthID) derive their embedding pattern from a secret key rather than a fixed public pattern?

<details markdown="1">
<summary>Solution</summary>

If the pattern were public and fixed, an attacker could estimate and subtract it cleanly to strip the watermark—or forge it onto authentic media. Keying the pseudorandom pattern prevents removal or forgery without visibly degrading the content.

</details>

### Tier 5: Exploratory

**Exercise 5.** Compare **SynthID** (signal-level watermarking) with **C2PA** (cryptographically signed Content Credentials metadata), analyzing how each behaves when images are re-uploaded across social media platforms that strip metadata.

**Additional Practice.**

**Exercise 1.** For a $1024 \times 1024$ image with $s \approx 50$, what $\alpha$ gives $\mathbb{E}[z] \approx 8$ with the plain detector? What is the PSNR then?

<details markdown="1">
<summary>Answer</summary>

$\alpha\sqrt{n}/s = 8$ with $\sqrt{n} = 1024$: $\alpha = 8 \cdot 50 / 1024 \approx 0.39$. Pixels are integers, so in practice one embeds in a frequency domain or rounds only partially; ignoring rounding, MSE $= \alpha^2 \approx 0.15$ and PSNR $\approx 10\log_{10}(65\,025/0.15) \approx 56$ dB.

</details>

**Exercise 2.** With threshold $\tau = 4$, what is the false alarm probability (normal approximation)? If 1 million unwatermarked images are tested, how many false alarms are expected?

<details markdown="1">
<summary>Answer</summary>

$\Pr[Z > 4] \approx 3.17 \cdot 10^{-5}$, so about 32 false alarms per million images. For fewer than 1, $\tau$ must be about 5 ($\Pr[Z > 5] \approx 2.9 \cdot 10^{-7}$).

</details>

**Exercise 3.** Two copies of the same image watermarked with keys $k_1$ and $k_2$ are averaged. How does the $z$ statistic for key $k_1$ change?

<details markdown="1">
<summary>Answer</summary>

The average is $x + \frac{\alpha}{2}(w^{(1)} + w^{(2)})$. For key $k_1$, the term $\frac{\alpha}{2} w^{(1)}$ gives about half the previous $z$, while $w^{(2)}$ is nearly uncorrelated with $w^{(1)}$. With $m$ colluding copies, $z$ drops by about a factor of $m$.

</details>

**Exercise 4.** Why does C2PA use digital signatures for metadata, and why can't a watermark replace a digital signature?

<details markdown="1">
<summary>Answer</summary>

A digital signature binds content to the signer's secret key: nobody else can produce a valid signature, and any change is detected. A watermark is only a statistical signal: it can be weakened, and a detection decision always carries an error probability.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- Steganography and watermarking share embedding machinery but diverge in goals: statistical invisibility versus robustness against signal processing.
- Spread-spectrum watermarking spreads weak energy across many coefficients for resilience and uses background removal to improve blind detection.
- Modern uses span copyright tracking, leak tracing, and provenance marking for AI-generated media.

</div>

## References

- I. J. Cox, J. Kilian, F. T. Leighton, T. Shamoon. "Secure Spread Spectrum Watermarking for Multimedia". *IEEE Transactions on Image Processing* 6(12), 1997.
- I. Cox, M. Miller, J. Bloom, J. Fridrich, T. Kalker. *Digital Watermarking and Steganography*, 2nd ed., Morgan Kaufmann, 2008.
- J. Kirchenbauer et al. "A Watermark for Large Language Models". ICML 2023.
- C2PA. *C2PA Technical Specification*. c2pa.org.
- Electronic Frontier Foundation. "DocuColor Tracking Dot Decoding Guide", 2005.
