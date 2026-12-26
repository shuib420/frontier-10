# 08 · Square-free graphs on a binary cube

[Read the draft](main.pdf) · [TeX source](main.tex) · [Review form](../../study/review-form.md) · [All ten papers](../README.md)

Connect two binary strings when they differ in exactly one position. How many edges can you keep without completing a square? Group the positions into blocks and require that swapping any two positions within a block leaves the chosen edges unchanged.

## What the draft claims

If every block has at least two positions, the draft gives a maximum of **half the edges**. With two blocks of size two, it counts 48 labeled ways to reach that maximum. For two equal blocks of size $m$, the proposed count grows as $\Theta((3+\sqrt5)^{m/2})$.

Keeping alternate layers already gives half the edges. The draft counts all maximizers for two blocks by encoding them with two binary words. A separate estimate bounds excess density in terms of how often swapping directions changes edge choices. [Erdős problem 86](https://www.erdosproblems.com/86) asks about arbitrary graphs on the cube and remains unresolved here.

## Where to check

In §2, does each compatible pair of words give a different labeled graph, and does every maximizer appear? In §1, check the special case of one singleton block. The maximum density then rises to $1/2+1/(2n)$ for an $n$-dimensional cube. Section 4 leaves open whether the weighted mismatch rate must be small.

- [E86 in the unused packet](../../experiments/03-survey/unused/w3.lock.json#L17) · [Development plan](../../experiments/04-development/PLAN.md). E86 first received an attempt during follow-up.
- [Model review](../../experiments/04-development/reviews/geometry.md#cube-graphs) · [Small graph and word-pair counts](check.py)

---

GPT agents (OpenAI) developed the mathematics and wrote the draft. The exact author model build was unrecorded. [@shuib420](https://x.com/shuib420) conceived and directed the experiment.
