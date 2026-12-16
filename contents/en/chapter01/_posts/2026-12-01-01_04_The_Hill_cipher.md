---
layout: post
title: "The Hill cipher and known-plaintext attacks"
chapter: '01'
order: 4
lang: en
categories:
- chapter01
excerpt: "The Hill cipher encrypts blocks of letters by matrix multiplication modulo 26; it hides single-letter frequencies but is a linear map, so a few plaintext–ciphertext pairs recover the key."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- encrypt and decrypt with the Hill cipher using a $2 \times 2$ matrix;
- prove that a matrix is invertible modulo 26 if and only if its determinant is coprime to 26, and compute the inverse;
- count the valid keys of the $2 \times 2$ Hill cipher;
- recover the key from two plaintext–ciphertext block pairs (KPA) and from two oracle queries (CPA);
- explain why linearity is a fatal weakness for a cipher.

</div>

## Opening Problem

To erase single-letter frequencies, Lester Hill proposed in 1929 grouping $m$ letters into a vector and multiplying by a key matrix $K \in \mathbb{Z}_{26}^{m \times m}$. Mixing letters together (diffusion) destroys monogram statistics—yet the Hill cipher falls into an even sharper algebraic trap.

**Question:** When is a matrix $K$ invertible over $\mathbb{Z}_{26}$, and why do just $m$ linearly independent known plaintext–ciphertext blocks let a KPA adversary recover $K$ completely?

## Intuition and Exploration

The Hill cipher is the first true step toward modern **block ciphers**: transforming an entire block of characters simultaneously via linear algebra. Precisely because $c = Km \bmod 26$ is purely linear with no nonlinear layer, solving a linear system over $\mathbb{Z}_{26}$ immediately exposes the entire key.

## Formal Definitions and Main Results

### Encryption by matrices

Lester Hill published this cipher in 1929. The idea: instead of substituting letter by letter, transform a whole **block** of $n$ letters at once, so that each cipher letter depends on every plain letter of the block.

<div class="textbook-definition" markdown="1">
**Definition 1 (Hill cipher).** Choose a block size $n$. The key is a matrix $K \in \mathbb{Z}_{26}^{n \times n}$ invertible modulo 26. Split the plaintext into blocks of $n$ letters, viewing each block as a column vector $p \in \mathbb{Z}_{26}^n$ (pad with X at the end if needed). Encryption and decryption:

$c = K p \bmod 26, \qquad p = K^{-1} c \bmod 26.$
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1.** A square matrix $K$ with entries in $\mathbb{Z}_{26}$ has an inverse modulo 26 if and only if $\gcd(\det K, 26) = 1$. Then $K^{-1} \equiv (\det K)^{-1} \operatorname{adj}(K) \pmod{26}$. For $n = 2$:

$K = \begin{pmatrix} a & b \\ c & d \end{pmatrix} \;\Rightarrow\; K^{-1} \equiv (ad - bc)^{-1} \begin{pmatrix} d & -b \\ -c & a \end{pmatrix} \pmod{26}.$
</div>

<div class="textbook-proof" markdown="1">
**Proof.** The identity $K \operatorname{adj}(K) = (\det K) I$ holds over the integers, hence modulo 26. If $\det K$ is invertible modulo 26 (i.e. $\gcd(\det K, 26) = 1$, Lesson 00.05), multiplying both sides by $(\det K)^{-1}$ gives $K \cdot (\det K)^{-1}\operatorname{adj}(K) \equiv I$. Conversely, if some $K'$ has $K K' \equiv I$, taking determinants gives $\det K \cdot \det K' \equiv 1 \pmod{26}$, so $\det K$ is invertible modulo 26.
</div>

<div class="textbook-example" markdown="1">
**Example 1.** $K = \begin{pmatrix} 3 & 3 \\ 2 & 5 \end{pmatrix}$, $\det K = 15 - 6 = 9$, $\gcd(9, 26) = 1$. Since $9 \cdot 3 = 27 \equiv 1$, $9^{-1} \equiv 3$, so

