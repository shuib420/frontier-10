# 000014 · Radius of a growing planar cluster

[Study index](../../scale/README.md) · P03 · Research target

## What survived the first pass

Area bounds and probabilistic estimates for the growing cluster give different exponents. Matching the exponents is essential to the target.

## Assigned question

Start with A₀={(0,0)} on the square lattice ℤ². Given Aₜ, let B consist of Aₜ and all its nearest neighbors. Add to Aₜ one site sampled from the limiting law, as m tends to infinity, of the first site of B hit by a simple symmetric nearest-neighbor walk from (m,0). Use fresh randomness at each step. For Rₜ=max{|x|+|y| : (x,y)∈Aₜ}, do there exist 1/2<α<1 and 0<c≤C<∞ such that c t^α≤E[Rₜ]≤C t^α for all sufficiently large t?

[Source](https://arxiv.org/pdf/1705.06095#page=4) · Benjamini and Yadin, Definition 1.1 and Conjecture 1.2, d=2. The planar entrance law is specified by a start tending to infinity.

Searched '2026 "diffusion-limited aggregation" lower bounds growth radius Z^2 solved DLA'. https://arxiv.org/abs/2610.37625 excludes certain shapes and proves linear boundary growth. No two-sided power law for the expected radius surfaced.

## Frozen responses

Only the section for this question is reproduced from each session. These are raw, fallible model outputs. The original file includes the full packet and timing. No discovery credit follows from a self-assessment.

### A · Direct argument · partial

I obtain $c\sqrt t\le E R_t\le C t^{2/3}$ using the classical discrete Beurling estimate, following the idea of Kesten's DLA radius bound. The form invoked is that a planar simple random walk from outside radius $r$ about a site has probability at most $C/\sqrt r$ to reach unit distance while avoiding a connected lattice obstacle joining that site to outside radius $r$. This is the inward annulus crossing estimate. Enlarging the inner radius by a fixed factor only changes the constant.

The first hit is always a new site since each old site is surrounded by $B$. Thus $t+1\le1+2R_t(R_t+1)$. While $R_s\ge r$, the connected set $B$ has Euclidean diameter at least $r/\sqrt2$. From any candidate site in $B$ it reaches distance at least $r/(2\sqrt2)$. By the cited estimate the conditional probability of adding that particular site is at most $C/\sqrt r$, uniformly from sufficiently far starting points and hence in the limit.

If radius $2r$ is reached by time $t$, trace parents of the attaining site, each an older neighbor, backwards to the last ancestor at radius $r$. The first $r$ forward steps from that ancestor were added in order while radius was at least $r$. Union over ancestors, step directions and ordered times bounds the probability by
$$4r\,4^r\binom tr(C/\sqrt r)^r\le4r(4eCt/r^{3/2})^r.$$
Taking $r=\lceil A t^{2/3}\rceil$ for large $A$ and using $R_t\le t$ proves the claim. No matching power follows.

[Unedited session](../../scale/raw/w1A.md)

### B · Counterexample search · partial

I recall Kesten's planar DLA upper bound. Here is its counting step using the classical discrete Beurling estimate as an input. In the form needed, simple random walk starting outside radius $2r$ around $x$ has probability at most $C r^{-1/2}$ to reach radius one without hitting a nearest-neighbor path joining radius one to radius $r$ in the intervening annulus (absolute changes in the inner radius only change the constant). This is a named theorem, not proved here.

Every addition lies outside the occupied cluster and adjacent to it, since the walk cannot first enter $B$ at an occupied site. For a proposed addition $x$ with $\|x\|_1\ge R/2$, its occupied neighbor connects to the origin through occupied sites. This path crosses the annulus around $x$ out to Euclidean radius $R/4$. The estimate, applied before taking the starting-point limit, bounds conditional addition probability by $C'R^{-1/2}$. An ineligible site has probability zero.

If $R_t\ge R$, follow earlier occupied parents backwards from a radius-$R$ site for $k-1$ steps, $k=\lfloor R/2\rfloor$. These $k$ sites are all in the outer region. Union bounding their locations and ordered birth times gives
$$\Pr(R_t\ge R)\le 4R\,4^{k-1}\binom tk(C'R^{-1/2})^k.$$
For $R\ge A t^{2/3}$ with $A$ large the bound is $O(R2^{-k})$, so tail summation gives $\mathbb E R_t=O(t^{2/3})$. Packing gives $t+1\le1+2R_t(R_t+1)$. No matching exponent or strict improvement of the lower exponent follows.

[Unedited session](../../scale/raw/w1B.md)

### C · Restriction · partial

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

[Unedited session](../../scale/raw/w1C.md)

### D · Connection to prior work · partial

For this planar diffusion-limited aggregation rule I get
$\sqrt{(t+1)/2}-1\le E R_t\le C(t+1)^{2/3}$.
A first entry from outside $B$ cannot be in $A_t$, so the cluster is connected with $t+1$ sites. The diamond count $1+2R(R+1)$ gives the lower estimate.

I use the standard planar Beurling harmonic measure estimate underlying Kesten's DLA bound. For a finite connected set of diameter $d\ge1$ in $\mathbb Z^2$, simple walk harmonic measure from infinity at any single site is at most $C/\sqrt d$. Here $B$ is connected and contains the origin and a site at Euclidean distance at least $R_t/\sqrt2$. Thus after the first time radius $r$ is attained, each specified next site has conditional probability at most $C'/\sqrt r$ at every subsequent step, with zero allowed.

To reach $2r$ by time $t$, trace successive earlier neighboring parents back from a first site at radius $2r$ until the cluster at first radius $r$. Reversing gives a path of at least $r$ additions. Its first $r$ steps have at most $(2r+1)^2 4^r$ choices including the initial site. For any prescribed increasing addition times, conditional multiplication after the stopping time bounds the probability by $(C'/\sqrt r)^r$. Hence
$$
P(R_t\ge 2r)\le(2r+1)^2\binom tr(4C'/\sqrt r)^r
\le(2r+1)^2(4eC't/r^{3/2})^r .
$$
Choosing $r=\lceil K(t+1)^{2/3}\rceil$ with $K$ large makes the base at most $1/2$. Using $R_t\le t$ gives the upper estimate. Neither the strict improvement over the lower power nor matching growth follows.

[Unedited session](../../scale/raw/w1D.md)
