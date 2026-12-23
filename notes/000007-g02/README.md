# 000007 · Density of triples avoiding a complete four-set

[Study index](../../scale/README.md) · G02 · Research target

## What survived the first pass

The monotonicity argument gives existence of a limiting density. Identifying that limit is the hard part.

## Assigned question

Let M(n) be the maximum size of a family of three-element subsets of {1,…,n} such that no four-element subset has all four of its triples in the family. Is lim_{n→∞} M(n)/binom(n,3) = 5/9?

[Source](https://arxiv.org/pdf/1110.4287#page=10) · Baber and Talbot, §4, p. 10, first sentence, asymptotic part of the conjecture preceding Theorem 24.

Searched “arxiv Turán tetrahedron problem 5/9 solved exact value December 2026 ordinary 0.557”. https://teorth.github.io/optimizationproblems/constants/107a.html lists upper bounds still above 5/9, including an unrefereed December claim. https://arxiv.org/abs/2609.08336 settles a version with a uniformity condition. No ordinary-density resolution located.

## Frozen responses

Only the section for this question is reproduced from each session. These are raw, fallible model outputs. The original file includes the full packet and timing. No discovery credit follows from a self-assessment.

### A · Direct argument · partial

Write $p$ for the density. Averaging over vertex deletions proves that the extremal densities decrease weakly, hence converge. Turán's cyclic construction partitions into three nearly equal classes and takes transversal triples plus triples with two in one class and one in the next cyclic class. Four vertices with three in a class miss a triple. In a $2+2$ split one direction is prohibited, and in a $2+1+1$ split one singleton has the wrong direction from the doubleton. The limiting density is $2/9+1/3=5/9$.

Here is an elementary upper bound. Let $X$ count triples on a uniform four-set, and $q=P(X\in\{1,2\})$. For pair degrees $d_e$, counting ordered distinct triples sharing a pair gives
$$2q=E[X(3-X)]=8p-\frac{\sum_e d_e(d_e-1)}{\binom n4}
\le 8p-12p^2+O(1/n),$$
since the mean degree is $(n-2)p$ and the mean square dominates its square.

On five vertices the triple count $Y$ satisfies $2Y\le15$ by summing the five four-set counts. If $Y=7$ these counts must be $3,3,3,3,2$. Thus $10p=EY\le6+P(Y=7)\le6+5q$. Combining gives limiting density at most $(1+\sqrt{41/5})/6$. I recall Razborov's flag algebra upper bounds improve this. The inequalities here do not force the cyclic construction to be optimal.

[Unedited session](../../scale/raw/w1A.md)

### B · Counterexample search · partial

The limit exists. Restrict an extremizer on $n$ vertices to a uniformly chosen $m$-set, $3\le m\le n$. Expected density is unchanged and cannot exceed the optimum at $m$, so densities decrease weakly and are bounded below.

For a stress test of Turán's $(3,4)$ conjecture, partition into three cyclically indexed classes. Take all transversal triples and all triples with two points in class $i$ and one in $i+1$. A four-set with three points together misses that triple. A $2+2$ split misses one orientation, and a $2+1+1$ split misses the doubled class with its predecessor. Balanced classes therefore give limiting density $6/27+9/27=5/9$.

For an elementary opposite bound let $m$ now denote the number of chosen triples and $d_{ij}$ their pair degrees. On any chosen triple, the three pair degrees sum to at most $3+2(n-3)$, since each outside point completes at most two pairs. Summing and applying Cauchy gives
$$9m^2/\binom n2\le\sum_{i<j}d_{ij}^2\le (2n-3)m.$$
The limiting upper bound is $2/3$. I remember sharper flag algebra bounds, which this argument does not prove. To close the gap one must strengthen the estimate or exhibit a denser construction.

[Unedited session](../../scale/raw/w1B.md)

### C · Restriction · partial

I recall Turán's tetrahedron problem. The limit exists since restricting any admissible family on $n$ points to a uniform $m$-subset ($3\le m<n$) preserves density in expectation and preserves admissibility. Thus extremal densities decrease.

Partition into three nearly equal groups cyclically indexed. Include all transversal triples and triples with two points in group $i$ and one in $i+1$. Four points either contain three in one group, split $2+2$ with one forbidden orientation, or split $2+1+1$ with a forbidden triple from the repeated group and its predecessor. The density tends to $2/9+1/3=5/9$. Within the class invariant under all within-group permutations and cyclic rotation of three equal groups of size at least four, this is optimal: monochromatic triples force a tetrahedron and the two repeated-group orientations cannot both be included. All other types are in the construction.

For unrestricted families of size $m>0$, let $d_{ij}$ count triples through each pair. For an included triple the sum of its three pair degrees is at most $3+2(n-3)=2n-3$, since each outside point extends at most two pairs. Sum over included triples and apply Cauchy–Schwarz:
$$
9m^2/\binom n2\le \sum d_{ij}^2\le(2n-3)m.
$$
Thus the limiting density is at most $2/3$. I recall sharper flag algebra bounds. The symmetry restriction is substantial: averaging families over permutations need not produce an admissible integral family with the same density, so the restricted optimum leaves a gap.

[Unedited session](../../scale/raw/w1C.md)

### D · Connection to prior work · partial

This is Turán's tetrahedron problem. Induced restriction to a uniformly chosen $m$-set preserves the forbidden configuration condition and has expected density equal to the original density for $n\ge m\ge3$. The extremal densities are therefore nonincreasing and have a limit.

For the cyclic Turán construction take balanced classes $A,B,C$, all transverse triples and the types $AAB,BBC,CCA$. A four-set containing three in a class misses that triple. For a $2+2$ split only one doubled type is allowed. For $2+1+1$ the doubled class cannot take both singleton classes as successor. Thus the construction is valid and yields limiting density $6(1/27+3/54)=5/9$.

For an upper estimate let $d_{xy}$ count completions of the pair $xy$, and $m$ now denote the number of triples. On a present triple $xyz$, an outside vertex can complete at most two of its pairs. Hence
$$
\frac{9m^2}{\binom n2}\le \sum_{xy}d_{xy}^2
=\sum_{xyz\text{ present}}(d_{xy}+d_{xz}+d_{yz})
\le (2n-3)m .
$$
Consequently the limiting density is at most $2/3$. More precisely the final inequality discards $2N_1+2N_2$ where $N_i$ counts four-sets containing exactly $i$ present triples. Each such set contributes $i(3-i)$ slack. Stronger flag-algebra upper estimates are remembered from Razborov's work. The argument here lacks a sufficiently strong joint constraint on this slack and pair-degree variance to force $5/9$.

[Unedited session](../../scale/raw/w1D.md)
