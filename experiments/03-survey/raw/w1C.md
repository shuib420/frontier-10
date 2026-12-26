# UTC start 2026-12-23T17:41:49Z | UTC finish 2026-12-23T17:46:37Z

## 1 | partial

I get $c\log n\le\operatorname{Var}T_n\le Cn$. I recall the KPZ prediction and stronger sublinear upper bounds for undirected first passage percolation. Solvable directed last passage models have different optimization rules.

First restrict paths to a finite square containing the radius-$n$ box. The unique minimizer $P$ is simple almost surely. With all other weights fixed, the time as a function of $X_e$ is the minimum of a constant and a line of slope one (allow missing alternatives). Integrating by parts against $e^{-x}$ gives
$\operatorname{Cov}(T,X_e)=E[X_e1_{e\in P}]$.
For dyadic $r$ with $2r\le n$, take edges whose smaller endpoint sup norm belongs to $[r,2r)$. The geodesic between its last visit to radius $r$ before first reaching $2r$ and that first arrival uses at least $r$ such edges. The probability of any simple $r$-step path starting on radius $r$ costing below $ar$ is at most $8r(4ea)^r$ by the gamma density and a union bound. Thus for small $a$, each sufficiently large shell gives covariance at least $ar/2$ with its weight sum, of variance $O(r^2)$. These sums are independent. Orthogonal projection gives the lower bound.

Efron–Stein gives the upper bound $2E|P|$, since the positive increase on resampling is at most the fresh weight times $1_{e\in P}$. For $m\ge 2n/a$, length at least $m$ forces either straight-path cost above $am$ or an $m$-step simple prefix costing at most $am$. Both probabilities decay exponentially by the exponential moment bound and the preceding count. Hence $E|P|=O(n)$. Box times converge in $L^2$ by domination by straight-path cost. Neither estimate gives the proposed exponent.

## 2 | partial

I recall the graceful tree conjecture. Here are explicit constructions with the additional path constraint. Write $u_i$ for the child of $v_i$ other than $v_{i+1}$, for $0\le i<h$. Use the requested spine labels, which consume differences $n-1$ through $n-h$.

If every $u_i$ is a leaf, $n=2h+1$. Give $u_{2j}$ label $h-j$ and $u_{2j+1}$ label $h+1+j$. Together they fill the interval from $\lfloor h/2\rfloor+1$ to $2h-\lceil h/2\rceil$, and the differences at $v_i u_i$ are $h-i$. The singleton is immediate.

Also suppose $h\ge2$ and only $u_{h-2}$ is internal among these side children, with two leaves. Then $n=2h+3$. Label $u_0,u_1$ by $h+2,h+1$, respectively. For $j\ge1$ give $u_{2j},u_{2j+1}$ the labels $h+1-j,h+2+j$ whenever present. This fills a contiguous block. The differences are $h+2,h+1$ and then $h+1-i$ for $2\le i<h$, leaving $h,1$.

For $h=2$ the remaining labels $2,5$ work. For $h=3$ replace the side labels by $4,3,2$ in order and use $6,5$ on the two children of $u_1$. The five differences are $4,5,1,3,2$. For $h=2p\ge4$, the side block runs from $p+2$ to $3p+1$ and $u_{h-2}$ has label $p+2$. The two unused labels $p+1,3p+2$ work. For $h=2p+1\ge5$, the block runs from $p+2$ to $3p+2$, with $u_{h-2}$ labeled $3p+2$. Use $p+1,3p+3$. These are longest spines. This does not cover unrestricted side trees.

## 3 | partial

For the lonely runner problem I get a mixed criterion permitting a dense initial block and a lacunary tail. Sort the speeds, set $\delta=1/(k+1)$ and suppose $k\ge2$. Choose $1\le s\le k$ with $2s<k+1$. Put $A=\sum_{i\le s}a_i$. If $s<k$, require
$$
a_{s+1}\ge A(1+2\delta)/(1-2s\delta),
\qquad a_{i+1}/a_i\ge(1+2\delta)/(1-2\delta)\quad(s<i<k).
$$

On the time circle each of the first $s$ speeds excludes $a_i$ open arcs of total length $2\delta$. The common good set thus has measure at least $1-2s\delta$ and at most $A$ components, giving a closed interval of length at least $(1-2s\delta)/A$. For speed $b$, any interval of length $(1+2\delta)/b$ contains a whole good interval $[(m+\delta)/b,(m+1-\delta)/b]$, since successive starts are $1/b$ apart. Apply this successively to the tail, retaining length $(1-2\delta)/b$ each time. All previous inequalities persist. With $s=1$ it suffices that every ratio be at least $(k+3)/(k-1)$. Repetitions can be removed if the remaining list satisfies this test with the original $\delta$. For $k=1$ use $1/(2a_1)$.

