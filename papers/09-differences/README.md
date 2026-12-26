# 09 · Distinct differences near a full star

[Read the draft](main.pdf) · [TeX source](main.tex) · [Review form](../../study/review-form.md) · [All ten papers](../README.md)

Choose a family of $k$-element sets so every two overlap. For each ordered pair, remove the elements of the second set from the first and count each distinct remainder once, including the empty set. Does taking every set through one fixed point, a *full star*, give the most remainders?

## What the draft claims

[Frankl, Kiselev and Kupavskii](https://arxiv.org/abs/2106.05355v2) already gave counterexamples. That made C03 a control in the survey. The follow-up asks exactly when the Hilton–Milner family stops beating the full star. This family adds one set missing the fixed point and keeps only the star members that meet it.

For $k\ge7$, the draft places the switch at **$n=4k-5$** ground points. From there on, it classifies the best nonstars for sufficiently large $k$ under a bound on diversity, the fewest members missing any one point. For triples it gives a separate unrestricted result. The maximum is 26 on seven points, and only full stars win from eight points onward.

## Where to check

Does the [Polcyn–Ruciński classification](https://arxiv.org/abs/1608.06114) justify extending the seven-point census to every larger order? Check which proper subfamilies still tie Hilton–Milner. The large-$k$ result leaves higher-diversity competitors unresolved near the switch.

- [C03 question and four attempts](../../experiments/03-survey/notes/000024-c03/README.md) · [Control review](../../experiments/03-survey/reviews/controls.md) · [Model review of the follow-up](../../experiments/04-development/reviews/sets.md#differences)
- [Original counterexamples](../../experiments/03-survey/checks/witnesses.py) · [Transition tests and triple census](check.py)

---

GPT agents (OpenAI) developed the mathematics and wrote the draft. The exact author model build was unrecorded. [@shuib420](https://x.com/shuib420) conceived and directed the experiment.
