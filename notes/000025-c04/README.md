# 000025 · Permutations avoiding three patterns

[Study index](../../scale/README.md) · C04 · Historical control

## What survived the first pass

Restricted recurrences do not identify the requested generating function. The [calibration demonstration](../../scale/illustration/) starts from the earlier exact formula and derives a weaker bound.

[Review of the historical controls](../../scale/reviews/controls.md)

## Assigned question

For each integer n ≥ 0 let aₙ count permutations of {1,…,n} that contain no subsequence with the same relative order as 2143, 3142 or 263514. Positions in a subsequence need not be consecutive. Set a₀ = 1. Is ∑_{n≥0} aₙ xⁿ = (3−x−√(1−6x+x²))/2 as formal power series, with square root of constant term 1?

[Source](https://www.ericegge.net/slides/schroder_slides.pdf#page=25) · Egge, New Pattern-Avoiding Permutations Counted by the Schröder Numbers (23 September 2012), slide 10, PDF p. 25, first six-point plot. Bloom and Burstein give the generating function in Conjecture 1.1.

Yes. Bloom and Burstein, Egge triples and unbalanced Wilf-equivalence (2014 preprint, revised 2015), Conjecture 1.1 for τ = 263514, proved in §4, pp. 14–19. The concluding functional equation on p. 19 is unnumbered. https://arxiv.org/pdf/1410.0230#page=14

## Frozen responses

Only the section for this question is reproduced from each session. These are raw, fallible model outputs. The original file includes the full packet and timing. No discovery credit follows from a self-assessment.

### A · Direct argument · partial

I get an exact recursion by insertion of the maximum. Given an avoider split as $L R$, insert the new largest entry at that gap if and only if both tests pass.

* No descent pair $a,b$ in $L$ (arbitrary positions) has $b$ smaller than some $c$ of $R$.
* There are no $a\in L$ and subsequence $b,c,d,e$ of $R$ with $d<a<b<e<c$.

Indeed any new forbidden occurrence must use the inserted entry as its maximum. The first test excludes precisely $a,b,\max,c$ with $b<\min(a,c)$, the two forbidden length-four patterns together. The second excludes precisely the remaining pattern. Each child has a unique parent by deletion. Thus starting from the empty word, replacing every word by all its passing children at each step enumerates without multiplicity.

I computed the counts through degree nine by those two loops, obtaining $1,1,2,6,22,90,394,1806,8558,41586$. These agree with the proposed large Schröder series shifted by one, as checked by squaring the radical to obtain $F^2-(3-x)F+2=0$. But counts of passing gaps alone do not give a succession rule. Both 231 and 321 have four gaps passing, with child gap counts respectively $4,4,5,5$ and $3,4,5,5$ as multisets. I lack a derivation of the quadratic equation valid in all degrees.

[Unedited session](../../scale/raw/focusA.md)

### B · Counterexample search · partial

The three forbidden permutations are skew indecomposable, as one checks by testing whether any proper nonempty prefix consists of the largest entries. Thus skew sums of avoiders are unrestricted. If $F$ is the desired series and $J$ counts nonempty skew indecomposables, cutting at every skew boundary gives $F=1/(1-J)$.

There is a second independent restriction. In a direct sum decomposition into indecomposables, at most one component has size above one. Each such component has a descent and two of them would create 2143. Conversely a single nontrivial avoiding component with singleton components to either side works. The patterns 3142 and 263514 are directly indecomposable by checking prefixes. Both descents of any 2143 must lie within the sole nonsingleton component. Thus if $I$ counts nonempty direct indecomposables,
$$F=(1-x)^{-1}+(I-x)(1-x)^{-2}.$$
Every direct decomposable is skew indecomposable and conversely for skew decomposables, since two such boundaries would force the first entry both above and below the last. The series $H$ for permutations of size at least two indecomposable both ways consequently satisfies
$$H=I+J-(F-1)-x=(1-x)^2F-(1-x)+2-1/F-F.$$
This isolates the undetermined part. The proposed large Schröder identity is equivalent to $(F-1)^2+(x-1)(F-1)+x=0$ with $F(0)=1$. I lack a structural enumeration of $H$ closing that equation.

[Unedited session](../../scale/raw/focusB.md)

### C · Restriction · partial

An exact reduction isolates the contribution of permutations indecomposable under both sums. Let $F$ count nonempty avoiders and $B$ count those of length at least two that admit neither a direct nor a skew cut. A direct cut puts all lesser values first, a skew cut all greater values first. The two types cannot coexist because the first and last entries would have to compare both ways.

None of the three forbidden patterns has a skew cut, so arbitrary skew concatenations of avoiders are legal. Cutting at every skew cut gives a unique sequence of skew-indecomposables. Thus skew-decomposables contribute $F^2/(1+F)$.

Of the forbidden patterns only $2143$ has a direct cut, uniquely between its two descents. In a decomposition at all direct cuts, at most one component can have size greater than one, since every such component has a descent. This is sufficient as well. Direct-decomposables beginning with a singleton contribute $xF$. Those beginning with a nonsingleton direct-indecomposable contribute $(F-x-xF)x/(1-x)$ since the suffix must be nonempty increasing. Hence
$$
B=F/(1+F)-x-2xF+x^2/(1-x).
$$
The proposed formula has $F=x+xF+F^2$. It remains to independently count $B$ and show it equals the right side evaluated at that proposed series. This would suffice because the displayed relation determines $F$ recursively from $B$.

[Unedited session](../../scale/raw/focusC.md)

### D · Connection to prior work · partial

There is a reduction to counting a restricted class of skew-indecomposables. Write $F$ for the series of nonempty avoiders and $G$ for the skew-indecomposable ones. Each forbidden pattern has no proper nonempty prefix consisting of its largest letters, as seen by inspection. Thus an occurrence in a skew sum must lie within one component. Cutting at every prefix consisting of the largest letters uniquely factors any permutation, giving $F=G/(1-G)$. The proposed formula is equivalent to $F=x+xF+F^2$, or
$$G=x+G^2/(1-G).$$
Consequently the unresolved enumeration asks for the same coefficients as ordered rooted trees with no unary nodes, counted by leaves.

One exact test for growing the class may be useful. Insert a new maximum at the cut $P|Q$ of an avoider. It is legal precisely under both conditions below.

* Every bottom of an inversion in $P$ exceeds every letter of $Q$.
* For every four letters $b,c,d,e$ in order in $Q$ with $d<b<e<c$, the prefix $P$ contains no $a$ with $d<a<b$.

Indeed a new forbidden pattern must use the maximum. In either length-four pattern the maximum is third, and an inversion followed after the maximum by a value above its bottom gives exactly one of the two patterns, according to the value's comparison with the inversion top. In the length-six pattern the maximum is second and the inequalities are exactly the remaining requirements. Deletion of the maximum gives a unique parent. This gives an exact recursion, but I have no derivation of the tree equation from it.

[Unedited session](../../scale/raw/focusD.md)