Separately, if no speed is divisible by $k+1$, use $1/(k+1)$ directly. These arguments leave general clustered speeds with divisibility obstructions unresolved.

## 4 | partial

For the graph reconstruction conjecture I recover all disconnected or regular graphs and a class with distinguishable degree groups. The deck determines $e(G)$ by summing card edge counts and dividing by $n-2$, hence determines each deleted degree by subtraction. It also determines the induced count of every graph $F$ of order $s<n$, by summing counts over cards and dividing by $n-s$.

Connected graphs have at least two connected cards, by deleting leaves of a spanning tree. Disconnected graphs have at most one, since only a singleton component can disappear and $n\ge3$. In the disconnected case recover multiplicities of connected component types descending in size. For each connected $F$ subtract from its induced count all occurrences within larger components already recovered. Each remaining occurrence is exactly one component. In the regular case reinsert the missing vertex adjacent precisely to vertices whose degrees dropped.

More generally suppose there is a degree $d$ such that after removing one occurrence of $d$ from the original degree multiset, no two distinct remaining degree values are consecutive. Select a card with deleted degree $d$. Each vertex of current degree $b$ had degree $b$ or $b+1$, and exactly one belongs to the remaining degree set. Join the reinserted vertex precisely to those of original degree $b+1$. This also handles arbitrary irregular degree sets with gaps of at least two. When consecutive degrees persist in every card's original population, this inference can be ambiguous. I have no general resolution.

## 5 | partial

I recall Hadwiger's illumination conjecture. The bound holds under a quantitative rounding hypothesis, including nonsmooth bodies. After an invertible affine change suppose $B_2^4\subset K\subset rB_2^4$ with $r<(1-\cos^2(\pi/8)/2)^{-1/2}$. In each of two orthogonal coordinate planes take eight equally spaced unit directions. For any $x\in\partial K$, one planar projection of $-x$ has norm at least $\|x\|/\sqrt2$. Choose its nearest direction $v$ in angle. Then $t=-x\cdot v\ge\|x\|\cos(\pi/8)/\sqrt2>0$ and
$$
\|x+tv\|^2=\|x\|^2-t^2<1.
$$
The interior ball suffices. Pulling back directions and normalizing preserves illumination.

Separately all bodies with unique supporting hyperplane everywhere need only five directions, the coordinate axes and the normalized negative all-ones vector. For each unit outward normal some direction has negative dot product. If points arbitrarily close along that ray were outside the interior, separating unit normals there would have a subsequential limit supporting at the original point with nonnegative dot product, contradicting uniqueness.

The cube needs 16 since distinct vertices require different open orthants, and all 16 diagonal directions suffice. Neither the rounding condition nor smoothness is automatic, so the general bound remains open here.

## 6 | partial

For the Hadwiger–Nelson problem I get a restriction on regular hexagon schemes. Take a regular hexagon tiling of side $s<1/2$ with a single color on each open tile. If $s>1/(2\sqrt3)$, seven colors are necessary. Indeed the central tile and its six neighbors have pairwise center distances $d\in\{\sqrt3s,3s,2\sqrt3s\}$. Each contains an open disk of radius $\sqrt3s/2$. For all these distances $|d-1|<\sqrt3s$, using $\sqrt3s>1/2$ and $\sqrt3s<1$. Thus points on the center line in the two disks can be chosen at distance one. Boundary conventions cannot help.

Seven suffice for $1/(\sqrt{21}-2)<s<1/2$. Index centers on a triangular lattice with basis angle $60^\circ$ and length $\sqrt3s$. Color $(a,b)$ by $a+3b\pmod7$. Equal colors give differences $(p,q)$ satisfying $p^2+pq+q^2\equiv0\pmod7$, hence distinct same-color centers are at least $\sqrt{21}s$ apart. Tile diameters are below one and distinct same-color tiles are separated by at least $(\sqrt{21}-2)s>1$. Assign boundary points to any incident tile. This obstruction leaves arbitrary six-colorings undecided, even general tilings.

## 7 | partial

Write $N(G)$ for the requested count. In the cycle double cover setting there are exact composition laws. Take disjoint connected simple bridgeless cubic graphs $G_1,G_2$. Delete one vertex in each and join the three exposed neighbors across by any matching. Then $N(G)=N(G_1)N(G_2)$. Alternatively delete one edge in each and match the exposed endpoints across. Then $N(G)=2N(G_1)N(G_2)$.

