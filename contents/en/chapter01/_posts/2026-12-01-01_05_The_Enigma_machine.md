---
layout: post
title: "The Enigma machine and its structural weaknesses"
chapter: '01'
order: 5
lang: en
categories:
- chapter01
excerpt: "Enigma is a product of permutations that changes after every key press; the reflector makes the machine self-inverse but also means no letter encrypts to itself, and the cycle-structure theorem lets the plugboard be ignored."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- describe the parts of Enigma (plugboard, rotors, reflector) and its stepping, including double stepping;
- write the encryption at each position as a product of permutations;
- prove that Enigma is self-inverse and that no letter is encrypted to itself;
- compute the size of the key space and explain why that large number did not prevent breaking;
- use the "no fixed point" weakness to rule out crib positions, and state the cycle theorem Rejewski used.

</div>

## Opening Problem

During World War II, the German Enigma machine boasted over $10^{23}$ possible settings—vastly beyond manual brute force. Yet Polish mathematicians and Bletchley Park cryptanalysts decrypted thousands of Enigma messages every day.

**Question:** How does Enigma's permutation model work, and which two mathematical flaws—the reflector's no-fixed-point rule and cycle-structure invariance under the plugboard—collapsed its massive key space?

## Intuition and Exploration

Each keypress steps the rotors to produce a fresh permutation, while the reflector makes encryption an involution so the same setup both encrypts and decrypts. That mechanical convenience forces every letter to *never encrypt to itself*, and conjugating by the plugboard preserves the exact cycle lengths of paired permutations.

### Construction

Enigma is an electromechanical rotor machine patented by Arthur Scherbius in 1918; the German military used several variants from the late 1920s to 1945. The army's Enigma I consists of:

- **Plugboard** (Steckerbrett): cables swapping pairs of letters, usually 10 cables. Unplugged letters stay the same.
- **Three rotors** chosen from a set of 5 (I to V), each a fixed permutation of the 26 letters given by its internal wiring. A rotor can be set to 26 rotational positions and has a ring (Ringstellung) offsetting the wiring relative to the displayed letter.
- **Reflector** (Umkehrwalze): connects the letters in 13 pairs, sending the current back through the three rotors.

At each key press the rotors step **before** the current flows. When the right rotor passes its notch position, the middle rotor steps; when the middle rotor reaches its own notch, at the next key press both the middle and left rotors step (**double stepping**). With rotors I-II-III (notches Q, E, V), position ADU goes through ADV, AEW, BFX: the middle rotor steps twice in a row.

## Formal Definitions and Main Results

### The permutation model

Let $S$ be the plugboard permutation, $U$ the reflector permutation, and $R_i$ the combined permutation of the three rotors (right to left) at position $i$ of the message. The current goes through the plugboard, the three rotors, the reflector, the three rotors backwards, and the plugboard. Composing permutations right to left, the encryption of letter $i$ is

$$
E_i = S^{-1} R_i^{-1} U R_i S .
$$

Two properties of the parts: $S$ is an **involution** ($S^2 = \mathrm{id}$, since cables swap pairs), and $U$ is an involution **without fixed points** ($U^2 = \mathrm{id}$ and $U(x) \ne x$ for all $x$, since the reflector pairs the 26 letters into 13 pairs).

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Enigma is self-inverse).** For every $i$, $E_i^2 = \mathrm{id}$. Hence the same machine setting both encrypts and decrypts.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** $E_i^2 = S^{-1} R_i^{-1} U R_i S \, S^{-1} R_i^{-1} U R_i S = S^{-1} R_i^{-1} U^2 R_i S = S^{-1} R_i^{-1} R_i S = \mathrm{id}$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 2 (No letter encrypts to itself).** For every $i$ and every letter $x$, $E_i(x) \ne x$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Suppose $E_i(x) = x$. Let $y = R_i S(x)$. Then $S^{-1} R_i^{-1} U(y) = x$, so $U(y) = R_i S(x) = y$: $y$ is a fixed point of $U$, a contradiction.
</div>

