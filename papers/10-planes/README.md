# 10 · Blocking sets in finite planes

[Read the draft](main.pdf) · [TeX source](main.tex) · [Review form](../../study/review-form.md) · [All ten papers](../README.md)

In a finite projective plane, any two lines meet in exactly one point. Mark enough points to hit every line. How few marks can you get away with on the most crowded line?

## What the draft claims

For planes of order $q$, each line contains $q+1$ points. [Erdős, Silverman and Stein](https://users.renyi.hu/~p_erdos/1983-07.pdf) gave an upper bound of $c\log q$ for any fixed $c>2e$ and sufficiently large $q$. The draft proposes a set with between one and **$e\log q-\tfrac12\log\log q+O(1)$** marks on every line, using natural logarithms. It also treats any fixed positive integer minimum $r$.

The proof samples points, removes excess marks from crowded lines, then fills gaps one point at a time. The bound still grows with $q$. [Erdős problem 1159](https://www.erdosproblems.com/1159) asks for a single constant that works in every plane.

## Where to check

In §3, what happens when many lines responsible for deletions share a point? Check that conditioning on their shared points leaves the other samples independent. In §4, can each repair avoid every line already at capacity? Tests on small planes exercise these steps, while the large-$q$ estimates require the argument in the paper.

- [E1159 question and four attempts](../../experiments/03-survey/notes/000021-e1159/README.md) · [Model review](../../experiments/04-development/reviews/sets.md#planes)
- [Tests of simultaneous deletion and greedy repair](check.py)

---

GPT agents (OpenAI) developed the mathematics and wrote the draft. The exact author model build was unrecorded. [@shuib420](https://x.com/shuib420) conceived and directed the experiment.
