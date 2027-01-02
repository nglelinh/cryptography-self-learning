---
layout: post
title: Introduction
chapter: home
lang: en
order: 1
---

# Cryptography Self-Learning

A bilingual Vietnamese–English undergraduate course on modern cryptography: from classical ciphers and Shannon's information theory, through stream ciphers, block ciphers, hash functions, RSA, and elliptic curves, to digital signatures, TLS and Signal protocols, zero-knowledge proofs, and post-quantum cryptography.

The course balances theory and practice: every construction is built from first principles, proven secure via reduction proofs (in the spirit of Katz–Lindell and Paar–Pelzl), and then attacked hands-on in Python.

## Learning Outcomes

After completing this course, you will be able to:

- formalize the security of a cryptographic scheme as a game between an adversary and a challenger, and read a reduction proof;
- explain the inner workings and vulnerabilities of stream ciphers, block ciphers, modes of operation, hash functions, MACs, and authenticated encryption;
- work fluently with modular arithmetic, groups, finite fields, and elliptic curves well enough to implement RSA, Diffie–Hellman, and ECDSA from scratch;
- implement and break toy versions of real schemes (breaking Vigenère, padding oracle attacks, Pollard rho, Wiener's attack, ECDSA nonce-reuse key recovery, and toy LWE);
- understand the architecture of TLS 1.3 and Signal, and why migrating to post-quantum cryptography is necessary.

## Prerequisites

- First-year undergraduate algebra and arithmetic: integers, modular congruence, matrices, and discrete probability.
- Ability to read basic Python code. Hands-on exercises use Python and SymPy.

## How to Study

The course consists of 16 chapters across 9 parts. Chapters 00 through 12 fit a standard semester; Chapters 13 through 15 serve as self-study extensions. Each chapter includes core lessons plus three closing sections: **Illustration Gallery**, **History**, and **Modern Applications**. Every lesson includes exercises with solutions, and selected lessons include interactive **Visualizations** and short videos.

Start at [Chapter 00: Introduction to Cryptography and Adversary Models]({{ site.baseurl }}/contents/en/chapter00/) or use the language switcher in the header to compare with the Vietnamese edition.
