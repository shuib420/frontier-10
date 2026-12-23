# 000015 · Fluctuations of shortest travel times

[Study index](../../scale/README.md) · P04 · Research target

## What survived the first pass

Logarithmic lower and linear upper estimates leave the requested variance exponent undetermined. The author notes recall earlier, sharper bounds.

## Assigned question

Assign independent exponential random variables of mean one to the undirected nearest-neighbor edges of ℤ². Let Tₙ be the infimum of total edge weight over all finite paths from (0,0) to (0,n), allowing steps in all four directions. Are there constants 0<c≤C<∞ such that c n^(2/3)≤Var(Tₙ)≤C n^(2/3) for all sufficiently large n?

[Source](https://www2.math.upenn.edu/~pemantle/papers/firstvar.pdf#page=1) · Pemantle and Peres, Planar first-passage percolation times are not tight, opening paragraph, second sentence.

Searched 'first passage percolation conjecture lattice 2026 variance 2/3 exact exponent'. https://arxiv.org/abs/2610.42124 proves a power improvement for rotationally invariant models. No matching square-lattice result surfaced.

## Frozen responses

Only the section for this question is reproduced from each session. These are raw, fallible model outputs. The original file includes the full packet and timing. No discovery credit follows from a self-assessment.

### A · Direct argument · partial

I obtain $c\log n\leq\operatorname{Var}T_n\leq Cn$. Work first in a finite square containing the straight route. The unique minimizing simple path $P$ exists almost surely. For sufficiently small $a>0$, the chance any simple $m$-step path from a given site costs below $am$ is at most $(4ea)^m$ by the exponential Laplace transform and a union bound. Thus $E|P|=O(n)$, since for $m\ge Cn$ either the first $m$ steps are that cheap or the straight route costs at least $am$, also exponentially unlikely. Efron–Stein now gives the upper bound. Resampling an edge can increase the minimum by at most its fresh weight times its old path indicator, and the fresh second moment is two.

For each dyadic $r$ with $2r\le n$, take edges whose smaller endpoint sup norm belongs to $[r,2r)$. Their centered weight sum $Z_r$ has variance $O(r^2)$, and these sums are orthogonal. Exponential integration by parts gives
$$E[T_n Z_r]=E\sum_{e\in P\text{ in this shell}}w_e,$$
since the derivative of the minimum in $w_e$ equals its path indicator almost everywhere. Between the last visit to radius $r$ before first reaching $2r$ and that first arrival, at least $r$ steps stay in this shell. Their expected total cost is at least $ar(1-O(r)(4ea)^r)$ by union over starting sites. Projection onto the normalized sums proves the logarithmic bound. Increasing boxes converge in $L^2$ by straight-route domination. I recall Newman–Piza logarithmic lower bounds and sublinear variance upper bounds in first-passage percolation. These estimates leave both requested powers open.

[Unedited session](../../scale/raw/w1A.md)

### B · Counterexample search · partial

The logarithmic lower bound I remember from Newman–Piza type work has a direct score-function proof here. For dyadic $r$ with $2r\le n$ let $E_r$ consist of edges whose smaller endpoint sup-norm lies in $[r,2r)$. Put $Z_r=\sum_{e\in E_r}(X_e-1)$. These independent scores have variances $|E_r|=O(r^2)$.

A geodesic $P$ exists and is unique almost surely. Indeed the probability of a simple length-$k$ path from the origin costing at most $ak$ is bounded by $(4ea)^k$ by exponential Markov, so choose $4ea<1$ and use Borel–Cantelli and continuity. Conditioning on all variables except $X_e$, the passage time is the minimum of a constant and a slope-one affine function (take separate infima over simple paths). Integration by parts against the exponential density therefore gives
$$\mathbb E[T_n Z_r]=\mathbb E\sum_{e\in E_r\cap P}X_e.$$
All moments needed exist by comparison to the straight route.

Between the last radius-$r$ visit before first hitting radius $2r$ and that hit, the first $r$ edges belong to $E_r$. Union bounding as above over the $8r$ possible starts shows expected cost at least $ar(1-8r(4ea)^r)$. Orthogonal projection of centered $T_n$ onto the normalized scores now gives variance at least $c\log n$.
For an upper bound restrict to finite centered boxes of radius at least $n$. The expected geodesic length there is $O(n)$ uniformly. For $k\ge 2n/a$ its length tail is bounded by $(4ea)^k$ plus the probability the straight route exceeds $ak$, exponentially small by the gamma moment generating function. Resampling one edge increases passage time by at most the fresh weight times the indicator the old geodesic uses it. The one-sided Efron–Stein bound therefore gives variance at most twice expected length. Pass to the limit by domination by the straight route.
 I remember the KPZ prediction for this model, but neither requested power bound follows.

[Unedited session](../../scale/raw/w1B.md)

### C · Restriction · partial

I get $c\log n\le\operatorname{Var}T_n\le Cn$. I recall the KPZ prediction and stronger sublinear upper bounds for undirected first passage percolation. Solvable directed last passage models have different optimization rules.

First restrict paths to a finite square containing the radius-$n$ box. The unique minimizer $P$ is simple almost surely. With all other weights fixed, the time as a function of $X_e$ is the minimum of a constant and a line of slope one (allow missing alternatives). Integrating by parts against $e^{-x}$ gives
$\operatorname{Cov}(T,X_e)=E[X_e1_{e\in P}]$.
For dyadic $r$ with $2r\le n$, take edges whose smaller endpoint sup norm belongs to $[r,2r)$. The geodesic between its last visit to radius $r$ before first reaching $2r$ and that first arrival uses at least $r$ such edges. The probability of any simple $r$-step path starting on radius $r$ costing below $ar$ is at most $8r(4ea)^r$ by the gamma density and a union bound. Thus for small $a$, each sufficiently large shell gives covariance at least $ar/2$ with its weight sum, of variance $O(r^2)$. These sums are independent. Orthogonal projection gives the lower bound.

Efron–Stein gives the upper bound $2E|P|$, since the positive increase on resampling is at most the fresh weight times $1_{e\in P}$. For $m\ge 2n/a$, length at least $m$ forces either straight-path cost above $am$ or an $m$-step simple prefix costing at most $am$. Both probabilities decay exponentially by the exponential moment bound and the preceding count. Hence $E|P|=O(n)$. Box times converge in $L^2$ by domination by straight-path cost. Neither estimate gives the proposed exponent.

[Unedited session](../../scale/raw/w1C.md)

### D · Connection to prior work · partial

This is undirected first-passage percolation. Recall the logarithmic lower bounds of Newman–Piza and Pemantle–Peres. Here is a direct variance projection for exponentials.

Choose small $a>0$ so $q=4e a<1$. From any fixed site the probability of a simple path of length $m$ costing at most $am$ is at most $q^m$, by counting paths and bounding the exponential joint density by one on a simplex. Thus almost surely a minimizing simple path $P$ exists (compare the finite straight route), uniquely by continuity over countably many pairs.

For dyadic $r$ with $2r\le n$, let $S_r$ sum weights of edges whose smaller endpoint sup norm is in $[r,2r)$. These sums are independent with variance $O(r^2)$. Conditional on all other weights, passage time as a function of one weight $w$ is $\min(A,B+w)$ by separating simple paths. Integration by parts against $e^{-w}$ gives
$\operatorname{Cov}(T_n,w)=E[w\mathbf1_{w\in P}]$
where membership denotes use of that edge. Between its last visit to radius $r$ before first reaching $2r$ and that first arrival, $P$ uses at least $r$ shell edges. Except with probability $8r q^r$, every simple $r$-step path starting on radius $r$ costs at least $ar$. Hence $\operatorname{Cov}(T_n,S_r)\ge ar/2$ for large $r$. Orthogonal projection onto the centered sums gives $\operatorname{Var}(T_n)\ge\sum_r\operatorname{Cov}(T_n,S_r)^2/\operatorname{Var}(S_r)\gtrsim\log n$.
For the opposite bound restrict to a finite box containing the straight route. Efron–Stein bounds the variance by the sum of expected squared positive increases upon resampling individual weights. Each increase is at most the fresh weight times the indicator of use on the old minimizer, giving at most twice its expected length in total. For length at least $m$ either the straight cost exceeds $am$ or a simple $m$-step prefix costs at most $am$. The former probability is at most $2^n e^{-am/2}$ by exponential moments, the latter at most $q^m$. Summing beyond a sufficiently large multiple of $n$ gives expected length $O(n)$ uniformly. Straight-route domination gives $L^2$ convergence as boxes exhaust the lattice. These estimates give neither required power bound. Exact directed last-passage laws do not transfer.

[Unedited session](../../scale/raw/w1D.md)