$K^{-1} \equiv 3 \begin{pmatrix} 5 & -3 \\ -2 & 3 \end{pmatrix} = \begin{pmatrix} 15 & -9 \\ -6 & 9 \end{pmatrix} \equiv \begin{pmatrix} 15 & 17 \\ 20 & 9 \end{pmatrix} \pmod{26}.$

Encrypting "HELP": block HE $= (7, 4)$ gives $(3 \cdot 7 + 3 \cdot 4,\ 2 \cdot 7 + 5 \cdot 4) = (33, 34) \equiv (7, 8)$ = HI; block LP $= (11, 15)$ gives $(78, 97) \equiv (0, 19)$ = AT. Ciphertext "HIAT". Decrypting HI: $K^{-1}(7, 8) = (15 \cdot 7 + 17 \cdot 8,\ 20 \cdot 7 + 9 \cdot 8) = (241, 212) \equiv (7, 4)$ = HE.
</div>

#### How many keys?

By the Chinese remainder theorem, $K$ is invertible modulo 26 if and only if it is invertible modulo 2 and modulo 13. The number of invertible $2 \times 2$ matrices over the field $\mathbb{F}_q$ is $(q^2 - 1)(q^2 - q)$: the first column is any nonzero vector, the second is not a multiple of the first. For $q = 2$ this is 6, for $q = 13$ it is $168 \cdot 156 = 26{,}208$. So the $2 \times 2$ Hill cipher has $6 \cdot 26{,}208 = 157{,}248$ keys, about $2^{17}$, few enough to search exhaustively. For larger $n$ the number of keys grows fast (about $26^{n^2}$), but as the next section shows, key size does not save the Hill cipher.

### Frequencies hidden, but linear

In the Hill cipher the same plain letter can become different cipher letters depending on its neighbour, so single-letter frequency analysis no longer works well (bigram frequencies still leak for $n = 2$). The real weakness is elsewhere.

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Known-plaintext attack).** Suppose the adversary knows $n$ block pairs $(p^{(1)}, c^{(1)}), \dots, (p^{(n)}, c^{(n)})$ encrypted under the same key $K$, and the matrix $P = [p^{(1)} \cdots p^{(n)}]$ (plain blocks as columns) is invertible modulo 26. Let $C = [c^{(1)} \cdots c^{(n)}]$. Then $K \equiv C P^{-1} \pmod{26}$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Each column satisfies $c^{(j)} = K p^{(j)}$, so putting the columns together gives $C \equiv K P$. Multiplying both sides on the right by $P^{-1}$ gives $K \equiv C P^{-1}$.
</div>

<div class="textbook-example" markdown="1">
**Example 2.** The adversary knows that the plaintext "ATTACKATDAWN" has ciphertext "FRFMKCFRJGBF". The first two blocks: AT $= (0, 19) \mapsto$ FR $= (5, 17)$ and TA $= (19, 0) \mapsto$ FM $= (5, 12)$. We have

$P = \begin{pmatrix} 0 & 19 \\ 19 & 0 \end{pmatrix}, \quad C = \begin{pmatrix} 5 & 5 \\ 17 & 12 \end{pmatrix}, \quad \det P = -361 \equiv 3 \pmod{26}.$

$3^{-1} \equiv 9$, so $P^{-1} \equiv 9 \begin{pmatrix} 0 & -19 \\ -19 & 0 \end{pmatrix} = \begin{pmatrix} 0 & -171 \\ -171 & 0 \end{pmatrix} \equiv \begin{pmatrix} 0 & 11 \\ 11 & 0 \end{pmatrix}$. Check: $19 \cdot 11 = 209 = 8 \cdot 26 + 1$. Finally

$K \equiv C P^{-1} = \begin{pmatrix} 55 & 55 \\ 132 & 187 \end{pmatrix} \equiv \begin{pmatrix} 3 & 3 \\ 2 & 5 \end{pmatrix} \pmod{26},$

exactly the key of Example 1.
</div>

If the first plain blocks give a non-invertible $P$ (even determinant or divisible by 13), the adversary tries another pair of blocks; the lab function `recover_key` does exactly that.