Theorem 1 is an operational convenience: the receiver only sets the machine like the sender and types the ciphertext. Theorem 2 is the price of that convenience, and as we will see, a major weakness.

### Key space

For Enigma I with 3 of 5 rotors and 10 plugboard cables:

| Component | Number of possibilities |
|---|---|
| Choose and order 3 of 5 rotors | $$5 \cdot 4 \cdot 3 = 60$$ |
| Initial positions of the 3 rotors | $$26^3 = 17{,}576$$ |
| Plugboard with 10 cables | $$\dfrac{26!}{6! \cdot 10! \cdot 2^{10}} = 150{,}738{,}274{,}937{,}250$$ |

The plugboard formula: choose the 20 plugged letters and arrange them into 10 unordered pairs, i.e. $26!/(6!\,10!\,2^{10})$. Multiplying gives about $1.59 \cdot 10^{20} \approx 2^{67}$ (ring settings not counted). With 1940s technology, searching that many possibilities was impossible. Those who broke Enigma did not search exhaustively; they split the problem into small pieces using the machine's structure.

### First weakness: cribs and "no fixed point"

Military traffic has many predictable fragments: weather reports start with WETTERBERICHT, many messages end with HEIL HITLER, some messages only report "nothing special" (KEINE BESONDEREN EREIGNISSE). These fragments are cribs. To use a crib you must know its position in the ciphertext. Theorem 2 rules positions out: if placing the crib at some position makes one crib letter equal to the ciphertext letter right under it, that position is certainly wrong.

<div class="textbook-example" markdown="1">
**Example 1 (lab).** The message "KEINEBESONDERENEREIGNISSEWETTERBERICHTREGEN" (43 letters) is encrypted with rotors II-I-III, position RTZ, plugboard AQ BJ CS DY EP:

"CASMUCVUHMCVXCCTYFFQGNFTFIAXROMLWKLELQJQVSK".

The crib "WETTERBERICHT" (13 letters) has 31 possible positions. The function `crib_positions` rules out 11 positions with a coinciding letter, leaving 20, including the true position 25. For each ruled-out position, the Bombe need not test any key.
</div>

For a crib of length $\ell$ at a wrong position, treating ciphertext letters as random, the probability of no coincidence is about $(25/26)^\ell$; for $\ell = 13$ about $0.60$. So each crib rules out about 40% of the wrong positions, and longer cribs rule out more.

Once a crib is placed, the (plain letter, cipher letter) pairs at successive positions form a graph; the **loops** in this graph give constraints independent of the plugboard. The Bombe designed by Turing and Welchman tested these constraints for all rotor positions at once and stopped only at consistent configurations.

### Second weakness: cycle structure

From 1932 Marian Rejewski broke Enigma by exploiting a faulty operating procedure: until 1940 each message's own key (3 letters) was encrypted **twice** in a row at the start of the message. So letters 1 and 4 of every message of the day are images of the same letter under $E_1$ and $E_4$. From a few dozen messages Rejewski built the permutation $E_4 E_1$ (and likewise $E_5 E_2$, $E_6 E_3$). The key ingredient is the following theorem.

<div class="textbook-theorem" markdown="1">
**Theorem 3 (Conjugation preserves cycle structure).** For all permutations $\pi, \sigma$, the permutation $\sigma \pi \sigma^{-1}$ has the same cycle structure as $\pi$: if $(a_1\, a_2 \dots a_r)$ is a cycle of $\pi$ then $(\sigma(a_1)\, \sigma(a_2) \dots \sigma(a_r))$ is a cycle of $\sigma \pi \sigma^{-1}$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** $\sigma \pi \sigma^{-1}(\sigma(a_j)) = \sigma(\pi(a_j)) = \sigma(a_{j+1})$ (indices taken cyclically). So $\sigma$ maps each cycle of $\pi$ to a cycle of the same length of $\sigma \pi \sigma^{-1}$, and since $\sigma$ is a bijection every cycle arises this way.
</div>

