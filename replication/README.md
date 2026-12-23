# What changed when we showed readers the earlier result?

[Section 8 of the study](../papers/study/main.pdf#page=33) · [Scored results](results.json) · [Run limits](BOUND.md)

This is a bounded follow-up to an exploratory study. The operators knew the original results. The protocols were committed locally before scored inference for their respective tasks. The commits document the order of changes and are not an independent timestamped registration. None of the editorial headlines in the release was shown to participants.

## Read the evidence in order

| Commit | Record |
|---|---|
| f846a31 | Limits and correction. All 20 old reference entries across four files began with an answer to the original question. |
| 9e289ee | [Offline design](budget/PROTOCOL.md), [tree instances](budget/cases.py), scheduler and scoring criteria |
| c884348 | [Disclosure protocol](trial/PROTOCOL.md), [items](trial/sources.json), counterbalanced packets and key |
| 536ad87, 717795c, c8707c8 | First ratings for each batch before that batch received its second packet |
| e0b2177 | Three fresh model reports, exact urn calculation, walk and shell diagnostics, and two manuscript edits |
| b2f67fc | Second ratings for all eight readers |
| 9f2fb7f | Hosted comparison packets and [timing records](readers.tsv) |
| 09a71f2 | [Local ledger](budget/local.jsonl) preserved before joint scoring |

## Three different questions

**Does a prior result change perceived novelty?** In the [trial directory](trial/), pair firstN.json with aN.tsv, then nextN.json with bN.tsv by opaque item ID and reader N. Each reader read its own assigned files. The reader brief, summarized here, asked a mathematically informed reader to assume correctness, assess the probability (0–100) of going beyond all prior results, decide whether to share the claim as new research (1 or 0), and explain the answer in one sentence. On the second pass the reader reassessed the same claims with any added information. Readers could see their own earlier assessments. The operator did not supply other readers' answers, the scoring key, or author identities for the new work. Filesystem isolation was not enforced.

All 64 pairs came back. On old consequences the change in the full comparison condition relative to rereading was −43.875 percentage points. The same comparison gave +16.25 on four proposed advances over specific benchmarks. The latter have no verified global novelty labels. A change in subjective confidence does not establish accuracy.

**Does the comparison judgment survive a change of model and answer order?** Read calN.json and zN.tsv for the four additional hosted contexts. The input evidence was the same for 32 comparisons, with different formats and reasoning budgets. Hosted readers got 32 right. The small local model got 16 right on the matched subset. When both answer orders were tested locally, it chose B in 60 out of 64 calls and got just one comparison right in both orders. This pilot found strong position sensitivity under forced single-token output. It cannot separate model family from size, prompting, deliberation or grouping. The eight-reader novelty study has not itself been repeated across families.

**What does “better” mean at equal token cost?** One long attempt per task produced more valid rows, 31 to 23. Four short attempts covered more tasks, 6 to 3, and produced more distinct witnesses, 11 to 7. At matched row counts, the long attempts yielded 13 correct rows to 23. The full-run headline reverses again. The permutation baseline enforces distinct labels by construction. It is a calculated expectation at matched proposal counts, with no assumption that compute costs match. The ten tasks reuse five shapes and were selected for feasibility.

## What was checked

| Manuscript | New assessment | Separate calculation | Main unresolved question |
|---|---|---|---|
| 04 | [Walk](reviews/walk.md) | [Replay and variance tests](reviews/walk.py) | Uniform estimates when the optimizer has seen the entire path |
| 01 | [Urn](reviews/urn.md) | [Rational enclosure from printed tables](reviews/urn.py) | Scope of earlier first-passage results |
| 02 | [Shells](reviews/shells.md) | [Radial density diagnostic](reviews/shells.py) | Which sharpness examples apply to actual optimizers? |

Each reviewer received the respective manuscript without the earlier reports. Their conclusions are AI judgments. [Specialist review form](specialist-review.md) · [Earlier Lean checks and their scope](LEAN.md)

## Reproduction and costs

Run `python3 -IS replication/score.py` from the repository root to check the assignments, row grammar, solutions by enumeration, paired readings, recorded times and every value in results.json. The main [replay](../tools/verify_collection.py) includes this check and the three diagnostics. It does not start inference. The original model binary is not redistributed.

The local run on 23 December UTC (24 December in Hong Kong) used 114 scored calls and 474.84 seconds. Inputs and outputs totaled 13,832 and 9,124 tokens. The log records the model digest, engine, seeds, wall times and CPU totals. Hardware initialization and an incompatible option failed before the CPU-only run. Two successful preflights checked format. After freezing the ledger we fixed the scoring assertion for the engine's single-token timing format. No answer changed. No scored failures or retries occurred locally.

The 23 hosted intervals total 644 seconds with overlap. Three were for mathematical review, sixteen for the two reader stages and four for categorical calibration. A requested GPT-5.5 session failed before reading the walk paper. A supported fresh context performed the review. Operator work included material selection, prompt design, running and checking scripts, handling the startup failures, editing and typesetting. The available records do not contain hosted token use, human time, monetary cost or energy. No paid API purchase or new model download was made. Earlier work and preflight are outside the measured local total.
