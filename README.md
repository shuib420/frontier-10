# Frontier 10

An experiment by [@shuib420](https://x.com/shuib420) · [How the papers were written](#who-did-what)

**How many mathematical discoveries survive a check against prior work?**

We gave language models 20 research questions and 5 problems with published solutions. In 100 first attempts, all eight claims of a complete answer concerned the same two solved problems. After further work, one of the other questions yielded a candidate proof. We invite independent checks of both the argument and the search for earlier results.

**[Read the full 104-page collection](Frontier-10-Reader.pdf)** · [Download the PDF](https://github.com/shuib420/frontier-10/raw/refs/heads/main/Frontier-10-Reader.pdf)

For a concrete example, [one of our drafts](scale/illustration/) puts an upper bound on a count that earlier authors had already worked out exactly. Lean checks the step from a recurrence to the bound. It cannot tell us who got there first. On pages 46–47 of the collection, two fictional announcements get a trillionfold increase from the same theorem by changing the size of the trees.

**For reviewers.** Our [random-walk draft](papers/subsequences/main.pdf) addresses [Question 5.1, page 17](https://arxiv.org/pdf/1407.2860#page=17). If you spot a gap, please point to the first inference that fails. If an earlier result settles it, a reference and the step connecting the two would help us correct the record. [Review questions](replication/specialist-review.md) · [Open an issue](https://github.com/shuib420/frontier-10/issues/new)

[Read the 52-page study](papers/study/main.pdf) · [Start with the random walk](papers/subsequences/main.pdf) · [Try the old-result test](scale/illustration/) · [Read the motivating comparison](docs/claim-comparison.md)

[By lunchtime, a fictional news cycle](papers/study/main.pdf#page=40) · [Mock research announcement](docs/announcement.md) · [Six headlines from the same evidence](docs/headlines.md) · [Controlled follow-up, data and reviews](replication/)

## Ten mathematical papers and one study

The [study](papers/study/main.pdf) ([TeX](papers/study/main.tex)) integrates the methods, results, corrections and conclusions. Section 4 tests whether a true consequence of older work can sound new. Section 5 tests how readers handle an insufficient citation. Section 6 follows the ten papers. Section 7 explains what a list of successes can tell us about research productivity when attempts go unreported. Section 8 adds a controlled disclosure trial, a comparison across two model families, a fixed-token experiment and a record of resources. Section 9 follows all ten papers through a fictional day of coverage. Section 10 separates conclusions from the proposed larger study.

The ten research papers total 52 pages. All eleven manuscripts are research drafts for independent review. No discovery or priority claim has been independently confirmed. No journal or preprint submission has been made.

| # | Paper | What the draft contributes | Source |
|---|---|---|---|
| 01 | [The first return of a Friedman urn walk](papers/urn/main.pdf) | Half the trips end in two draws. The mean is about 10.32 and the variance is infinite. [Plain English](notes/000001-urn/) | [TeX](papers/urn/main.tex) |
| 02 | [Spheres supporting a Gaussian mixing law](papers/shells/main.pdf) | A stronger lower bound on occupied radii. The matching construction works for a wider class than the optimizer. | [TeX](papers/shells/main.tex) |
| 03 | [Entropy of bounded integer sums](papers/entropy/main.pdf) | Quantifies the cost of moving away from optimal input laws when all but one obey symmetry and centering conditions. | [TeX](papers/entropy/main.tex) |
| 04 | [Increasing subsequences of random walks](papers/subsequences/main.pdf) | A proposed answer to both parts of [Question 5.1](https://arxiv.org/pdf/1407.2860#page=17). The sharp logarithmic factor remains open. | [TeX](papers/subsequences/main.tex) |
| 05 | [Local times of a reinforced walk](papers/reinforcement/main.pdf) | Controls occupation over sites and intervals chosen after the walk. The range and limit shape remain unresolved. | [TeX](papers/reinforcement/main.tex) |
| 06 | [Odd projection counts](papers/parity/main.pdf) | A count for generic scales and an explicit exceptional scale with infinitely many odd directions. | [TeX](papers/parity/main.tex) |
| 07 | [Graceful labelings of binary trees](papers/trees/main.pdf) | An explicit family with independent choices of branching sites. The construction covers restricted tree shapes. | [TeX](papers/trees/main.tex) |
| 08 | [Square-free cube graphs](papers/cube/main.pdf) | Counts maximum graphs under a fixed block symmetry and bounds the effect of departures from symmetry. | [TeX](papers/cube/main.tex) |
| 09 | [Distinct differences near a full star](papers/differences/main.pdf) | A transition between two constructions, equality cases under a diversity restriction and a separate solution for triples using a published classification. | [TeX](papers/differences/main.tex) |
| 10 | [Blocking sets in finite planes](papers/planes/main.pdf) | Improves a logarithmic upper bound for the largest line count. An absolute bound remains open. | [TeX](papers/planes/main.tex) |

The [development record](followup/README.md) links each manuscript to its original assignment, associated checks and outstanding review question. The [five-page preliminary report](https://github.com/shuib420/frontier-10/blob/c6568691b4beb931e478c6abf2f3a8a709eae653/papers/study/main.pdf) remains available by revision.

## Who did what

[@shuib420](https://x.com/shuib420) conceived and directed Frontier 10, set the research questions for the experiment and chose its scope. Agents using **GPT models from OpenAI** developed the mathematical arguments and wrote all ten individual papers. The project director supplied no mathematical steps or proofs. GPT agents also drafted the study, analysis code and review reports.

The records identify the author model family. They do not establish an exact model version for each manuscript. A [reviewer label](replication/reviews/urn.md) only identifies a review session. [Qwen2.5-1.5B-Instruct](replication/README.md) ran the 114 scored local replication calls. It did not write the papers. The lab names identify the model providers. This is an independent project.

## What the study found

**A quick screen missed the strongest lead.** In the [25-question study](scale/README.md), eight author sessions attempted two packets from four angles. None of the 80 attempts on 20 research targets claimed a complete solution. Eight complete drafts on the five controls recovered the same two known answers. The authors reported a combined 42 minutes 56 seconds for drafting, with overlapping intervals. Preparation, review, later research and writing are outside this figure.

[All four initial attempts](notes/000012-p01/) on increasing subsequences were partial. A focused follow-up produced paper 04. A [fresh model review](followup/reviews/subsequences.md) found no blocking error. A finite check covered 393,750 cases of one deterministic step. The probability argument still needs specialist review.

**An older result changed what readers would share.** Four model readers saw five true consequences of known theorems under two accurate headline styles. They would have shared six of twenty as research. After seeing the older theorems and deductions, none. One item accounts for the whole difference between titles. No human sharing behavior was observed.

**Readers could reject bad comparisons.** Eight fresh model contexts judged eight short comparisons each. They accepted all 32 valid implications and rejected all 32 insufficient ones. They were given the candidate comparison. Finding the right paper in the first place is a separate task. [Raw reasons and frozen key](followup/trial/)

**The initial suspicion received a mixed answer.** [Our example](scale/illustration/) has a formal conditional proof and a bound entirely implied by an exact count known by 2015. Our [historical comparison](docs/claim-comparison.md) did not establish that the same criticism applies to Anthropic's note 18.

**What happens if you simply ask twice?** Eight new model readers judged four old consequences and four proposed advances. For old claims, rereading changed mean novelty ratings by zero points. A cited statement lowered them by 43.1 points. Adding the comparison argument gave a decrease of 43.9. These are descriptive changes on eight judgments per condition. The proposed advances exceed a specific supplied statement. Their historical novelty is unverified.

**Which strategy won?** On ten small tree tasks, one long attempt per task produced 31 correct rows, including repeats. Four short attempts produced 23, but covered six problems against three on the same token budget. Counting unique correct solutions also favored short attempts, 11 to 7. A uniform random permutation strategy would be expected to cover more tasks than either at the respective number of guesses. [Full results](replication/results.json)

## By lunchtime

[Section 9](papers/study/main.pdf#page=40) follows each draft from a lab note to a news headline and a fictional post. We wrote it after the trials. No reader saw these stories during the experiments. The section includes the correction each headline needs.

The [calculation after the stories](papers/study/main.pdf#page=47) compares two announcements that use the same tree theorem. Change the number of forks from 41 to 81 and the number of shapes grows by a factor of 1,099,511,627,776. Ask how many of the later shapes the first theorem already covered. All of them. The [replay](docs/by-lunchtime.py) checks the table against the construction at each size.

## Audit trail

- [Geometry pilot and correction](followup/source/) · [Literature pilot](experiment/INDEX.md) · [160-second attempt](experiment/blind/A/body.md) · [Erratum](experiment/supplement/errata-A.md)
- [Survey protocol](scale/PROTOCOL.md) · [Selection amendment](scale/LIMIT.md) · [Sources](scale/sources/) · [Issued packets](scale/packets/) · [Unissued packets](scale/unused/)
- [Original drafts](scale/raw/) · [100 attempt records](scale/attempts.csv) · [Reviews](scale/reviews/) · [Historical judgments](scale/responses.csv) · [Sensitivity](scale/sensitivity.py)
- [Follow-up plan](followup/PLAN.md) · [Comparison design](followup/trial/PROTOCOL.md) · [64 judgments](followup/trial/ratings.csv) · [Computed results](followup/outcomes.json) · [Review notes](followup/reviews/)
- [Preprint preparation and remaining checks](docs/SUBMISSION.md)

## Reproduce the checks

From the root of a clean checkout with Python 3.12, run the following commands before rebuilding the PDFs.

```sh
shasum -a 256 -c MANIFEST.sha256
python3 -IS tools/verify_collection.py
```

The replay runs local scripts with the Python standard library. No API key, network or model call is required. It rechecks the archive, reconstructs tables, reruns finite examples and reports the status of optional Lean checks. For a strict run with Lean 4.24.0 and its standard library use `python3 -IS tools/verify_collection.py --require-lean`.

Formal coverage is limited to [two parts of the urn bound](notes/000001-urn/lean/Cutoff.lean) and [a permutation bound conditional on a recurrence](scale/illustration/Six.lean). The Gaussian paper has an analytic proof. Its earlier finite diagnostics do not establish the proof. Every manuscript is independently buildable from its own main.tex, for example with `tectonic papers/study/main.tex`. Rebuilt PDF bytes can vary by environment.

To assemble a new copy of the combined reader from the eleven PDFs, run `python3 tools/build_reader.py /tmp/Frontier-10-copy.pdf` with pypdf, pypdfium2, Pillow and reportlab installed. Choose an unused output filename. The script checks the chapter links and compares each page against its source.
