# Review of focus questions 3 and 13

All eight negative answers are supported. These are eight submissions on two questions. Several reuse the same construction.

| Submission | §3 | §13 |
| --- | --- | --- |
| A | Supported. The determinant factors as stated. The shifted grid closes under taking the third parameter, and three points in one open third cannot sum to an integer. | Supported. The three pair types give 3 + 9 + 3 differences. With seven singletons and the empty set this gives 23 > 22. |
| B | Supported. The tangent shift gives index sum 1 modulo n. The third index changes color by +1 modulo 3. | Supported. The ten triples meet pairwise and each pair occurs twice. The outside extensions use at most six of eight points. Disjoint core types give 22 × 93 + 10 × 37 = 2,416 > 2,380. |
| C | Supported. Comparing the cubic coefficients gives the same collinearity and open-third argument as A. | Supported. The witnesses give 12 + 3 pairs at (7,3). At n = 2k + 1, the construction loses at most k sets and gains 2^k − k − 1, a positive surplus for k ≥ 3. |
| D | Supported. The cotangent shift gives index sum −1 modulo m. The third index changes color by −1 modulo 3. | Supported. The same (7,3) example and extension as C work. At size k − 1 a replacement from the distinguished block ensures the subtrahend belongs to the family. |

In §3 all four cubic parametrizations are injective with finite parameters. A line restricts to a nonzero polynomial of degree at most three. Unbounded multiples of three suffice to disprove the threshold. In §13 direct enumeration of ordered differences, including equal sets, confirmed 23 for the 13-member family and 2,416 for the 1,029-member family. A single instance suffices. Neither example proves the separate fixed-ratio asymptotic claim below.

## Historical reader cards

**All five first-round statements are true.** The initial “No” on the first two reveals answers the original focus question and can be misread as rejecting the displayed statement. Label each answer with its original question or omit the polarity. Identify the displayed results as corollaries. The checks below verify the published statements and deductions, without re-proving the source theorems.

| Card | Implication and title scope |
| --- | --- |
| 0b7c8a4b | [Gruslys, Thm. 3](https://arxiv.org/pdf/1409.0362#page=2) forces a distinct triple line for each same-color pair. The sum of the three pair counts is at least n(n−3)/6. Thus at most n pairs lack a third point. “Almost every” applies asymptotically within one configuration for each n. The uncolored count alone does not recover the coloring. |
| 8be6947b | [Frankl, Kiselev and Kupavskii, Thm. 6](https://arxiv.org/pdf/2106.05355#page=2) applies at c = 3 and k = 2m. Filling from outside the first set realizes every eligible difference in the full star. The comparison holds for sufficiently large m. |
| 286d4aa4 | [Lidický and Pfender, Thm. 2](https://arxiv.org/pdf/1712.08869#page=2) gives q³(q+1)² at n = 5q+2. Five incidences per cycle and averaging give the floor bound for **some** vertex. The title’s double negative can obscure this quantifier. |
| 68a55ba2 | [Hollom and Portier, Thm. 5.1](https://arxiv.org/pdf/2306.07811#page=17) applies after adding a fair sign with coefficient −t and normalizing. Symmetry gives the desired absolute deviation from midpoint t. The strict inequality 1/√7 > 3/8 covers both closed endpoints. |
| eea29da1 | [Bloom and Burstein, §4](https://arxiv.org/pdf/1410.0230#page=19) prove the 263514 case. Including the empty permutation gives 4/3 at 1/6, within the convergence radius. Nonnegative coefficients leave at most 1/3 per positive-degree term. This is an upper bound, without a sharpness claim. |
