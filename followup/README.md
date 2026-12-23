# What happened after the 25-question study

The [plan](PLAN.md) records an exploratory follow-up to a completed experiment. The user clarified that the limit was about resources and set the final target at ten mathematical manuscripts plus one integrated study. This combines the methods paper and thesis anticipated separately in the original plan. We preserved the [earlier study](https://github.com/shuib420/frontier-10/blob/c6568691b4beb931e478c6abf2f3a8a709eae653/papers/study/main.pdf) and left earlier outcome labels unchanged.

Two existing papers continued into the collection. Eight topics received additional development. All ten designated topics are represented once. We made no substitutions. The earlier restriction to 25 questions still defines the historical packet study. One new topic was taken from an unused packet and one used a control as a starting point for a different theorem.

## Where to challenge each result

| Paper and source | Evidence | Most important question for a referee |
|---|---|---|
| 01 · [Pilot A](../experiment/blind/A/) | [Review](../scale/reviews/urn.md) · [Numerical enclosures](../notes/000001-urn/certificate.md) | Does an earlier stopping-time result already cover the same starting condition and event? |
| 02 · [P06](../notes/000002-p06/) | [Analytic review](../scale/reviews/shells.md) | Does partial removal of the Gaussian smoothing give an estimate uniform in radius for each fixed dimension? Keep the example for arbitrary mixtures separate from the optimizer. |
| 03 · [Pilot H](../experiment/blind/H/) | [Review](reviews/analysis.md) · [Test](../papers/entropy/check.py) | Check the extra cost at exact central levels and the recovery of the individual laws. A signed-tail comparison already appears in earlier work. |
| 04 · [P01](../notes/000012-p01/) | [Review](reviews/subsequences.md) · [Test](../papers/subsequences/check.py) · [Additional test](reviews/cover_test.py) | Are the replay rules predictable and simultaneous, and is the two-step variance estimate valid after embedding? |
| 05 · [P09](../notes/000017-p09/) | [Review](reviews/analysis.md) · [Test](../papers/reinforcement/check.py) | Is the uniform spatial estimate justified for all intervals, including those chosen after observation? The limiting profile could vanish. |
| 06 · [G10](../notes/000005-g10/) | [Review](reviews/geometry.md) · [Test](../papers/parity/check.py) | Does the proof isolate every exceptional dilation? At base two, a special choice gives infinitely many odd directions. |
| 07 · [G07](../notes/000011-g07/) | [Review](reviews/sets.md) · [Test](../papers/trees/check.py) | Verify strict separation and lower bounds for the smallest admissible height. The checker now rejects equality. |
| 08 · [E86](../scale/unused/w3.lock.json) | [Review](reviews/geometry.md) · [Test](../papers/cube/check.py) | Are all labeled maximizers counted and the singleton cases separated? Distinguish a directional stability estimate from a global one. |
| 09 · [C03](../notes/000024-c03/) | [Review](reviews/sets.md) · [Test](../papers/differences/check.py) | Verify the classification for triples and the role of proper subfamilies in equality cases. The general diversity condition remains essential. |
| 10 · [E1159](../notes/000021-e1159/) | [Review](reviews/sets.md) · [Test](../papers/planes/check.py) | Check the simultaneous deletion bound when many witnesses share a point. The minimum multiplicity is an integer. |

## What was fixed and what changed

- [2b6427b](https://github.com/shuib420/frontier-10/commit/2b6427b) records the budget after initial dispatch. Topic selection is adaptive. There is no claim of prospective registration for the mathematics.
- [7cd3f0a](https://github.com/shuib420/frontier-10/commit/7cd3f0a) fixes the eight pairs of implication tasks and the answer key before eliciting responses.
- [ef2f6c8](https://github.com/shuib420/frontier-10/commit/ef2f6c8) and [12ad8e2](https://github.com/shuib420/frontier-10/commit/12ad8e2) preserve the mathematical drafts for comparison with the [review reports](reviews/). Line numbers belong to those drafts. The final pass clarified scope, attribution and exceptional cases and tightened tests.
- [819a158](https://github.com/shuib420/frontier-10/commit/819a158) preserves the eight raw responses before scoring. The [joined rows](trial/ratings.csv) include all 64 judgments. Every judgment agreed with the key. All readers reported 100 percent confidence. This small, selected set does not establish calibration on harder examples.

Four fresh model review contexts covered the eight new manuscripts. Eight separate model contexts completed the short reader task. All model activity for this follow-up was supervised within the session. We did not record a total token or dollar cost. No new model generation is required to replay the data.

The earlier geometry archive in [source](source/) is a subset of the original exercise. Historical file names inside its CSV records refer to that exercise. We retained the ledger and observations and the material for the disputed cut, including the counterexample and correction. The [literature pilot](../experiment/) is a separate experiment.
