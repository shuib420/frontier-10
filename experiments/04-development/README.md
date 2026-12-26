# Manuscript development and review

[All experiments](../) · [Survey](../03-survey/) · [Study](../../study/main.pdf) · [Next stage · Replication](../05-replication/)

The [development plan](PLAN.md) selected ten topics. Two manuscripts already existed and eight more followed. All ten appear in the collection. The final [study](../../study/main.pdf) combines the methods report and thesis originally planned as separate works.

The 25-question limit applied to the survey. Its [original labels](../03-survey/attempts.csv) and [earlier study](https://github.com/shuib420/frontier-10/blob/c6568691b4beb931e478c6abf2f3a8a709eae653/papers/study/main.pdf) remain available. Six research targets and one control continued into manuscripts. The remaining topics came from the literature pilot and an unused survey packet. Paper 09 uses control C03 to ask a different question.

## Comparison trial

Eight model readers each judged eight comparisons. Did the supplied statement imply the claim? All 64 judgments agreed with the key. The trial supplied the comparison, so it did not test whether readers could find the relevant prior work themselves.

[Protocol](trial/PROTOCOL.md) · [Reader instructions](trial/BRIEF.md) · [Items and counterexamples](trial/items.json) · [Answer key](trial/key.json) · [Reader responses](trial/) · [Scores](trial/ratings.csv) · [Computed results](outcomes.json)

## Where to challenge each result

| Paper and source | Evidence | Most important question for a referee |
|---|---|---|
| [01 · Friedman urn](../../papers/01-urn/) · [Pilot A](../02-literature/blind/A/body.md) | [Review](../03-survey/reviews/urn.md) · [Numerical enclosures](../../papers/01-urn/explainer/certificate.md) | Does an earlier stopping-time result already cover the same starting condition and event? |
| [02 · Gaussian shells](../../papers/02-shells/) · [P06](../03-survey/notes/000002-p06/) | [Analytic review](../03-survey/reviews/shells.md) | Does partial removal of the Gaussian smoothing give an estimate uniform in radius for each fixed dimension? Keep the example for arbitrary mixtures separate from the optimizer. |
| [03 · Entropy](../../papers/03-entropy/) · [Pilot H](../02-literature/blind/H/body.md) | [Review](reviews/analysis.md) · [Test](../../papers/03-entropy/check.py) | Check the extra cost at exact central levels and the recovery of the individual laws. A signed-tail comparison already appears in earlier work. |
| [04 · Increasing subsequences](../../papers/04-subsequences/) · [P01](../03-survey/notes/000012-p01/) | [Review](reviews/subsequences.md) · [Test](../../papers/04-subsequences/check.py) · [Additional test](reviews/cover_test.py) | Are the replay rules predictable and simultaneous, and is the two-step variance estimate valid after embedding? |
| [05 · Reinforced walks](../../papers/05-reinforcement/) · [P09](../03-survey/notes/000017-p09/) | [Review](reviews/analysis.md) · [Test](../../papers/05-reinforcement/check.py) | Is the uniform spatial estimate justified for all intervals, including those chosen after observation? The limiting profile could vanish. |
| [06 · Projection counts](../../papers/06-parity/) · [G10](../03-survey/notes/000005-g10/) | [Review](reviews/geometry.md) · [Test](../../papers/06-parity/check.py) | Does the proof isolate every exceptional dilation? At base two, a special choice gives infinitely many odd directions. |
| [07 · Tree labelings](../../papers/07-trees/) · [G07](../03-survey/notes/000011-g07/) | [Review](reviews/sets.md) · [Test](../../papers/07-trees/check.py) | Verify strict separation and lower bounds for the smallest admissible height. The checker now rejects equality. |
| [08 · Cube graphs](../../papers/08-cube/) · [E86](../03-survey/unused/w3.lock.json) | [Review](reviews/geometry.md) · [Test](../../papers/08-cube/check.py) | Are all labeled maximizers counted and the singleton cases separated? Distinguish a directional stability estimate from a global one. |
| [09 · Distinct differences](../../papers/09-differences/) · [C03](../03-survey/notes/000024-c03/) | [Review](reviews/sets.md) · [Test](../../papers/09-differences/check.py) | Verify the classification for triples and the role of proper subfamilies in equality cases. The general diversity condition remains essential. |
| [10 · Blocking sets](../../papers/10-planes/) · [E1159](../03-survey/notes/000021-e1159/) | [Review](reviews/sets.md) · [Test](../../papers/10-planes/check.py) | Check the simultaneous deletion bound when many witnesses share a point. The minimum multiplicity is an integer. |

## What was fixed and what changed

- [2b6427b](https://github.com/shuib420/frontier-10/commit/2b6427b) records the budget after initial dispatch. Topic selection is adaptive. There is no claim of prospective registration for the mathematics.
- [7cd3f0a](https://github.com/shuib420/frontier-10/commit/7cd3f0a) fixes the eight pairs of implication tasks and the answer key before eliciting responses.
- [ef2f6c8](https://github.com/shuib420/frontier-10/commit/ef2f6c8) and [12ad8e2](https://github.com/shuib420/frontier-10/commit/12ad8e2) preserve the mathematical drafts for comparison with the [review reports](reviews/). Line numbers belong to those drafts. The final pass clarified scope, attribution and exceptional cases and tightened tests.
- [819a158](https://github.com/shuib420/frontier-10/commit/819a158) preserves the eight raw responses before scoring. The [joined rows](trial/ratings.csv) include all 64 judgments. All readers reported 100 percent confidence. This small, selected set does not establish calibration on harder examples.

Four fresh model review contexts covered the eight new manuscripts. Eight separate model contexts completed the short reader task. All model activity for this follow-up was supervised within the session. We did not record a total token or dollar cost. No new model generation is required to replay the data.

Run `python3 -IS experiments/04-development/summarize.py` from the repository root to compare the reconstructed tables with the saved results. The [script](summarize.py) reads the [geometry pilot](../01-geometry/), [literature pilot](../02-literature/), [survey](../03-survey/) and comparison trial separately.
