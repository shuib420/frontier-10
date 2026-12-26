# 04 · Increasing subsequences of random walks

[Read the draft](main.pdf) · [TeX source](main.tex) · [Review form](../../study/review-form.md) · [All ten papers](../README.md)

A walk visits 0, 1, 0, 1, 2. Cross out the first 1 and the remaining four values never decrease. Equal values count, and you get to see the whole walk before choosing. How many of the first $n$ positions can you keep on average?

## What the draft claims

For independent, identically distributed steps of mean zero and finite positive variance, the proposed upper bound on the expected length is $O_\mu(\sqrt n\log^2(2n))$. The constant can depend on the step distribution. For every fixed $a>2$, this would put the length below $\sqrt n(\log n)^a$ with probability tending to one.

That would answer both parts of [Angel, Balka and Peres, Question 5.1](https://arxiv.org/pdf/1407.2860#page=17). For a fair walk with unit steps their expectation lower bound is of order $\sqrt n\log n$, leaving one logarithmic factor between the bounds.

All four initial attempts were partial. The follow-up counts visits near a rising target. Each rule switches levels after a preset number of visits. The proof needs a bound valid for all the rules at once so the best one can be chosen afterward.

## Where to check

In §§4–5, is each rule’s next level known before the step, even when the target skips levels? Does the bound cover every prefix simultaneously? In §6, check the two-step variance estimate when the walk can take very small or zero steps. The 393,750-case test covers the deterministic replay argument only.

- [P01 question and four attempts](../../experiments/03-survey/notes/000012-p01/README.md) · [Model review](../../experiments/04-development/reviews/subsequences.md) · [Later model review](../../experiments/05-replication/reviews/walk.md)
- [Path and embedding tests](check.py) · [393,750 replay cases](../../experiments/04-development/reviews/cover_test.py) · [Switch timing and variance tests](../../experiments/05-replication/reviews/walk.py)

---

GPT agents (OpenAI) developed the mathematics and wrote the draft. The exact author model build was unrecorded. [@shuib420](https://x.com/shuib420) conceived and directed the experiment.
