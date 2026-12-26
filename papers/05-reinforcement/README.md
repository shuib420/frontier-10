# 05 · Local times of a once-reinforced random walk

[Read the draft](main.pdf) · [TeX source](main.tex) · [Review form](../../study/review-form.md) · [All ten papers](../README.md)

A walker chooses a neighboring grid point at random. Once the walker uses an edge, that edge permanently gets more weight in both directions. After watching the whole walk, you can pick any site and any stretch of 100 steps. How many visits to one site could you find in that window?

## What the draft claims

Fix dimension $d\ge2$ and a finite weight $\beta>1$ for used edges. [Bou-Rabee and Peres](https://arxiv.org/pdf/2610.00090#page=12) bounded expected visits to a specified site in a fixed window. The draft bounds the **expected maximum** over all sites in $n$ steps by $O(n^{1/(d+1)})$.

For a walk of $m^{d+1}$ steps, the draft also bounds visits at every site in every window of length $h$ by a constant times $h^{1/(d+1)}+\log^2 m$, with high probability. It then studies how the resulting maps of visit counts change as the grid is rescaled.

## Where to check

In §§2–3, does the probability estimate still apply when the site and time window are chosen after watching the walk? In §4, check why earlier visits fix the directions of first crossings. The limiting map could be zero everywhere. The upper bound on the number of distinct sites sought in P09 and the proposed limit shape remain unresolved.

- [P09 question and four attempts](../../experiments/03-survey/notes/000017-p09/README.md) · [Model review](../../experiments/04-development/reviews/analysis.md#once-reinforced-random-walk)
- [Exact tests of the Green function, crossing signs and square tours](check.py)

---

GPT agents (OpenAI) developed the mathematics and wrote the draft. The exact author model build was unrecorded. [@shuib420](https://x.com/shuib420) conceived and directed the experiment.