**With CPA it is even easier.** The adversary has "BAAB" encrypted: block BA $= (1, 0)$ gives the first column of $K$, block AB $= (0, 1)$ the second. With the $K$ of Example 1 the ciphertext is "DCDF": first column $(3, 2)$, second $(3, 5)$. No inverse needed at all.

<div class="textbook-statement" markdown="1">
**Design lesson.** A cipher whose encryption is a linear (or affine) map of the plaintext is broken by linear algebra with just a few plaintext–ciphertext pairs, however large the key. Modern block ciphers therefore always include a **nonlinear** component: the S-boxes of DES and AES (Chapter 05). Linear cryptanalysis (Lesson 05.06) measures how "close to linear" a block cipher is.
</div>

## Worked Examples and Computation

### Practice with the lab

~~~python
from lab01_hill_kpa import inv2_mod, hill_encrypt, hill_decrypt, recover_key

K = [[3, 3], [2, 5]]
print(inv2_mod(K))                     # [[15, 17], [20, 9]]
print(hill_encrypt("HELP", K))         # 'HIAT'
known = "ATTACKATDAWN"
print(recover_key(known, hill_encrypt(known, K)))   # [[3, 3], [2, 5]]
~~~

The test suite checks `inv2_mod` against `sympy.Matrix(K).inv_mod(26)`.

## Applications

Although the bare Hill cipher breaks instantly under KPA, matrix multiplication over finite fields thrives inside **AES**: the `MixColumns` layer is a $4 \times 4$ MDS matrix multiplication over $\mathrm{GF}(2^8)$ providing optimal diffusion, sandwiched between nonlinear `SubBytes` layers to block linear algebra attacks.

## Exercises and Extensions

### Tier 1: Computational

**Exercise 1.** Check whether $K = \begin{pmatrix} 3 & 3 \\ 2 & 5 \end{pmatrix}$ is invertible over $\mathbb{Z}_{26}$, and compute $K^{-1} \bmod 26$.

<details markdown="1">
<summary>Solution</summary>

$\det(K) = 3 \cdot 5 - 3 \cdot 2 = 9$. Since $\gcd(9, 26) = 1$, $K$ is invertible. Because $9^{-1} \equiv 3 \pmod{26}$ ($9 \cdot 3 = 27 \equiv 1$), we obtain $K^{-1} \equiv 3 \begin{pmatrix} 5 & -3 \\ -2 & 3 \end{pmatrix} \equiv \begin{pmatrix} 15 & 17 \\ 20 & 9 \end{pmatrix} \pmod{26}$.

</details>

### Tier 2: Conceptual

**Exercise 2.** For a $2 \times 2$ key matrix $K$ over $\mathbb{Z}_{26}$, why is $\det(K) \ne 0$ not sufficient for decryption?

<details markdown="1">
<summary>Solution</summary>

$\mathbb{Z}_{26}$ is a ring, not a field ($26 = 2 \cdot 13$). Thus $\det(K)$ has a multiplicative inverse mod $26$ if and only if $\gcd(\det(K), 26) = 1$, i.e., $\det(K)$ is divisible by neither $2$ nor $13$.

</details>

### Tier 3: Analytical & Proofs

**Exercise 3.** Suppose a KPA attacker observes $m_1 = (1, 0)^\top \mapsto c_1 = (5, 8)^\top$ and $m_2 = (0, 1)^\top \mapsto c_2 = (17, 3)^\top$ for a $2 \times 2$ Hill cipher. Recover $K$ without inverting a matrix.

<details markdown="1">
<summary>Solution</summary>

Forming $M = [m_1 \; m_2] = I_2$ and $C = [c_1 \; c_2] = \begin{pmatrix} 5 & 17 \\ 8 & 3 \end{pmatrix}$, we have $C = K M = K I_2 = K$, so $K = \begin{pmatrix} 5 & 17 \\ 8 & 3 \end{pmatrix}$.

</details>

### Tier 4: Comparative & Critical Thinking

**Exercise 4.** Why does an $m \times m$ Hill cipher conceal monogram frequencies yet fail completely under a chosen-plaintext attack (CPA), even for large $m$?