Application: $E_4 E_1 = S^{-1} (R_4^{-1} U R_4 R_1^{-1} U R_1) S$ is a conjugate, by the plugboard $S$, of a permutation depending only on the rotors. By Theorem 3, **the cycle lengths** of $E_4 E_1$ do not depend on the plugboard. So the plugboard, which contributes almost all of the key space, drops out of the problem. The Poles prepared a catalogue of cycle structures for the roughly $6 \cdot 17{,}576 = 105{,}456$ rotor settings (there were 3 rotors at the time), then looked up the structure measured each day.

<div class="textbook-statement" markdown="1">
**Lesson.** A $2^{67}$ key space did not save Enigma, because (1) the machine's structure leaked information (no fixed point, conjugation preserving cycles), and (2) the operating procedure produced predictable and repeated plaintext. This is also why modern security definitions give the adversary CPA power: in practice there is always predictable plaintext.
</div>

## Worked Examples and Computation

### Simulation in Python

The lab `labs/chapter01/lab01_enigma.py` implements Enigma I with the historical wirings of rotors I, II, III and reflector B, double stepping and plugboard.

~~~python
from lab01_enigma import Enigma, plugboard_settings, crib_positions

print(Enigma().encrypt("AAAAA"))            # 'BDZGO' (a well-known test vector)
e = Enigma(rotors=("II", "I", "III"), positions="RTZ", plugs="AQ BJ CS DY EP")
c = e.encrypt("KEINEBESONDERENEREIGNISSEWETTERBERICHTREGEN")
print(crib_positions(c, "WETTERBERICHT"))   # 20 positions left, including 25
print(plugboard_settings(10))               # 150738274937250
~~~

The test suite `test_lab01_enigma.py` checks the test vector, double stepping, Theorem 1 and Theorem 2 on 2000 letters.

## Applications

Enigma cemented two lasting principles of security engineering: (1) **never trade uniform randomness for involution convenience** (excluding fixed points immediately leaks structural bias at every position); and (2) **operational shortcuts** (repeating message keys twice, predictable weather reports creating cribs) can demolish even a 76-bit key space.

## Exercises and Extensions

### Tier 1: Computational

**Exercise 1.** If an Enigma ciphertext contains `WETTER` and we suspect the crib `WETTER` in the plaintext, why is the direct alignment of `WETTER` under `WETTER` immediately ruled out?

<details markdown="1">
<summary>Solution</summary>

Because Enigma's reflector guarantees no letter ever encrypts to itself ($E(x) \ne x$). Direct alignment collides every letter with itself, so it is impossible.

</details>

### Tier 2: Conceptual

**Exercise 2.** An Enigma chooses 3 ordered rotors out of 5, each with 26 starting positions. Ignoring the plugboard and ring settings, how many rotor configurations exist?

<details markdown="1">
<summary>Solution</summary>

Choosing and ordering 3 of 5 rotors gives $5 \times 4 \times 3 = 60$ orders. With $26^3$ starting positions, there are $60 \times 26^3 = 60 \times 17{,}576 = 1{,}054{,}560$ configurations.

</details>

### Tier 3: Analytical & Proofs

**Exercise 3.** In $S_{26}$, suppose the encryption at position $i$ has the form $E_i = P \circ Q_i \circ P^{-1}$, where $P$ is the plugboard permutation and $Q_i$ is the rotor–reflector permutation. Prove that $E_1 \circ E_4$ has the exact same cycle structure as $Q_1 \circ Q_4$ regardless of $P$.

<details markdown="1">
<summary>Solution</summary>

We have $E_1 \circ E_4 = (P Q_1 P^{-1})(P Q_4 P^{-1}) = P (Q_1 Q_4) P^{-1}$. Conjugate permutations in $S_{26}$ always share the exact same disjoint cycle lengths, so the cycle structure of $E_1 \circ E_4$ is completely independent of the plugboard $P$.

</details>

### Tier 4: Comparative & Critical Thinking