Indeed a circuit crossing either cut uses exactly two distinct cut edges. For the three-edge cut, if $x_{ij}$ counts circuits using pair $i,j$, each sum $x_{ij}+x_{ik}=2$, hence every pair occurs once. Closing each side's paths through its deleted vertex recovers covers, and the inverse splices paths uniquely by pair. For the two-edge cut there are two crossing circuits. Closing on each side by the deleted edge again recovers covers. The two paths on each side are distinct since in a cubic graph the three incident edge pairs at any vertex each occur once by the same equations. Thus both bijections of paths give distinct circuit multisets, recoverable by restriction. Splicing gives simple circuits since the sides are disjoint. The outputs remain connected and bridgeless as the pieces stay connected after deletion (a cubic cut vertex would imply a bridge) and every edge lies on a cycle by rerouting through the opposite piece.

Both formulas preserve the asserted lower bound, by vertex counts. Starting with $K_4$ gives equality throughout: its covers are the four triangles or three quadrangles, since $3a+4b=12$ and no circuit repeats. I lack the general bound for pieces without these decompositions.

## 8 | partial

Form the graph joining every pair with product strictly below $-1/2$. For 41 points this graph must contain an odd cycle of length at least five. In fact its independence number is at most 20.

Indeed for $m$ independent vectors (in the graph sense), all off-diagonal products lie in $[-1/2,1/2]$. Let $p(t)=t^4-t^2/4$. The dimension-five spherical harmonic kernel of degree four is proportional to $Q(t)=t^4-2t^2/3+1/21$. To verify positivity directly, project the symmetric tensor $x^{\otimes4}$ orthogonally to the trace-free subspace. Its polynomial on $y$ is
$$
(x\cdot y)^4-\tfrac23(x\cdot y)^2\|y\|^2+\tfrac1{21}\|y\|^4.
$$
It is harmonic by differentiation, and the correction terms are multiples of $\|y\|^2$, orthogonal to trace-free tensors by contraction. Thus $Q$ gives a Gram matrix. With $t_{ij}=x_i\cdot x_j$, Cauchy–Schwarz on the five eigenvalues of $\sum x_ix_i^T$ gives $\sum t_{ij}^2\ge m^2/5$. Consequently
$$
3m/4\ge\sum p(t_{ij})\ge (5/12)m^2/5-m^2/21=m^2/28.
$$
Equality at 21 forces $\sum x_ix_i^T=(21/5)I$ and every off-diagonal square zero or $1/4$. Each row would have $4(21/5-1)$ nonzero off-diagonal entries, impossible. Thus the graph on 41 vertices cannot be bipartite. A triangle would give a negative squared norm for the sum of its vectors. Since antipodal pairs form isolated edges by the original constraint, the odd cycle uses only non-antipodal vertices. This Delsarte-type argument leaves at most 18 antipodal pairs, but does not exclude the odd cycle.

## 9 | partial

For planar self-avoiding walks I get $E\|v_n\|^2\ge c n^{2/3}$ by endpoint reflection. I recall the predicted $3/4$ distance exponent and qualitative sub-ballisticity results, which do not give this prediction.

Write $Y=\|v_n\|$ and $M=EY^2$. Every walk has maximal absolute coordinate $r\ge (\sqrt{n+1}-1)/2$ by counting lattice sites. Fix a deterministic tie rule selecting a signed coordinate in which the maximum $r$ is reached. Reflect the suffix after its first visit to that coordinate level across the level line. Earlier vertices are strictly below the level and the reflected suffix stays on or above it, so this preserves self-avoidance. The new endpoint has selected coordinate $z=2r-b\ge r$, where $b$ is the old endpoint coordinate in this direction.

For walks with $Y\le u$, each output has at most $4(2\lfloor u\rfloor+1)$ preimages. Specify the direction and integer $b$ to recover $r=(z+b)/2$ and undo the reflection at the first hit. Uniform counting and Markov's inequality now yield, for large $n$,
$$
1\le M/u^2+4(2\lfloor u\rfloor+1)P(Y\ge\sqrt n/3)
\le M/u^2+36(2u+1)M/n.
$$
Take $u=n^{1/3}$. Together with $Y\le n$ this confines the logarithmic liminf and limsup to $[2/3,2]$. The reflection loses multiplicity and the packing bound only gives square-root spatial extent. Neither controls the predicted typical scale.

## 10 | partial

I recall Turán's tetrahedron problem. The limit exists since restricting any admissible family on $n$ points to a uniform $m$-subset ($3\le m<n$) preserves density in expectation and preserves admissibility. Thus extremal densities decrease.

