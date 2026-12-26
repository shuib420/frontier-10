# Can AI discover new mathematics?

**Frontier 10** · An independent experiment by [@shuib420](https://x.com/shuib420) · Review edition 1.0

[Read the collection · 104 pages](Frontier-10-Reader.pdf) · [Download PDF](https://github.com/shuib420/frontier-10/raw/refs/tags/v1.0.0/Frontier-10-Reader.pdf) · [Browse the ten papers](papers/)

We gave AI agents 20 research questions and slipped in five with published answers. Each question got four attempts.

**Eight of the 100 attempts claimed a complete answer. All eight were on the same two solved problems.**

If we'd stopped there, we'd have missed the most interesting case. Four attempts at a question about random walks came up short. With more work, the agents produced [a proposed answer to both parts](papers/04-subsequences/). We still need an independent mathematician to check the proof and someone to establish whether an earlier result already settles it.

We know how easy it is to miss that second step. In [one example](experiments/03-survey/illustration/), we could show a correct upper bound and a machine-checked deduction. Earlier authors had already worked out the **exact count**.

## Explore the project

| Start here | What you'll find |
|---|---|
| [The study](study/) | What we tested, what changed under review and what the evidence supports |
| [Ten papers](papers/) | A guide to each question, manuscript, source, checks and outstanding objections |
| [Five stages of the experiment](experiments/) | Assignments, unsuccessful attempts, corrections, reviewer judgments and recorded costs |
| [By lunchtime](headlines/) | A fictional news cycle in which the same theorem gets a trillion times better in six hours |
| [Reproduce the checks](verification/) | An offline replay of the records, calculations and finite tests |

Ten was the number of drafts we chose to develop. [The selection](experiments/04-development/) included pilot work and a question outside the survey. We have **no independently confirmed discovery** to report.

## Who did what

[@shuib420](https://x.com/shuib420) conceived and directed the experiment. GPT agents from OpenAI developed the mathematics and wrote all ten papers without mathematical steps or proofs supplied by the director. GPT agents also drafted the study, analysis code and model reviews. The records identify [which model families did which work](study/#authorship-and-review).

## Help check the strongest claim

Read [Paper 04](papers/04-subsequences/main.pdf) alongside [Question 5.1 on page 17](https://arxiv.org/pdf/1407.2860#page=17). If a step fails, which one fails first? If the result was already known, which theorem implies it, and how? [Open an issue](https://github.com/shuib420/frontier-10/issues/new) or use the [review form](study/review-form.md).

---

> We set out to demonstrate how easily artificial intelligence could manufacture the appearance of mathematical discovery.
>
> Along the way, we may have made an actual mathematical discovery.
>
> The uncomfortable part is how much work it takes to tell the difference.
