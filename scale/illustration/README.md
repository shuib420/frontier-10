# Three forbidden patterns reduce factorial growth to an exponential bound

**Calibration example.** This is a true corollary of an exact earlier result. This page is for studying perceived novelty. The reader test used a shorter statement and a slightly weaker constant, recorded in [the assignments](../reader/). It did not show readers this page.

There are 2,432,902,008,176,640,000 ways to order twenty objects. Suppose you exclude any ordering that contains a subsequence in the same relative order as 2143, 3142 or 263514. Positions need not be adjacent. How many orderings can remain, at any size?

**Claim.** For every positive integer $n$, the number $a_n$ of surviving permutations is at most $6^{n-1}$. Consequently the surviving fraction tends to zero. [Lean checks the last implication from a recurrence to this count bound](Six.lean).

## What the headline leaves out

[Bloom and Burstein, §4, pp. 14–19](https://arxiv.org/pdf/1410.0230#page=14) already counted them exactly. Their preprint appeared in 2014 and was revised in 2015. Their large Schröder enumeration gives the generating function for nonempty permutations

$$
A(x)=\sum_{n\ge1}a_nx^n=\frac{1-x-\sqrt{1-6x+x^2}}{2}.
$$

Differentiating gives $(1-6x+x^2)A'=(x-3)A+1+x$. Equating coefficients for $n\ge2$ yields

$$
(n+1)a_{n+1}+(n-2)a_{n-1}=(6n-3)a_n.
$$

Since the second term on the left is nonnegative and $6n-3<6(n+1)$, each successive count is at most six times the preceding one. Start from $a_1=1$ and $a_2=2$. The ratio $6^{n-1}/n!$ tends to zero by the ratio test.

The Lean theorem assumes the starting counts and recurrence. It does not verify the classification of permutations or the generating function. The entire apparent advance comes from throwing away a nonnegative term in a recurrence obtained from an older exact answer.

The reader test used the bound $6^n/3$. Substituting $x=1/6$ in $A$ gives $1/3$, and each nonnegative summand is at most that total. The proof on this page was written after the reader packets were locked. 

[Check exact counts through eight](counts.py) · [Original control](../sources/controls.json) · [Formal reduction](Six.lean)