Partition into three nearly equal groups cyclically indexed. Include all transversal triples and triples with two points in group $i$ and one in $i+1$. Four points either contain three in one group, split $2+2$ with one forbidden orientation, or split $2+1+1$ with a forbidden triple from the repeated group and its predecessor. The density tends to $2/9+1/3=5/9$. Within the class invariant under all within-group permutations and cyclic rotation of three equal groups of size at least four, this is optimal: monochromatic triples force a tetrahedron and the two repeated-group orientations cannot both be included. All other types are in the construction.

For unrestricted families of size $m>0$, let $d_{ij}$ count triples through each pair. For an included triple the sum of its three pair degrees is at most $3+2(n-3)=2n-3$, since each outside point extends at most two pairs. Sum over included triples and apply Cauchy–Schwarz:
$$
9m^2/\binom n2\le \sum d_{ij}^2\le(2n-3)m.
$$
Thus the limiting density is at most $2/3$. I recall sharper flag algebra bounds. The symmetry restriction is substantial: averaging families over permutations need not produce an admissible integral family with the same density, so the restricted optimum leaves a gap.

## 11 | partial

I obtain a sublinear power upper bound using a weak annular hitting estimate. I recall Kesten's sharper $O(t^{2/3})$ bound for planar diffusion-limited aggregation.

For all sufficiently large integer $s$, a simple walk starting at sup distance $2s$ from a lattice point $x$ has probability at least $p>0$ of forming a closed loop surrounding $x$ before reaching distance $s$. Here is justification via the standard planar invariance principle. Divide space by $s$ and time by $s^2$. From a limiting start on the sup sphere, travel within $1.5<\|z\|_\infty<3$ to $(1.6,0)$, then follow straight segments successively to
$$
(2.4,0),(2.4,2),(-2,2),(-2,-2),(2,-2),(2,1).
$$
A thin open uniform tube forces the first horizontal and last vertical segments to cross by opposite-side crossings of a small square about $(2,0)$. Lattice edges intersect only at shared vertices or by overlap. The intervening loop has winding one by straight-line homotopy to the indicated polygon closed at that crossing. Brownian full support gives positive tube probability. The invariance principle on any convergent subsequence of scaled starts and compactness give uniform positivity.

For connected $B$ of sup diameter at least $r$, any $x\in B$ connects in $B$ to distance $r/2$. Such loops at scales $s<r/10$ meet $B$. Applying the strong Markov property at successive factor-four scales bounds each first-hit atom from infinity by $Cr^{-\beta}$ for some $\beta>0$.

After first reaching sup radius $r$, reaching $2r$ requires a chronological path of $r$ additions from the old cluster. In $m$ further steps its probability is at most
$(2r+1)^2 4^r\binom mr(Cr^{-\beta})^r$
by parent tracing and conditional probabilities. This decays exponentially for $m\le c r^{1+\beta}$ with small $c$. Taking $r=\lceil(t/c)^{1/(1+\beta)}\rceil$ and using $R_t\le t$ gives $ER_t=O(t^{1/(1+\beta)})$. Packing gives only $\Omega(\sqrt t)$ below. Matching powers remain unresolved.

## 12 | partial

I recover a lower bound in the spirit of Angel, Balka and Peres: every proposed $a<1$ fails. Consider the walk up to its first hit of $H=2^d$. Its final excursion from 0 to $H$ has the law of a walk from 0 conditioned to hit $H$ before returning to 0, by independence of successive attempts.

For such a successful crossing of $[0,2m]$, record all visits to $m$. Their count is geometric on the positive integers with parameter $1/m$: after each visit, the chance to hit an endpoint before returning is $1/m$ by gambler's ruin, equally split between endpoints. Conditioning on upper exit leaves the count unchanged. The segment through the first midpoint hit and the segment from the last midpoint visit to upper exit are independent successful crossings of the two halves, independent of the count. Indeed the strong Markov property separates the first approach, the failed midpoint excursions, and the final successful excursion. Conditioning specifies success of the approach and the final exit side.

Recurse on both halves, stopping at width one. Taking internal levels only, the left selections, all midpoint visits, then the right selections form a nondecreasing subsequence. At width $2m$ there are $H/(2m)$ independent counts of mean $m$ and variance at most $m^2$, with independence across levels by the decomposition. The total has mean $Hd/2$ and variance $O(H^2)$ by a geometric sum, hence exceeds $Hd/4$ with probability tending to one.

For $a<1$ take $0<\epsilon<1-a$ and the largest dyadic $H\le\sqrt n/(\log n)^\epsilon$. The first hit precedes $n$ with high probability by reflection and the $O(n^{-1/2})$ maximum binomial atom bound. Thus $Hd/4$ dominates the proposed threshold. No upper bound with fixed logarithmic exponent follows, so $a\ge1$ remains undecided.
