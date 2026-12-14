---
layout: post
title: "Modern applications: getrandom, /dev/urandom and secure seeding"
chapter: '03'
order: 8
lang: en
categories:
- chapter03
excerpt: "The Linux kernel random number generator from entropy sources to ChaCha20, the differences between /dev/random, /dev/urandom and getrandom, the 2020 and 2022 changes, getting random numbers right in Python and other languages, and the dangerous cases: early boot, fork, virtual machine snapshots."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you should be able to:

- describe the architecture of the Linux kernel random number generator;
- explain the differences between /dev/random, /dev/urandom and the getrandom system call, and why the old advice "use /dev/random for keys" no longer holds;
- obtain secure random numbers in Python, Java, JavaScript and Go;
- recognize the situations that break randomness: early boot, fork, restoring virtual machine snapshots.

</div>

## Architecture in the Linux kernel

The Linux kernel generator is a concrete instance of the model of Lessons 02.08 and 03.05:

1. **Collect entropy** from the timing of hardware interrupts, input devices, disks, the RDSEED/RDRAND instructions if present, and a seed saved from the previous boot.
2. **Mix** it into an entropy pool with a hash function. Since Linux 5.17 (2022), this hash is BLAKE2s instead of SHA-1.
3. **Produce output** with a CRNG based on ChaCha20 (since Linux 4.8, 2016): the ChaCha20 key is derived from the entropy pool and reseeded periodically, and after each use the key is replaced to resist backtracking (Definition 2 of Lesson 03.05).

## /dev/random, /dev/urandom and getrandom

The old advice separated two devices: /dev/random "blocks when entropy runs out" and was considered safer, /dev/urandom "never blocks". The theory of Chapter 03 shows that this advice rests on a misunderstanding: a CRNG seeded once with enough entropy (say 256 bits) can produce a large amount of output that still cannot be told apart from random (Lessons 03.02, 03.04). Entropy does not "run out" in that sense.

The real problem only occurs **before** the CRNG has been seeded for the first time, for example right after an embedded device boots (Lesson 02.08, RSA keys sharing factors).

| Interface | Before the CRNG is initialized | After initialization |
|---|---|---|
| /dev/urandom | returns data at once (possibly weak) | secure |
| /dev/random (since Linux 5.6) | blocks | secure, no longer blocks |
| getrandom(buf, len, 0) | blocks | secure |

- **getrandom** was added in Linux 3.17 (2014): it needs no file to be opened (so it still works when file descriptors are exhausted or inside a chroot), and it blocks exactly when it should, that is, until the CRNG is initialized.
- **Linux 5.6 (2020)**: /dev/random no longer blocks once the CRNG is initialized.
- **Linux 5.17–5.18 (2022)**: the entropy pool was rewritten around BLAKE2s, and /dev/random and /dev/urandom behave the same after initialization. On the sg1 machine used for this course (kernel 7.0), /proc/sys/kernel/random/entropy_avail always reports 256: the number is no longer "entropy left" as on old kernels.

## Getting random numbers right

~~~python
import os, secrets

key = secrets.token_bytes(32)          # 256-bit key
token = secrets.token_urlsafe(32)      # token for a password reset URL
otp = secrets.randbelow(10**6)         # uniform 6-digit code
raw = os.getrandom(16)                 # call getrandom directly on Linux
~~~

- **Python**: the secrets module (since 3.6) and os.urandom, os.getrandom. Do not use random.
- **Java**: java.security.SecureRandom. Do not use java.util.Random or Math.random.
- **JavaScript**: crypto.getRandomValues in the browser; crypto.randomBytes in Node.js. Do not use Math.random.
- **Go**: the crypto/rand package. Do not use math/rand.
- **C on Linux**: getrandom; on OpenBSD and macOS: arc4random (OpenBSD has used ChaCha20 for arc4random since 2014).

<div class="textbook-example" markdown="1">
**Example 1 (sampling uniformly from a range).** To get a uniform 6-digit code in $\{0, \dots, 999\,999\}$, "take 4 bytes and reduce modulo $10^6$" is biased: $2^{32} = 4\,294\,967\,296$ is not a multiple of $10^6$, so the residues 0 to $967\,295$ occur $4295$ times and the others $4294$ times. The bias is small (about $2.3 \cdot 10^{-4}$ relative) but unnecessary: secrets.randbelow uses rejection sampling (draw again when the value falls in the leftover part) and gives an exactly uniform distribution.
</div>

## Dangerous situations

- **Early boot.** A service that generates the host's SSH keys on the very first boot, before the CRNG is initialized, can receive weak data if it reads /dev/urandom. getrandom blocks in this case. Current distributions save a seed between boots and use RDRAND or a virtio-rng device for early initialization.
- **Fork.** A user-space CSPRNG (not the kernel's) is copied with its whole state when a process forks; parent and child produce the same sequence. The library must detect the fork and reseed; calling getrandom directly avoids the problem.
- **Restoring virtual machine snapshots.** Restoring the same snapshot several times gives several machines with the same CRNG state. Hypervisors signal this with a VM Generation ID so the kernel reseeds immediately.
- **Containers and embedded devices.** Devices without keyboards, spinning disks or network activity gather entropy very slowly; they need a hardware source or a seed provisioned at manufacturing time.

<div class="textbook-statement" markdown="1">
**In short, for programmers.** Use getrandom (or your language's secure API, which calls it). Do not write your own CSPRNG, do not mix the time or the PID into a seed yourself, do not use the generator of a statistics library. When running in a virtual machine, a container or an embedded device, check how the system is seeded at boot.
</div>

## Exercises

**Exercise 1.** A program reads 32 bytes from /dev/random on a 4.x kernel to generate a key and sometimes hangs for minutes. Explain and propose a fix.

<details>
<summary>Answer</summary>

On kernels before 5.6, /dev/random blocks when the estimated entropy counter gets low, even if the CRNG was initialized long ago. Use getrandom (flags 0): it blocks only before the CRNG is initialized, never afterwards, and is just as secure.

</details>

**Exercise 2.** Compute the bias when generating numbers in $\{0, \dots, 5\}$ (a die) by reducing one random byte modulo 6.

<details>
<summary>Answer</summary>

$256 = 6 \cdot 42 + 4$: faces 0 to 3 occur with probability $43/256 \approx 0.168$, faces 4 and 5 with $42/256 \approx 0.164$. Fix: discard bytes $\ge 252$ and draw again.

</details>

**Exercise 3.** Two virtual machines are restored from the same snapshot, and each immediately generates a 96-bit AES-GCM nonce with a user-space CSPRNG that has not been reseeded. What follows?

<details>
<summary>Answer</summary>

Both machines produce the same nonce. If they share a key, this is nonce reuse in GCM: it leaks the XOR of the two plaintexts (as in the two-time pad, Lesson 02.03) and allows forging authentication tags (Chapter 06).

</details>

## References

- Linux man-pages: getrandom(2), random(4), random(7).
- J. A. Donenfeld. "Random number generator enhancements for Linux 5.17 and 5.18", 2022.
- NIST SP 800-90A Rev. 1, SP 800-90B, SP 800-90C (the recommendations on random bit generation).
- Python documentation: the secrets module.
- N. Heninger et al. "Mining Your Ps and Qs: Detection of Widespread Weak Keys in Network Devices". USENIX Security 2012.
