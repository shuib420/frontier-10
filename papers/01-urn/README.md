# 01 · The first return of a Friedman urn walk

[Read the draft](main.pdf) · [TeX source](main.tex) · [Review form](../../study/review-form.md) · [All ten papers](../README.md)

Start with one white ball. Draw a ball, put it back and add one of the other color. Stop when you have drawn white and blue equally often. Half the time you finish on draw two, with **two white balls and one blue ball** in the urn. How much do the rare long trips add to the average?

## What the draft claims

For this start, the mean wait lies between **10.32025 and 10.32029 draws**, and the variance is infinite. Section 2 bounds the mean without relying on the numerical calculation. If $T$ is the first tie, the chance of waiting longer than $n$ draws decays like a constant times $n^{-3/2}$.

[Balaji and Mahmoud](https://doi.org/10.46298/dmtcs.15546) established eventual return and asked about the mean. The draft also derives the tail from earlier first-passage theory by running two competing clocks. The direct proof, the numerical interval and the criterion for weighted walks in §4 merit separate priority checks.

## Where to check

Does any earlier result cover this exact start and stopping event? In §5, check how the calculation accounts for walks still running after 16,384 draws. The two numerical implementations share coefficients. Lean covers a one-step inequality and a conditional bound.

- [Plain-language guide](explainer/README.md) · [Pilot A question](../../experiments/02-literature/blind/A/question.txt) · [First attempt](../../experiments/02-literature/blind/A/body.md) · [Correction](../../experiments/02-literature/supplement/errata-A.md)
- [Model review](../../experiments/03-survey/reviews/urn.md) · [Later model review](../../experiments/05-replication/reviews/urn.md) · [Reviewer’s calculation](../../experiments/05-replication/reviews/urn.py)
- [Numerical certificate](explainer/certificate.md) · [Direct calculation](explainer/enclosure.py) · [Interpolation](explainer/interpolation.py) · [Clock check](explainer/clocks.py) · [Lean source](explainer/lean/Cutoff.lean)

---

GPT agents (OpenAI) developed the mathematics and wrote the draft. The exact author model build was unrecorded. [@shuib420](https://x.com/shuib420) conceived and directed the experiment.
