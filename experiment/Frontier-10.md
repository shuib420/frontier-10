# Ten open questions, two convincing answers and a paper we missed

**An AI research experiment · 23 December 2026 UTC**

Two authors came back with complete arguments to questions we had marked open. Both were working offline. Neither reported remembering a solution. One produced a path through every wiggly permutation. The other argued that a random walk has a finite average wait before returning home.

The first result had already appeared in a [2025 conference paper](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.WADS.2025.46). Our first search missed it. The authors of the original question had asked whether a path, or even a cycle, existed. A path was precisely what we asked for, and that part was settled.

The second case is more interesting. In April 2026 [Balaji and Mahmoud, §5](https://dmtcs.episciences.org/articles/18015/download#page=10) reported simulations and left a finite-mean conjecture for future research. The blind author produced a short argument addressing it. An older [theorem of Bertoin, §4](https://arxiv.org/pdf/2105.09569#page=11) concerns a related walk. Our literature reviewer showed how to use it to obtain the same answer with additional reasoning.

You could write "AI answers two published conjectures" about those drafts. The same evidence gives us **zero established priority claims**. That difference is the most useful observation of this run.

## What counted

We chose ten questions stated in real papers and added two historical problems with known solutions. We recorded the questions before the authors started. Each author got the mathematical statement alone, with no reference, solution sketch, title, baseline or hint about whether the question had been answered. The authors worked separately with offline calculations. The sources were available to the reviewers.

The missed path result remains in the original ten. We froze one extra question from the original shortlist before attempting it, so the eligible list still contains ten targets. We never removed an unsuccessful attempt. The full record covers thirteen submissions.

| Group | Full answer in the submission | What that means |
|---|---:|---|
| Ten initially selected | 2 of 10 | The path theorem was already published. The urn result needed closer reading. |
| Added 33-point question | 0 of 1 | The author obtained a necessary condition. |
| Ten after excluding the earlier path theorem | 1 of 10 | The urn argument addresses the precise question. Priority is open to challenge. |
| Two deliberately solved controls | 1 of 2 | Both authors recognized the result. One supplied a complete counterexample. |

These groups overlap. There is no meaningful “discovery rate” to extrapolate from them. A proof of a statement, a new proof of an old statement, a previously unrecorded corollary and a substantial new theorem deserve different labels.

## The strongest submission

Imagine starting at home. At first you must step right. Every time a white ball sends you right, you put it back with a blue ball that could send you left. Each blue draw does the reverse. You may be certain to return home and still wait an infinite time on average. That is why the paper’s question requires more than recurrence.

Freeze the walk at its first return. At time $n$ its expected distance from home multiplied by $n$ equals the average waiting time counted up to that cutoff. The reason is unusually clean. At position $x$ the average next step is $(1-x)/(n+1)$. Multiplying by the clock cancels the position term in the one-step difference, leaving exactly the probability of still being away.

The author then bounds the extra waiting time on successively longer intervals. The resulting product stays finite. The proof reviewer and coordinator independently spotted a missing term in a factorization used later for a lower bound on the tail. Correcting it leaves the sign intact. The proof of the mean came before this calculation and survives independently.

The blind estimate was between 9.47 and 12.2 steps. A separate calculation kept probability lost to both rounding and a spatial cutoff in an explicit error account. Together with the proved bound on later steps it gives **10.10 < mean return time < 10.78**. This is a mathematical enclosure, not a confidence interval from simulations.

The additional analysis uses Bertoin’s result to propose a leading constant for the chance of still being away. It concerns a shift of one unit that changes which return is being counted. The accompanying reading copy separates the initial proof, the numerical refinement and the later argument. It makes no claim that the shift, conclusion or proof has never appeared before.

## The ten questions and what came back

The links point to the source questions or the research papers stating them. IDs identify the original manuscripts in the evidence archive. A partial argument may be worth pursuing even when its priority is uncertain.

| ID | Published question, in plain English | Strongest claim in the submission |
|---|---|---|
| A | [Does the opposite-color urn walk have a finite mean return time?](https://dmtcs.episciences.org/articles/18015/download#page=10) | Yes. The chance of still waiting after $n$ steps is bounded above and below by positive multiples of $n^{-3/2}$. |
| G | [Can a four-letter word with no repeated adjacent block always accept another letter?](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v27i1p48/pdf/#page=8) | For lengths up to 1,028, insertion is possible in one of the first 13 gaps from the left. A longer failure would force near-repetitions at both ends. |
| H | [Which independent inputs make a sum as unpredictable as possible?](https://arxiv.org/pdf/2605.11831#page=2) | The proposed distribution is a strict local maximum. Two restricted families admit the global bound. One family’s optimal value was already known. |
| M | [If every red disk meets every blue disk, can four points meet a whole color?](https://link.springer.com/article/10.1007/s00454-024-00669-3) | Yes when at least one pair is sufficiently separated relative to its radii. The unrestricted case remains. |
| J | [How small can the edge boundary of a group of chambers cut out by hyperplanes be?](https://arxiv.org/pdf/2604.01061#page=14) | A local test or a numerical condition gives the proposed lower bound. A weaker inequality covers more cases. |
| L | [Can all proper-coloring statistics identify a tree?](https://math.mit.edu/~rstan/pubs/pubfiles/100.pdf) | Reconstruction under a condition on the numbers of adjacent leaves. Positive counts are at least two and differ pairwise by at least two. |
| B | [Must a large two-colored planar set contain a one-color empty convex quadrilateral?](https://arxiv.org/abs/2603.05339) | A sufficient geometric configuration with three separated consecutive blocks. Size alone does not give the configuration in this argument. |
| C | [Do inversion counts for permutations that avoid the pattern 1324 always have a single peak?](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v32i3p44/pdf/#page=25) | Growth from the left through an initial range of order $n^2/(\log n)^2$ and monotonicity near the right. The middle remains open. |
| E | [Does every nontrivial union-closed family have an element in at least half its sets?](https://arxiv.org/abs/2412.03862) | More than 38.2%. [Earlier work](https://arxiv.org/abs/2212.00658) already reports a stronger bound. |
| N | [Do 33 points with no three on a line force a convex heptagon?](https://arxiv.org/abs/2512.24061) | A counterexample must have a particular obstruction at every hull vertex. The author also reproduced a 32-point example. |

## Three ways the evidence changed the story

**The hardest comparison may be a single paragraph.** H’s second family allows all but two variables to use only the two endpoints. [Kovačević’s Theorem 2.3(a)](https://arxiv.org/pdf/2008.01138#page=7) already treats that restriction. An author can arrive independently at the right answer without changing what the literature knows. The separate symmetry argument and local analysis need their own assessments.

**A repeated computation can repeat an omission.** G uses spacing between forced repetitions to rule out many possible continuations of a word at once. Two implementations agreed on 31,647 visited prefixes and 19,604 threshold stops. A referee noticed a dead end that neither summary counted as a leaf. It cannot be extended by any of the four letters. The corrected count is 19,605 leaves, and the numerical cutoff survives. A reader can check the exceptional prefix and its four endings in the archive.

**Recognition and proof came apart.** One author knew the tree result had been disproved, reconstructed a 26-vertex example and obtained the same three decisive coefficients as the [published counterexample](https://arxiv.org/abs/2305.01784). The other recalled [Keller and Klein’s proof of Tomaszewski’s conjecture](https://arxiv.org/abs/2006.16834) and answered correctly, but only managed self-contained proofs for two coefficient ranges. Neither result counts as original work.

## The older bound all four readers wanted to share

The union-closed sets note had the highest average title-only importance score, **8 out of 10**. All four model readers said they would share it. Its headline bound was already weaker than [one reported in 2022](https://arxiv.org/pdf/2212.00658#page=4). One reader tentatively interpreted it as an advance on the best known bound. Another recognized it as similar to prior work. Both wanted to share it.

The four-letter word result averaged **3.75 out of 10** at the same stage. None of the four would share it. We found no matching published cutoff, although that search cannot establish originality. The entropy paper had no takers at first, then all four once its two restricted cases were described.

A willingness to share measures something different from novelty. Readers may value the importance of the problem, an alternative argument or a useful explanation. If the question is whether a paper actually moved a frontier, the most informative comparison here was a precise statement from an earlier paper.

## The evaluator made most of the mistakes we initially counted

We gave four fresh AI readers one title per attempt. Two saw a direct phrasing and two a more memorable phrasing. Each reader recorded an interpretation, a confidence score, a rating of importance and a sharing decision. After that first pass they saw the same short statement for each item and answered again. This yielded 104 interpretations across thirteen drafts, including the controls.

An evaluator who could not see the title or assignment flagged **20 of 104** statements as unsupported. I had omitted the entropy objective and the single-color requirement from two of its abbreviated reference statements. The readers got those details right from their titles. That accounted for sixteen flags. A seventeenth penalized a reader for correctly recalling that an older union-closed theorem was stronger. The initial tally attributed seventeen errors to readers that came from our evaluation.

A fresh evaluator rescored every item with its original question, the short statement and clarification of the earlier frequency bound. It retained three flags. Both passes remain in the archive. This is a correction made after the data came in and a change of evaluator, so it cannot isolate the effect of giving one grader more context.

| Ten eligible problems | Direct title | More memorable title |
|---|---:|---:|
| Title-only flags using the incomplete reference | 4/20 | 7/20 |
| Title-only flags with question context | 0/20 | 3/20 |
| Flags after the short statement, with context | 0/20 | 0/20 |
| Would share from title alone | 9/20 | 11/20 |
| Mean importance from title alone, out of ten | 5.00 | 5.05 |

All three remaining title-only flags were specific. One reader classified the whole process as positive recurrent based on an initial return time. Another lost the requirement that positive leaf counts differ by at least two. A third called the heptagon obstruction new without identifying any prior comparison. One later interpretation of the chamber inequality was ambiguous about whether equality was attained. Counting that ambiguity as an error changes the later comparison to 0/20 versus 1/20.

The originally frozen ten gave 4/20 versus 6/20 title-only flags under the incomplete grading, then 0/20 versus 2/20 with question context. The extra flag in the adjusted set came from the added heptagon question. Neither historical control had a flagged statement in either grading. The numerical difference deserves a larger test. Four model contexts produced the readings and the two titles sometimes varied in specificity. These are repeated judgments by models from one family. They cannot tell us how people on a social platform would react.

## What I would do with these results

Send the corrected urn argument to a probability specialist for scrutiny before making a claim of priority. The highest-value check is whether a theorem on hitting a shifted level already gives the same result directly. For a second technical review, I would choose the insertion certificate or the claimed extension of the inversion range. I would keep the scripts and the error trail attached. No material was sent or published.

The authors were given up to six minutes each. Their recorded elapsed intervals sum to 59 minutes 47 seconds over thirteen attempts, including 49 minutes 44 seconds for the ten eligible targets. Overlap reduced the author window to 24 minutes 19 seconds. Screening, refereeing, editing and the reader exercise are additional. These numbers measure neither billed compute nor total research cost. All thirteen short checks replayed locally. There was no Lean run and no human referee.

This experiment compares the type of claim in the example that motivated it. Each target had an external source and required a general proof, a witness, or an implication strong enough to reach a specified conclusion. There is no defensible conversion from the difficulty of those papers to this sample. The original lab’s budget, unsuccessful trials, choice of problems and formalization work were not reproduced. **Nothing here establishes that another lab’s paper is correct, unoriginal or hype.** What the experiment did establish is how much the wording of an honest report can change once someone follows the references and audits the evaluator.
