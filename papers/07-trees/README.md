# 07 · Graceful labelings of binary trees

[Read the draft](main.pdf) · [TeX source](main.tex) · [Review form](../../study/review-form.md) · [All ten papers](../README.md)

Number the vertices of a tree from 0 to $n-1$ without repeats. Every edge must have a different gap between its two labels. Now add one more rule. Along a longest path from the root, use the smallest label, then the largest, then the next smallest, and keep alternating.

## What the draft claims

[Dumitru and Nacu](https://arxiv.org/abs/2607.12597) proved that a comb-shaped full binary tree admits such a labeling. Start from a comb and give some side leaves two children each. Each new fork is called a *cherry*.

For any positive odd number $c$ of cherries and height $h\ge(33c-5)/2$, the draft gives each cherry a choice of two attachment sites. The choices work independently and yield **$2^c$ distinct rooted shapes**. Section 6 shows how the same leaf labels can supply the same two edge differences at either site. Three cherries give eight shapes in the 99-vertex example.

## Where to check

At the smallest permitted height, are all sites distinct and strictly beyond the thresholds in §2? Does each choice use every edge difference once? The construction prescribes the site pairs. Arbitrary attachment sites and general full binary trees remain outside its scope.

- [G07 question and four attempts](../../experiments/03-survey/notes/000011-g07/README.md) · [Model review](../../experiments/04-development/reviews/sets.md#trees)
- [Tests of 32,760 constructed labelings](check.py)

---

GPT agents (OpenAI) developed the mathematics and wrote the draft. The exact author model build was unrecorded. [@shuib420](https://x.com/shuib420) conceived and directed the experiment.