<details markdown="1">
<summary>Solution</summary>

Encryption is purely linear and deterministic: $E_K(0) = 0$ is fixed and $E_K(m_1 + m_2) = E_K(m_1) + E_K(m_2) \pmod{26}$. A CPA adversary simply queries the $m$ standard basis vectors $e_1, \dots, e_m$ to read off all $m$ columns of $K$ directly.

</details>

### Tier 5: Exploratory

**Exercise 5.** Look up the MDS (Maximum Distance Separable) matrix used in AES's `MixColumns` step (Chapter 05) and explain how combining a Hill-style linear map with a nonlinear S-box delivers both diffusion and resistance to linear attacks.

**Additional Practice.**

**Exercise 1.** Find the inverse modulo 26 of $\begin{pmatrix} 2 & 3 \\ 1 & 4 \end{pmatrix}$.

<details markdown="1">
<summary>Answer</summary>

$\det = 5$, $5^{-1} \equiv 21$ ($5 \cdot 21 = 105 = 4 \cdot 26 + 1$). $21 \begin{pmatrix} 4 & -3 \\ -1 & 2 \end{pmatrix} = \begin{pmatrix} 84 & -63 \\ -21 & 42 \end{pmatrix} \equiv \begin{pmatrix} 6 & 15 \\ 5 & 16 \end{pmatrix}$. Check: the product with the original matrix is $\begin{pmatrix} 27 & 78 \\ 26 & 79 \end{pmatrix} \equiv I$.

</details>

**Exercise 2.** Why can $\begin{pmatrix} 2 & 4 \\ 1 & 3 \end{pmatrix}$ not be used as a key? Find two different plain blocks with the same ciphertext.

<details markdown="1">
<summary>Answer</summary>

$\det = 2$, not coprime to 26. Block $(13, 0)$ gives $(26, 13) \equiv (0, 13)$, and block $(0, 13)$ gives $(52, 39) \equiv (0, 13)$: the blocks NA and AN both become AN, so decryption is not unique.

</details>

**Exercise 3.** Decrypt "HIAT" with the key of Example 1 (do the second block by hand).

<details markdown="1">
<summary>Answer</summary>

AT $= (0, 19)$: $K^{-1}(0, 19) = (17 \cdot 19,\ 9 \cdot 19) = (323, 171) \equiv (11, 15)$ = LP. Plaintext "HELP".

</details>

**Exercise 4.** How many known plaintext letters, at least, does the $3 \times 3$ Hill cipher need for the key to be recovered with Theorem 2?

<details markdown="1">
<summary>Answer</summary>

Three independent blocks (an invertible $P$), so at least 9 letters; in practice a few more blocks may be needed if the first three give a $P$ singular modulo 2 or 13.

</details>

**Exercise 5.** Combine the Hill cipher with a shift: $c = Kp + v \bmod 26$ (a block affine cipher). How many blocks does a KPA adversary need to break it for $n = 2$?

<details markdown="1">
<summary>Answer</summary>

Three blocks: take differences $c^{(j)} - c^{(1)} = K (p^{(j)} - p^{(1)})$ for $j = 2, 3$ to eliminate $v$ and find $K$ as in Theorem 2, then $v = c^{(1)} - K p^{(1)}$. Adding a shift vector does not remove the affine structure.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- Hill cipher: $c = Kp \bmod 26$ with $K$ invertible, i.e. $\gcd(\det K, 26) = 1$; there are $157{,}248$ keys of size $2 \times 2$.
- It hides single-letter frequencies but is a linear map: $n$ independent block pairs give $K = CP^{-1}$; with CPA, encrypting unit vectors suffices.
- Modern block ciphers need a nonlinear component.

</div>

## References

- L. S. Hill. "Cryptography in an Algebraic Alphabet". *The American Mathematical Monthly* 36(6), 1929.
- D. R. Stinson, M. B. Paterson. *Cryptography: Theory and Practice*, 4th ed., CRC Press, 2018, Sections 2.1.6 and 2.2.5.
- C. Paar, J. Pelzl. *Understanding Cryptography*, Springer, 2010, Chapter 1.
