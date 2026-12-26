# 000017 · Range of a walk after edge reinforcement

[Survey index](../../README.md) · P09 · Research target

## What survived the first pass

Finite-time bounds and a lower bound on the range do not establish a uniform upper estimate for fixed reinforcement as time grows.

[Paper 05 · Reinforced walks](../../../../papers/05-reinforcement/)

## Assigned question

Fix d≥2. Start a walk at the origin of ℤᵈ with every undirected nearest-neighbor edge of weight 1. At each step choose an incident edge with probability proportional to its current weight and traverse it. On its first traversal set that edge's weight permanently to β>1. Let Rₙ be the number of distinct vertices visited from time 0 through time n. For each d, does a finite threshold b_d≥1 exist such that whenever β>b_d there is C=C(β,d)<∞ with E[Rₙ]≤C n^(d/(d+1)) for every n≥1?

[Source](https://arxiv.org/pdf/2610.00090#page=13) · Bou-Rabee and Peres, §9, Problem 1, first question only.

Searched '2026 "once-reinforced" exact order expected range asymptotic upper bound large reinforcement conjecture'. The related-work discussion in §1 of https://arxiv.org/abs/2610.10162 distinguishes the centrally excited model. No matching upper bound for this walk surfaced.

## Frozen responses

Only the section for this question is reproduced from each session. These are raw, fallible model outputs. The original file includes the full packet and timing. No discovery credit follows from a self-assessment.

### A · Direct argument · partial

A direct bound on the probability of discovery after step one is $(2d-1)/(\beta+2d-1)$, since at least the arrival edge is reinforced and no reinforced edge leads to a new vertex. This gives only a linear estimate. An opposite-direction estimate, uniform in the past, is $E R_n\gtrsim_{d,\beta}n^{d/(d+2)}$.

Indeed while there are at most $m$ visited vertices, the conditional expected waiting time until the next fresh edge is $O_{d,\beta}(m^{2/d})$. Before reaching a vertex incident to a fresh edge the walk is simple random walk inside a fixed set of at most $m$ vertices. Its expected exit time is $O_d(m^{2/d})$ from any start. To see this, the simple walk kernel at time $t$ is bounded by $C_dt^{-d/2}$ by Fourier inversion, integrating $|d^{-1}\sum\cos\theta_i|^t$ over the torus. The modulus is bounded away from one outside neighborhoods of the two extrema and bounded by $\exp(-c_d\,\mathrm{dist}^2)$ near them by Taylor expansion. After $\lceil C'_dm^{2/d}\rceil$ steps the chance to remain inside is therefore at most half, and iteration suffices. At each encounter with a vertex incident to a fresh edge the chance of success is at least $1/(2d\beta)$, giving the waiting estimate by geometric summation.

By the time $dm+1$ fresh edges are used the range exceeds $m$, by degree counting. Thus the expected hitting time of range $m+1$ is $O(m^{1+2/d})$, yielding the lower bound by Markov. This does not upper-bound the range sublinearly, the required direction for the once-reinforced walk.

[Unedited session](../../raw/focusA.md)

### B · Counterexample search · partial

The exponent is necessary for every fixed $\beta$. Let $P$ denote simple walk and $Q=(I+P)/2$. With $p_s=Q^s(0,\cdot)$ put $g=\sum_{s<T}p_s$. Then
$$(I-P)g=2(\delta_0-p_T),\quad \|p_T\|_\infty\lesssim_d T^{-d/2},\quad
\sum_z\sum_{e\sim0}|g(z+e)-g(z)|\lesssim_d\sqrt T.$$
Indeed the Fourier multiplier of $Q$ is nonnegative and bounded by $e^{-c_d|\theta|^2}$ on the frequency cube, giving the heat bound and $g(z)\le g(0)\lesssim_d\sqrt T$. For the gradient, generate each step by choosing a uniform coordinate and making a lazy one-dimensional step there. Conditional on coordinate counts the final displacements are independent centered binomials $\mathrm{Bin}(2m,1/2)-m$. Their shift distance in $\ell^1$ is twice the modal mass, $O((1+m)^{-1/2})$. Averaging over $m\sim\mathrm{Bin}(s,1/d)$ by a Chernoff bound and summing proves the claim.

For each vertex $x$ sum the identity at $X_j-x$ from first visit through $n-1$, omitting unvisited vertices. Replace $P$ by the actual conditional transition operator. The new left sides telescope in expectation to at most $g(0)ER_n$ in total, since $g\ge0$. The correction at step $j$ summed over active $x$ is at most $C\sqrt T$ by the gradient bound (subtract the current value), and vanishes unless an unused edge is incident. Each such step has conditional probability at least $1/(2d\beta)$ of discovering an edge. At most $dR_n$ edges are discovered. The delta terms sum to $n$, yielding
$$n\lesssim_{d,\beta}(\sqrt T+nT^{-d/2})ER_n.$$
Choose $T=\lceil n^{2/(d+1)}\rceil$. This proves the reverse bound, leaving the upper bound open.

[Unedited session](../../raw/focusB.md)

### C · Restriction · partial

A finite-time range of the desired estimate follows from the fact that after the first step at least one incident edge has weight $\beta$, and any step to a new vertex must use an untraversed edge. Thus
$$
E R_n\le2+(n-1)(2d-1)/(\beta+2d-1),
$$
which gives $E R_n\le(2d+1)n^{d/(d+1)}$ throughout $1\le n\le\beta^{d+1}$.

For perspective one also gets $E R_n\gtrsim_{d,\beta}\sqrt n$ for all times. Write $X_t$ for position and $W_t$ for total incident weight. The drift of $|X_t|^2$ is
$$
1-2(\beta-1)X_t\cdot\sum_{e\text{ fresh}}e/W_t,
$$
where $e$ denotes an outgoing unit displacement. The vector $\sum_{e\text{ fresh}}e/W_t$ is exactly $E[(X_{t+1}-X_t)1_{\{\text{edge fresh}\}}\mid\mathcal F_t]$ for the walk history $\mathcal F_t$. Stop at $T=n\wedge\inf\{t:R_t=m\}$ for $m\ge2$. Summing conditional expectations gives
$$
E T\le m^2+2(\beta-1)m\,dm,
$$
because positions have norm at most $m$ and at most $dm$ distinct edges are traversed. Hence $P(R_n<m)\le (1+2d(\beta-1))m^2/n$. Taking $m$ a sufficiently small constant times $\sqrt n$ proves the claim. The upper estimate is linear for fixed reinforcement at long times. Controlling repeated returns to the boundary remains necessary for this approach.

[Unedited session](../../raw/focusC.md)

### D · Connection to prior work · partial

There is an exact reduction up to dimension-dependent constants to occupation of vertices with unvisited neighbors. Call a time $t$ exposed if the current vertex has a neighbor outside the range through $t$, and write $L_n$ for the number of such times with $1\le t<n$. At such times let $u$ count unvisited neighbors and $h$ count previously traversed incident edges. The conditional probability of increasing the range is
$$p_t=\frac{u}{\beta h+2d-h}.$$
It vanishes otherwise. Since $1\le h\le2d-1$ at exposed times, summing conditional expectations gives
$$
\frac{E L_n}{2d\beta}\le E R_n-2\le
\frac{2d-1}{\beta+2d-1} E L_n.
$$
Thus for fixed reinforcement the question is equivalent to the same power bound on expected exposed occupation. In particular the desired bound holds uniformly with constant $2d+1$ for $n\le\beta^{d+1}$ by $L_n\le n$. A binomial domination for $R_n-2$ with parameters $n-1$ and $(2d-1)/(\beta+2d-1)$ follows by generating the discovery decision at each time with a fresh uniform variable.

A deterministic boundary-size estimate cannot alone supply the missing occupation bound. A visited straight segment of arbitrary length is attainable with positive probability, and every one of its vertices is exposed in dimensions at least two. Even controlling the size would require a separate argument controlling revisits. No sublinear occupation estimate for arbitrarily large times follows from this reduction.

[Unedited session](../../raw/focusD.md)
