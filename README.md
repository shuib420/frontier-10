# Frontier 10

**How many mathematical discoveries survive a check against prior work?**

Four model sessions found the same promising bound in statistics. Four also found graph formulas already on page five of the paper that asked the question. A count of successful drafts would have a hard time telling these cases apart.

[Read the study](papers/study/main.pdf) · [Browse the 25 questions](scale/README.md) · [See why we picked them](scale/LIMIT.md) · [Check the motivating claim](docs/claim-comparison.md)

## Three manuscripts

| Read | What to look for | Source |
|---|---|---|
| [What survives a check against prior work?](papers/study/main.pdf) | A five-page study of 100 drafts and 20 paired reader judgments. The same true statement can look very different once you see the earlier theorem. | [TeX](papers/study/main.tex) |
| [The first return of a Friedman urn walk](papers/urn/main.pdf) | The pilot result. Half the trips end in two draws. The mean is about 10.32 and the variance is infinite. [Plain English](notes/000001-urn/) | [TeX](papers/urn/main.tex) |
| [A lower bound on the number of spheres supporting a Gaussian mixing law](papers/shells/main.pdf) | A stronger lower bound compared with the cited vector result. The correct growth rate for the optimizer remains open. [Four attempts](notes/000002-p06/) | [TeX](papers/shells/main.tex) |

These are private research drafts generated and reviewed with GPT-family models. Independent human review and priority checks are outstanding. [Publication notes](docs/SUBMISSION.md)

## Where the numbers come from

The repository keeps its original name from the [ten-question pilot](experiment/Frontier-10.md). Note 000001 belongs to that pilot. The new run consists of notes 000002 through 000026. The cap includes the historical controls. Unissued packets remain archived for accountability.

| Current run | Questions | Drafts | Distinct questions with a full answer claimed |
|---|---:|---:|---:|
| Screened research targets | 20 | 80 | 0 |
| Previously answered controls | 5 | 20 | 2 |

Eight author sessions attempted two packets from four angles. All four approaches recovered the same two controls, [monochromatic lines](notes/000022-c01/) and [set differences](notes/000024-c03/). A fresh model reviewed the eight full arguments. We have not established the correctness of every partial draft. [Graph rediscovery](notes/000003-g08/) shows why this matters.

The author intervals total 42 minutes 56 seconds, with overlap. The first start and last finish were 17 minutes 25 seconds apart. These figures omit preparation, review and writing. They cannot be compared to another lab's costs or discovery rate.

## Can an old result look new?

We deliberately wrote five true consequences of older theorems. Four model readers saw each statement once, with one of two accurate headlines. Before seeing the older result and its implication, the readers would have shared six of twenty summaries as research. Afterward, none. Every reader picked the same [interval result](scale/reader/first1.json) regardless of title. A single other item accounts for the full sharing difference between titles. There were no human readers in this test.

For a concrete example, [three forbidden patterns reduce factorial growth to an exponential bound](scale/illustration/). The bound is true. Lean checks the last deduction. The exact count was known by 2015. This demonstration and the [claim about Anthropic note 18](docs/claim-comparison.md) have different outcomes. The older result subsumes our demonstration. We found no such implication for note 18.

## Audit trail

- [Protocol](scale/PROTOCOL.md) and [scope amendment](scale/LIMIT.md) · [questions and sources](scale/sources/) · [issued packets](scale/packets/) · [unused packets](scale/unused/)
- [Unedited drafts](scale/raw/) · [100 author records](scale/attempts.csv) · [proof reviews](scale/reviews/) · [finite checks](scale/checks/)
- [Reader assignments and reasons](scale/reader/) · [before and after ratings](scale/responses.csv) · [sensitivity calculations](scale/sensitivity.py)
- [Pilot archive](experiment/INDEX.md) · [timed urn argument](experiment/blind/A/body.md) · [correction](experiment/supplement/errata-A.md) · [numerical certificates](notes/000001-urn/certificate.md)

## Reproduce the checks

From the repository root, use Python 3.12 and Lean 4.24.0 with its standard library. No API key, third-party Python packages or model calls are needed.

```sh
python3 -IS tools/reproduce.py --require-lean
```

Omit `--require-lean` for machines without Lean. The program reports any skipped formal checks. It checks the pilot archive, runs the certificates and small examples, verifies the issued packets, reconstructs both data tables and prints the sensitivity calculations. The scripts execute archived Python locally. Review them before running. The recorded outputs are fixed observations. New model sessions need not reproduce them.

The Lean coverage is limited to the [quadratic inequality and conditional cutoff induction](notes/000001-urn/lean/Cutoff.lean) and [permutation bound from a recurrence](scale/illustration/Six.lean). Each file prints its axioms. The probability arguments, combinatorial identification and Gaussian paper rely on written mathematics.

Each manuscript has a self-contained TeX source. For example, `tectonic papers/study/main.tex` builds the study. The bundled PDFs are the reviewed rendering of this draft. Verify the file checksums before rebuilding with `shasum -a 256 -c MANIFEST.sha256`.
