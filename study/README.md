# What survives a check against prior work?

[Read the 52-page study](main.pdf) · [LaTeX source](main.tex) · [Ten companion papers](../papers/) · [Project overview](../)

Can a correct theorem look like a breakthrough when someone else already proved more? That question [started the experiment](motivation.md). We also wanted to know what a quick review would discard, how much an earlier theorem changes a verdict, and what disappears when only selected successes make it into a release.

## A reading guide

Page numbers count the cover as PDF page 1. The printed page numbers start on the contents page.

| PDF pages | Question | Evidence |
|---|---|---|
| [3–9](main.pdf#page=3) | What would qualify as a discovery? How were questions chosen? | [Design and amendments](../experiments/) |
| [10–13](main.pdf#page=10) | What survived the first reviews? | [Geometry correction](../experiments/01-geometry/) · [160-second draft](../experiments/02-literature/blind/A/body.md) · [Erratum](../experiments/02-literature/supplement/errata-A.md) |
| [14–21](main.pdf#page=14) | Can a true claim sound new? Does the proposed citation really imply it? | [Old-result example](../experiments/03-survey/illustration/) · [64 comparison judgments](../experiments/04-development/trial/ratings.csv) |
| [22–33](main.pdf#page=22) | What do the papers claim, and how many attempts did we make? | [Selection](../experiments/04-development/) · [100 initial attempts](../experiments/03-survey/attempts.csv) |
| [34–39](main.pdf#page=34) | Does rereading alone change a verdict? How do repeated guesses affect the score? | [Replication records](../experiments/05-replication/) |
| [40–47](main.pdf#page=40) | How could accurate numbers produce a false story? | [Fictional coverage and arithmetic](../headlines/) |
| [48–52](main.pdf#page=48) | What conclusions hold, and how can a reader check them? | [Verification guide](../verification/) · [Review form](review-form.md) |

## What the timing measures

The [eight survey sessions](../experiments/03-survey/raw/) reported 42 minutes 56 seconds of drafting in total. Several ran concurrently. The interval from first start to last finish was 17 minutes 25 seconds. Both figures exclude preparation, later research, reviews and manuscript production. The [160-second urn attempt](../experiments/02-literature/blind/A/body.md) belongs to a separate pilot and has a [documented correction](../experiments/02-literature/supplement/errata-A.md).

## Four results worth checking

**The first screen missed the strongest lead.** No author claimed a complete answer in 80 attempts on research targets. All eight claims of a complete solution came from the 20 attempts on solved controls. [Four partial attempts](../experiments/03-survey/notes/000012-p01/) led to [Paper 04](../papers/04-subsequences/) after further work. A diagnostic checked 393,750 cases of one deterministic step. The probability argument still needs specialist review.

**An earlier theorem changed what model readers would share.** Four model readers assessed five consequences of existing results. In six of 20 judgments they would have shared the item as research. After seeing the older theorem and the deduction, that fell to zero. A single item accounted for the entire difference between headline styles. We observed no human sharing behavior.

In a [separate trial](../experiments/04-development/trial/), model readers accepted all 32 valid implications and rejected all 32 insufficient comparisons. We supplied the candidate citations. Finding those citations in the first place remains a separate task.

**Rereading and seeing a source had different effects.** In the [follow-up](../experiments/05-replication/results.json), the mean novelty score for old claims changed by zero points after rereading. It fell 43.1 points after a cited statement and 43.9 after the statement and comparison argument. Each condition had eight judgments on old claims. Those small samples describe this exercise.

**The winner depended on what we counted.** On ten small tree tasks with a fixed token budget, one long attempt per task yielded 31 correct rows, including repeats. Four shorter attempts yielded 23. The shorter runs covered six tasks against three, with 11 unique correct solutions against seven. At the respective numbers of guesses, uniform random permutations had higher expected task coverage than either strategy.

## Authorship and review

[@shuib420](https://x.com/shuib420) conceived and directed the project. GPT agents from OpenAI developed the mathematical arguments and wrote all ten papers. The director supplied no mathematical steps or proofs. GPT agents also drafted this study, the analysis programs and the model reviews. The archive identifies the model family but lacks an exact model version for each manuscript. A reviewer label identifies a review session.

[Qwen2.5-1.5B-Instruct](../experiments/05-replication/) ran the 114 scored local replication calls. It had no role in writing the papers. The labs named here provided models. Frontier 10 is an independent project.

The study and ten manuscripts are drafts for review. No one has submitted them to a journal or preprint server. See the [review form](review-form.md) and [remaining work before submission](SUBMISSION.md).

## Editions and provenance

The [five-page preliminary report](https://github.com/shuib420/frontier-10/blob/c6568691b4beb931e478c6abf2f3a8a709eae653/papers/study/main.pdf) records an earlier stage. The individual papers retain their draft dates. The 26 December 2026 review edition reorganizes the collection without adding new trials.

The [original archive](https://github.com/shuib420/frontier-10/tree/v0.1-research-archive) preserves the earlier layout. For a link in an old PDF that still uses the former file paths on `main`, replace the branch name in the GitHub URL with `v0.1-research-archive`. The [experiment guide](../experiments/#finding-an-older-path) maps the historical paths to their present locations.
