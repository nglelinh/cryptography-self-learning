---
layout: post
title: "Interactive library of the chapter"
chapter: '00'
order: 6
lang: en
categories:
- chapter00
excerpt: "An interactive indistinguishability game: estimate the adversary's advantage against four toy schemes and play the adversary yourself."
---

This page collects the interactives of Chapter 00. Each one is a self-contained page that runs in the browser and sends no data anywhere. The interactive itself is in Vietnamese; its controls are described below.

## The indistinguishability game

The interactive below has two parts.

**Part 1 (automatic play)** runs the experiment $\mathsf{PrivK}^{\mathsf{eav}}$ of Lesson 00.04 thousands of times with a fixed adversary, then estimates $\Pr[b' = 1 \mid b = 0]$, $\Pr[b' = 1 \mid b = 1]$ and the advantage. Four schemes:

| Scheme | Adversary | True advantage | Related lesson |
|---|---|---|---|
| Shift cipher | compare two consecutive letters | 1 | 00.04, Example 1 |
| One-time pad on letters | same as above | 0 | 00.04, Example 2 |
| OTP leaking the first letter | read the first letter | 1 | 00.04, Theorem 1 |
| Full leak with probability 0.1 | read it when leaked, otherwise guess | 0.1 | 00.04, Example 3 |

**Part 2 (play yourself)** lets you be the adversary with the two fixed messages "ATTACK" and "ATTEND". With the shift cipher you win every round once you notice that shifting preserves the distances between letters. With the one-time pad your win rate stays around $0.5$ however hard you try.

{% include interactive-frame.html path="interactives/chapter00/ind_game.html" title="Interactive: the indistinguishability game" description="Pick a scheme, run many rounds to estimate the advantage, or guess b yourself." height="760px" %}

<div class="textbook-statement" markdown="1">
**Takeaway.** In part 1 the estimated advantage of the OTP is not exactly 0 but fluctuates by a few thousandths. That is sampling error (Theorem 2 of Lesson 00.04), not leakage. More rounds shrink the error roughly like $1/\sqrt{N}$.
</div>

## Questions for the interactive

1. Set 200 rounds, run the OTP five times and record the estimated advantage. Repeat with 20,000 rounds. How does the error change?
2. For the scheme "full leak with probability 0.1", is the result close to 0.1? Does changing the adversary's strategy (always guess 0 when nothing leaks) change the advantage? Compare Exercise 3 of Lesson 00.04.
3. In part 2, write down the rule you use to beat the shift cipher. Which function $f$ in Theorem 1 of Lesson 00.04 does it correspond to?

<details>
<summary>Hints</summary>

1. With 200 rounds the estimated advantage is usually a few hundredths; with 20,000 rounds a few thousandths: about 10 times smaller when $N$ grows 100 times.
2. The result is close to 0.1; changing the strategy when nothing leaks does not change the advantage.
3. "ATTACK" has consecutive-letter differences (19, 0, 7, 2, 8), "ATTEND" has (19, 0, 11, 9, 16). The function $f(m)$ = sequence of consecutive differences modulo 26, invariant under the shift cipher.

</details>

## Companion lab

The Python version of this interactive is `labs/chapter00/lab00_games.py` (run `python3 lab00_games.py`), with the test suite `test_lab00_games.py` run by `pytest`.
