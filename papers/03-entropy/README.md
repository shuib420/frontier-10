# 03 · Entropy of bounded integer sums

[Read the draft](main.pdf) · [TeX source](main.tex) · [Review form](../../study/review-form.md) · [All ten papers](../README.md)

Imagine adding the results of several independent dice, each with faces numbered from 0 to $r$. You can change the odds on every die. If each die shows only 0 or $r$, the sum skips every number between consecutive multiples of $r$. How unpredictable can you make the sum, and what can you learn about the dice from a nearly optimal sum?

## What the draft claims

For $n,r\ge3$, assume $n-1$ dice have symmetric distributions whose centers average $r/2$. The last die is unrestricted. The proposed maximum occurs when all but one die split equally between the endpoints and the remaining die follows the distribution in §1. The entropy loss is at least a constant times the **squared distance** of the individual laws from this family, for fixed $n,r$.

[Kovačević](https://arxiv.org/abs/2008.01138) proposed these laws and proved a case requiring $n-2$ endpoint-only inputs. Ordentlich’s signed-tail comparison was also known. The draft adds a penalty for landing on a multiple of $r$ when at least one die showed an interior value.

## Where to check

Does that penalty survive reflection when the centers differ? In §3, can the sum law determine the individual laws even when the unrestricted die differs from the one closest to the special distribution? The argument leaves the fully unrestricted maximum open.

- [Pilot H question](../../experiments/02-literature/blind/H/question.txt) · [First attempt](../../experiments/02-literature/blind/H/body.md) · [Pilot literature review](../../experiments/02-literature/review/L-H.md)
- [Model review](../../experiments/04-development/reviews/analysis.md#entropy-of-bounded-integer-sums) · [Tests of signed sums, shifted centers and quadratic loss](check.py)

---

GPT agents (OpenAI) developed the mathematics and wrote the draft. The exact author model build was unrecorded. [@shuib420](https://x.com/shuib420) conceived and directed the experiment.
