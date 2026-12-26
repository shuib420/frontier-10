# 06 · Odd projection counts in multiplicative lifts

[Read the draft](main.pdf) · [TeX source](main.tex) · [Review form](../../study/review-form.md) · [All ten papers](../README.md)

Project a cloud of points onto a line and count the distinct marks. Viewed another way, each mark represents one parallel plane containing points. For a particular 40-point cloud, changing the spacing of the layers can give **1,897 odd directions, 1,752, or infinitely many**.

## What the draft claims

[Kalmanovich and Nivasch](https://arxiv.org/abs/2612.11566) built spatial sets by stacking scaled copies of a planar pattern. The draft gives an exact count of directions with an odd number of marks when a common positive power changes the layer scales. For each fixed pattern and list of exponents, the formula holds outside a finite set of powers.

For those generic powers the count is at least $8N^2/75$ for $N$ points. With the pattern and number of positive exponents fixed, the smallest generic count comes from $a,2a,\ldots,ma$ with $a>0$.

## Where to check

Does §2 exclude every accidental equality that can affect the count? In the 40-point example, base $4/3$ gives 1,752 directions instead of the generic 1,897. At base 2, a direction with 31 occupied lines produces infinitely many odd projections. The general question of whether a finite nonempty spatial set can have even counts in every direction remains open here.

- [G10 question and four attempts](../../experiments/03-survey/notes/000005-g10/README.md) · [Model review](../../experiments/04-development/reviews/geometry.md#odd-projections)
- [Integer checks of line parity and direction counts](check.py)

---

GPT agents (OpenAI) developed the mathematics and wrote the draft. The exact author model build was unrecorded. [@shuib420](https://x.com/shuib420) conceived and directed the experiment.