**Exercise 4.** The 10-pair plugboard contributed the lion's share of Enigma's key space (about $1.5 \times 10^{14}$ states). How did Marian Rejewski bypass the plugboard entirely when building his catalog of characteristics?

<details markdown="1">
<summary>Solution</summary>

Because the plugboard acts by conjugation $P(\cdot)P^{-1}$, it leaves the cycle lengths of $E_1 E_4, E_2 E_5, E_3 E_6$ untouched. Rejewski decoupled finding the rotor settings (only $\sim 10^5$–$10^6$ states) from the $10^{14}$ plugboard settings.

</details>

### Tier 5: Exploratory

**Exercise 5.** Study how Alan Turing and Gordon Welchman built a *menu* (crib cycle graph) for the Bombe, and explain why a 10–15 letter crib containing 2–3 closed loops eliminates almost all false rotor positions.

**Additional Practice.**

**Exercise 1.** The number of ways to plug $n$ cables is $26!/((26 - 2n)!\, n!\, 2^n)$. Compute it for $n = 11$ and $n = 13$. Why do 11 cables give the most possibilities?

<details markdown="1">
<summary>Answer</summary>

$n = 11$: $205{,}552{,}193{,}096{,}250$; $n = 13$: $7{,}905{,}853{,}580{,}625$. The ratio of consecutive values is $\frac{(26-2n)(25-2n)}{2(n+1)}$, greater than 1 for $n \le 10$ and less than 1 for $n \ge 11$, so the maximum is at $n = 11$. The German military used 10 cables, close to the maximum.

</details>

**Exercise 2.** Prove that every fixed-point-free self-inverse permutation of 26 letters is a product of 13 disjoint transpositions. How many such permutations are there?

<details markdown="1">
<summary>Answer</summary>

$\pi^2 = \mathrm{id}$ so every cycle has length 1 or 2; no fixed point so every cycle has length 2, i.e. 13 transpositions. The number of ways to pair 26 letters into 13 pairs is $26!/(13!\, 2^{13}) = 25 \cdot 23 \cdots 3 \cdot 1 = 7{,}905{,}853{,}580{,}625$ (the same as plugging 13 cables).

</details>

**Exercise 3.** A ciphertext fragment is "QXWERT". Can the crib "WETTER" be at position 0 of this fragment?

<details markdown="1">
<summary>Answer</summary>

Compare position by position: Q/W, X/E, W/T, E/T, R/E, T/R: no coinciding letter, so it cannot be ruled out. (If the ciphertext were "QXWTRT", position 3 would have T/T and the crib would be ruled out.)

</details>

**Exercise 4.** Let $\pi = (A\,B\,C)(D\,E)$ and $\sigma = (A\,D)$. Compute $\sigma \pi \sigma^{-1}$ and check Theorem 3.

<details markdown="1">
<summary>Answer</summary>

Replace each letter in the cycles of $\pi$ by its image under $\sigma$: $(D\,B\,C)(A\,E)$. The cycle structure is still one 3-cycle and one 2-cycle.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- Enigma encrypts letter $i$ with $E_i = S^{-1} R_i^{-1} U R_i S$; rotors step before each key press, with double stepping.
- The reflector gives $E_i^2 = \mathrm{id}$ (convenient to operate) and $E_i(x) \ne x$ (a weakness for placing cribs).
- The key space is about $2^{67}$, but conjugation preserving cycle structure lets the plugboard be ignored, and the operating procedure produced predictable plaintext.

</div>

## References

- M. Rejewski. "An Application of the Theory of Permutations in Breaking the Enigma Cipher". *Applicationes Mathematicae* 16(4), 1980.
- D. Kahn. *Seizing the Enigma*, Houghton Mifflin, 1991.
- F. L. Bauer. *Decrypted Secrets: Methods and Maxims of Cryptology*, 4th ed., Springer, 2007.
- A. Stripp, F. H. Hinsley (eds.). *Codebreakers: The Inside Story of Bletchley Park*, Oxford University Press, 1993.
