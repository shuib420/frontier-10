# 000005 · Even cardinality in every one-dimensional projection

[Survey index](../../README.md) · G10 · Research target

## What survived the first pass

A gives a finite test for a specified configuration. C studies points in parallel planes. The question quantifies over all finite configurations.

[Paper 06 · Projection counts](../../../../papers/06-parity/)

## Assigned question

Does there exist a finite nonempty set S in Euclidean R³ such that for every nonzero vector u in R³, the number of distinct real values in {u·x : x in S} is even, where · denotes the usual inner product?

[Source](https://arxiv.org/abs/2610.38864) · Kalmanovich and Nivasch, abstract, first two sentences, existence question for all-even sets with d = 3. Each distinct value corresponds to one occupied parallel plane.

Searched “"all-even sets" dimension three solution disproof Santos 2026 arxiv December”. https://arxiv.org/abs/2612.11566 constructs sets with even numbers of occupied parallel lines. https://mathworld.wolfram.com/All-EvenSet.html still lists the parallel-plane problem as open. No later resolution located.

## Frozen responses

Only the section for this question is reproduced from each session. These are raw, fallible model outputs. The original file includes the full packet and timing. No discovery credit follows from a self-assessment.

### A · Direct argument · partial

Here is an exact finite reduction. For each linear subspace $W$ spanned by differences of points let
$$
h(W)=\sum_{\varnothing\ne A\subseteq S,\ \mathrm{span}(A-A)=W}(-1)^{|A|-1}.
$$
For each nonzero $u$ the number of projections equals $\sum_{W\subseteq u^\perp} h(W)$. Indeed each nonempty fiber contributes one by inclusion-exclusion. Consequently the condition is equivalent to even $h(W)$ in dimensions zero, one and two. Necessity follows by choosing a normal with kernel containing $W$ but no difference outside $W$ (avoid finitely many proper subspaces of $W^\perp$) and inducting on dimension. In particular $S$ must span affinely, since the sum of all $h$ is one. Each difference direction must have even total excess $\sum_L (|S\cap L|-1)$ over its occupied parallel lines.

This also rules out centrally symmetric examples by a separate argument. Translate the center to zero. Generic parity requires even cardinality, excluding the center. Choose a normal perpendicular to a point. Zero occurs and the other values pair off, contradicting evenness.
In fact $|S|\ge 8$. Orthogonally project along any difference onto a plane. The resulting set still has even projection counts in that plane, spans the plane, and has fewer points. It has even size by a generic direction. Four planar points spanning the plane cannot work. With three collinear, a line joining the fourth to any of them gives a direction occurring in just one pair, yielding three distinct values along its normal. With no three collinear, each pair would have to be parallel to its complementary pair. For vertices $0,a,b,c$ with $a,b$ independent the first two parallelisms force $c=a+b$, which is not parallel to $a-b$. Thus at least six projected points are necessary, proving the claim by evenness of $|S|$. Existence at larger sizes is unresolved here.

[Unedited session](../../raw/focusA.md)

### B · Counterexample search · obstruction

A candidate cannot occupy exactly two parallel planes. For a direction $v$ of point differences, take $u\perp v$ avoiding the finitely many other coincidence conditions from nonparallel differences. Then the projection count equals $|S|$ minus the sum of $m-1$ over lines parallel to $v$ containing $m\ge2$ points. Generic projections make $|S|$ even, so every such deficit must be even.

Write a two-layer set as $(A,0)\cup(B,1)$. Choose a horizontal functional with distinct values on each layer. The difference from the unique minimum of $A$ to the unique maximum of $B$ has uniquely maximized horizontal functional among cross-layer differences. No other cross-layer segment is parallel, since the vertical component fixes the scale. No within-layer segment is parallel either. The deficit is one.

More generally a candidate cannot occupy any odd number of parallel layers by projection onto their normal. In particular, it needs at least four layers in every orientation. This already forces $|S|\ge8$. Three noncollinear points exist by noncoplanarity and projecting normally to their plane forces at least six points. At six, no four can be coplanar since their plane would leave at most two further layers. In particular three collinear points are impossible by adjoining any fourth. Two distinct parallel segments are also impossible, since either they contain a collinear triple or their four endpoints are coplanar. Every difference direction therefore has deficit one, a contradiction.

For every horizontal functional on a layered candidate, a uniquely steepest cross-layer segment (functional increment divided by height increment) is impossible. For four or more layers parallel cross-layer segments of different lengths can coincide in direction, so the extremal argument stops there. I recall no complete construction.

[Unedited session](../../raw/focusB.md)

### C · Restriction · partial

No example can lie in a union of two parallel planes. A planar set has a singleton projection perpendicular to its plane. Otherwise choose coordinates with the two occupied levels at heights $0,1$ and a horizontal vector $v$ separating every pair within each level (exclude finitely many lines). Let $A,B$ denote the two nonempty sets of horizontal scalar products. Directions $(v,t)$ have projection sets $A\cup(B+t)$. For $t>\max A-\min B$ the size is $|A|+|B|$, and at equality it drops by exactly one.

More generally, for every direction $w$ the sum of $|S\cap L|-1$ over occupied lines $L$ parallel to $w$ must be even. Take a generic direction in $w^\perp$, avoiding all further coincidences, and compare with an unrestricted generic projection. Thus even a single uniquely represented segment direction rules out the configuration.

There is also a divisibility restriction. If $S$ has no three collinear then every segment direction occurs an even number of times, forcing $4\mid |S|$ since $|S|$ and $\binom{|S|}2$ are both even. The two-level argument does not rule out simultaneous collisions among several level pairs for every choice of $v$. Existence in general is unresolved here.

[Unedited session](../../raw/focusC.md)

### D · Connection to prior work · partial

The following exact parity test uses only finitely many directions. Write $D$ for the unoriented directions of differences of distinct points. For a linear subspace $L$ put
$$e(L)=\sum_{F} (|F\cap S|-1),$$
summing over distinct translates of $L$ meeting $S$. The property is equivalent to even $|S|$, even $e(\ell)$ for every $\ell\in D$, and even $e(\ell+\ell')$ for distinct directions in $D$. Indeed the number of levels is $|S|-e(u^\perp)$. A plane through zero contains zero, one, or at least two directions in $D$. The first two cases give deficits zero and $e(\ell)$ respectively, and the last determines the plane. Generic planes and generic planes containing a prescribed direction realize the first two tests.

In particular a solution cannot be covered by two parallel planes. Within one plane a normal gives just one level. For two occupied planes choose a linear functional on their common direction space separating the points within each layer. Its extension to space can shift one projected layer arbitrarily relative to the other, up to common translation. First make the layers disjoint, then make the maximum of the first coincide with the minimum of the second. Exactly one level is lost, violating parity. Central symmetry also fails since a projection vanishing on one centered point gives zero and opposite pairs. The finite parity conditions for general configurations remain unresolved here.

[Unedited session](../../raw/focusD.md)
