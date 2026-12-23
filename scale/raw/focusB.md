# UTC start 2026-12-23T17:47:28Z · finish 2026-12-23T17:53:06Z

## 1 | partial

The exponent cannot increase. In a uniform random permutation two specified disjoint lists of length $k$ induce independent uniform patterns, by the symmetry independently permuting labels within each list. The expected count of ordered matching pairs is
$$\binom nk\binom{n-k}k/k!\le (e^3n^2/k^3)^k.$$
For $k=\lceil(e+\delta)n^{2/3}\rceil$ it tends to zero. Longer pairs have matching prefixes. This gives a one-sided obstruction only.

A sufficient condition for the proposed lower bound uses consecutive intervals partitioning each axis of the plot into $m=\lceil n^{2/3}\rceil$ parts. Form the bipartite graph of cells with at least two points. If it has $E$ edges and maximum degree $D>0$, greedy matching supplies at least $E/(2D)$ pairs. Pick two points per matched cell and assign one to each list, ordering cells by horizontal interval. Distinct vertical intervals force identical patterns. Thus $E\ge c mD$ suffices. This condition can fail completely. For $n=s^3$, split each axis into $s^2$ equal parts indexed cyclically and put one point in each cell $(i,i+j)$ for $0\le j<s$, assigning distinct coordinates within every part arbitrarily. Every part has exactly $s$ incident points as required. I recall the Gawron permutation twins problem and stronger general lower bounds than monotone subsequences give. These arguments leave the unrestricted lower bound open.

## 2 | obstruction

A candidate cannot occupy exactly two parallel planes. For a direction $v$ of point differences, take $u\perp v$ avoiding the finitely many other coincidence conditions from nonparallel differences. Then the projection count equals $|S|$ minus the sum of $m-1$ over lines parallel to $v$ containing $m\ge2$ points. Generic projections make $|S|$ even, so every such deficit must be even.

Write a two-layer set as $(A,0)\cup(B,1)$. Choose a horizontal functional with distinct values on each layer. The difference from the unique minimum of $A$ to the unique maximum of $B$ has uniquely maximized horizontal functional among cross-layer differences. No other cross-layer segment is parallel, since the vertical component fixes the scale. No within-layer segment is parallel either. The deficit is one.

More generally a candidate cannot occupy any odd number of parallel layers by projection onto their normal. In particular, it needs at least four layers in every orientation. This already forces $|S|\ge8$. Three noncollinear points exist by noncoplanarity and projecting normally to their plane forces at least six points. At six, no four can be coplanar since their plane would leave at most two further layers. In particular three collinear points are impossible by adjoining any fourth. Two distinct parallel segments are also impossible, since either they contain a collinear triple or their four endpoints are coplanar. Every difference direction therefore has deficit one, a contradiction.

For every horizontal functional on a layered candidate, a uniquely steepest cross-layer segment (functional increment divided by height increment) is impossible. For four or more layers parallel cross-layer segments of different lengths can coincide in direction, so the extremal argument stops there. I recall no complete construction.

## 3 | full

No. Take any positive multiple $n$ of three. For $j=0,\ldots,n-1$ put
$$\theta_j=\pi/6+\pi(j-1/3)/n,\qquad t_j=\tan\theta_j,\qquad P_j=(1+t_j^2,t_j+t_j^3).$$
Color $P_j$ by $j\bmod 3$. A pole would require $j\equiv(n+1)/3\pmod n$, impossible. The parameters are distinct modulo the period of tangent, and the ratio of the second coordinate to the first recovers $t_j$.

A vertical line meets this curve at most twice. A nonvertical line $y=mx+b$ cuts out
$$t^3-mt^2+t-m-b=0,$$
so no four are collinear. Three distinct parameters are collinear precisely when their pairwise product sum is one. Necessity follows by Viète, and sufficiency by choosing $m$ as their sum and $b$ as their product minus $m$. Expanding the cosine of the angle sum and dividing by the three nonzero cosines shows this condition is equivalent to
$$i+j+k\equiv1\pmod n.$$

For a same-color pair $i,j$ take the unique $k\equiv1-i-j\pmod n$. It has color $1+i\bmod 3$, hence is distinct from both. Thus every line through a same-color pair contains a third point of another color. This uses the familiar trigonometric group law on an acnodal cubic from ordinary-line constructions, derived here explicitly.

## 4 | partial

The three forbidden permutations are skew indecomposable, as one checks by testing whether any proper nonempty prefix consists of the largest entries. Thus skew sums of avoiders are unrestricted. If $F$ is the desired series and $J$ counts nonempty skew indecomposables, cutting at every skew boundary gives $F=1/(1-J)$.

There is a second independent restriction. In a direct sum decomposition into indecomposables, at most one component has size above one. Each such component has a descent and two of them would create 2143. Conversely a single nontrivial avoiding component with singleton components to either side works. The patterns 3142 and 263514 are directly indecomposable by checking prefixes. Both descents of any 2143 must lie within the sole nonsingleton component. Thus if $I$ counts nonempty direct indecomposables,
$$F=(1-x)^{-1}+(I-x)(1-x)^{-2}.$$
Every direct decomposable is skew indecomposable and conversely for skew decomposables, since two such boundaries would force the first entry both above and below the last. The series $H$ for permutations of size at least two indecomposable both ways consequently satisfies
$$H=I+J-(F-1)-x=(1-x)^2F-(1-x)+2-1/F-F.$$
This isolates the undetermined part. The proposed large Schröder identity is equivalent to $(F-1)^2+(x-1)(F-1)+x=0$ with $F(0)=1$. I lack a structural enumeration of $H$ closing that equation.

## 5 | partial

I recall the sharp Rademacher tail work of Hollom and Portier as relevant to this threshold. Here is an independent proof for all $n\le9$ and two coefficient regimes in arbitrary dimension.

Absorb signs and set $t=1/\sqrt7$. A coefficient at least $t$ suffices by conditioning on all other signs, since the two possible values are separated by at least $2t$. Otherwise $a_i^2\le ta_i$ gives $\sum a_i\ge1/t=7t$. At most three negative signs then imply a sum at least $t$, and the reverse event works by symmetry. The remaining case has $n\ge8$. For $n=8,9$ the probability covered is respectively $186/256$ and $260/512$, both sufficient.

A sufficient small-coefficient regime follows from the classical Berry–Esseen inequality with universal constant at most one. With $a_* =\max a_i$ the open central probability is at most
$$2t/\sqrt{2\pi}+2\sum a_i^3\le 2t/\sqrt{2\pi}+2a_*<1/2$$
for $a_*\le0.09$. The intermediate regime in dimensions ten and above remains outside these arguments. Seven equal coefficients give tail probability $58/128<1/2$ for any small increase in the threshold.

## 6 | partial

For continuous nonnegative $f$ increasing weakly to a peak at $p$ and decreasing weakly thereafter the proposed inequality is an equality. More generally the same holds if $|f|$ has this shape and is continuous and $V(f)=V(|f|)$.

Write $g=|f|$. For $x<y\le p$ consider an average at $x$ of radius $r$. If $r\le y-x$ it is at most $g(y)\le Mf(y)$ by continuity. Otherwise shrink the interval from the left by $2(y-x)$, leaving its right endpoint fixed. The resulting interval is centered at $y$ and all removed values are at most $g(y)$. Hence the original average is bounded by $Mf(y)$. Reflection handles the other side, so the maximal function has the same monotonicity and peak height.

Write $L,R$ for the end limits of $g$. For any bounded function with these limits, its difference from the corresponding step function has centered maximal function vanishing at either infinity. Indeed outside a fixed compact interval the error is arbitrarily small, while averages reaching the compact interval have radius tending uniformly to infinity. Taking differences of suprema thus gives end limits $\max(L,(L+R)/2)$ and $\max(R,(L+R)/2)$ for $Mf$, by direct step-function averaging. Their sum exceeds $L+R$ by $|L-R|/2$. Subtraction from twice the common peak proves equality. This verifies sharpness. I recall Kurka’s bounded variation estimate with a larger constant. Multiple peaks invalidate the removed-interval comparison and are unresolved here.

## 7 | partial

I get $K_d(R)\gtrsim_d R\sqrt{\log R}$. Write $Y=X+Z$ with optimal law for $X$ and density $p$ for $Y$. Gaussian differentiation gives $\nabla\log p(Y)=-E[Z\mid Y]$, so $d-b=I(p)$, the Fisher information. Comparing with a scaled smooth prior proportional to a squared smooth bump in the unit ball gives $I(p)\le C/R^2$, since convolution averages the prior score conditionally and Jensen applies. Integration by parts gives $d^2\le E|Y|^2I(p)$, hence $P(|X|\ge2cR)\ge c'$ for small fixed $c>0$ and large $R$.

Choose smooth $0\le w\le1$ vanishing below $c$ and one above $2c$. Set $F_U(t)=E[w(|U|/R)e^{it|U|}]$. Integration by parts against $w(|y|/R)y/|y|$ yields $|tF_Y(t)|\le C/R$ by the divergence bound and Cauchy–Schwarz. Replacing the weight by its value at $X$ costs $O(1/R)$. Where that weight is nonzero,
$$0\le|X+Z|-|X|-Z\cdot X/|X|\le |Z|^2/(2|X|)$$
by convexity and square-root concavity. Thus $|F_Y-e^{-t^2/2}F_X|\le C(1+|t|)/R$.

For $T=\sqrt{(\log R)/2}$ this implies $\int_{-T}^T|F_X|^2\le C/R$. Use the trivial bound up to $1/R$, then integrate $C/(Rt)^2$ up to one and $Ce^{T^2}(1+T)^2/R^2$ thereafter. Inserting the triangular weight $(1-|t|/T)_+$ only decreases the integral. Its Fourier transform is nonnegative and equals $T$ at zero, so diagonal terms alone give at least $T(c')^2/K_d(R)$ by Cauchy–Schwarz, proving the bound. 
For comparison $K_d(R)=O_d(R^2)$. The posterior mean estimator $m$ has risk at most $b$ everywhere on the ball. Indeed mix in a point mass of weight $h$. The new posterior means converge pointwise to $m$ by Gaussian positivity. The original-prior part of their risk is at least $(1-h)b$ after weighting, and optimality bounds total risk by $b$. Divide by $h$ and use bounded convergence on the added atom. Continuity then forces equality on the support. Uniqueness gives rotation invariance. The risk at $ze_1$ minus $b$ extends to an entire function by integrating $\sum_i(m_i(y)-z\delta_{i1})^2$ against the complex-shifted Gaussian and subtracting $b$. Its modulus is bounded by $(R+|z|)^2e^{(\Im z)^2/2}+d$ by Gaussian domination. At $3R$ it exceeds $4R^2-d-1$. Jensen's formula on disks centered there of radii $4R,8R$ bounds the zeros in the smaller by $O_d(R^2)$, counting all support radii. The gap remains.

## 8 | partial

Area strictly greater than four suffices for any connected measurable set. Given a base $x,y$ in the set, the signed area as the third vertex varies is a continuous real function attaining zero. Connectedness would force its range inside $(-1,1)$ if unit area were avoided. Consequently the set lies in a strip of width $4/|x-y|$. A positive-area set supplies two nonparallel bases, so their bounded strip intersection ensures finite diameter $D$. Its projection along any base has length at most $D$, giving area at most $4D/|x-y|$. Taking bases tending to diameter proves the claim. The same argument only needs interval projections in the normals of determined directions.

Conversely the open disk of area $4\pi/(3\sqrt3)$ avoids unit area, since the maximum inscribed triangle in its closure is equilateral and has area exactly one. To see this, a maximizing triangle in the closed disk has vertices on the circle by linearity in each vertex. The circumradius formula gives area $2r^2\sin A\sin B\sin C$, maximized at equal angles by log concavity. A global maximizing triangle cannot have an interior vertex since moving it normally to the opposite side increases area. Thus the open disk strictly avoids the maximum. The general measurable case lacks the interval step.

## 9 | partial

The exponent is necessary for every fixed $\beta$. Let $P$ denote simple walk and $Q=(I+P)/2$. With $p_s=Q^s(0,\cdot)$ put $g=\sum_{s<T}p_s$. Then
$$(I-P)g=2(\delta_0-p_T),\quad \|p_T\|_\infty\lesssim_d T^{-d/2},\quad
\sum_z\sum_{e\sim0}|g(z+e)-g(z)|\lesssim_d\sqrt T.$$
Indeed the Fourier multiplier of $Q$ is nonnegative and bounded by $e^{-c_d|\theta|^2}$ on the frequency cube, giving the heat bound and $g(z)\le g(0)\lesssim_d\sqrt T$. For the gradient, generate each step by choosing a uniform coordinate and making a lazy one-dimensional step there. Conditional on coordinate counts the final displacements are independent centered binomials $\mathrm{Bin}(2m,1/2)-m$. Their shift distance in $\ell^1$ is twice the modal mass, $O((1+m)^{-1/2})$. Averaging over $m\sim\mathrm{Bin}(s,1/d)$ by a Chernoff bound and summing proves the claim.

For each vertex $x$ sum the identity at $X_j-x$ from first visit through $n-1$, omitting unvisited vertices. Replace $P$ by the actual conditional transition operator. The new left sides telescope in expectation to at most $g(0)ER_n$ in total, since $g\ge0$. The correction at step $j$ summed over active $x$ is at most $C\sqrt T$ by the gradient bound (subtract the current value), and vanishes unless an unused edge is incident. Each such step has conditional probability at least $1/(2d\beta)$ of discovering an edge. At most $dR_n$ edges are discovered. The delta terms sum to $n$, yielding
$$n\lesssim_{d,\beta}(\sqrt T+nT^{-d/2})ER_n.$$
Choose $T=\lceil n^{2/(d+1)}\rceil$. This proves the reverse bound, leaving the upper bound open.

## 10 | partial

Random sampling gives an upper bound logarithmic in the order $q$ without coordinatization. A projective plane has $v=q^2+q+1$ points and lines and line size $q+1$. For large $q$ keep points independently with probability $4\log(q)/(q+1)$. A given line is empty with probability at most $q^{-4}$. Its probability of at least $16\log q$ retained points is at most $(e/4)^{16\log q}$ by the binomial upper-tail inequality. The union bound over $v$ lines tends to zero. Bounded orders can use the entire plane.

On the other hand $C=2$ already fails for $q\ge3$. If $s$ points meet every line once or twice, precisely $\binom s2$ lines meet them twice by uniqueness of joins. Hence
$$s(q+1)=v+\binom s2.$$
The resulting quadratic has discriminant $(2q+3)^2-8v=-4q^2+4q+1<0$. More generally, summing $(i-1)(i-C)\le0$ over line sizes $i$ gives $s(s-1)-Cs(q+1)+Cv\le0$, excluding any fixed $C<4$ for large orders by the negative leading term of the discriminant. This two-moment argument stops at four. I recall the bounded blocking set problem, but cannot close the gap to a constant.

## 11 | partial

The balanced five-part cyclic blow-up attains the proposed count. Each pentagon must use one vertex from each part since its five successive part increments $\pm1$ sum to a multiple of five, hence have equal sign. The product of part sizes is maximized by smoothing any two differing by at least two.

A local upper bound recovers the formula for $n=5,6$. Fix a vertex of degree $a$ and write $B$ for its $n-1-a$ nonneighbors other than itself. Each pentagon through it has one middle edge $xy$ in $B$, and the two neighbors of the fixed vertex must come respectively from $N(x)$ and $N(y)$. Those two candidate sets inside its neighborhood are disjoint by triangle-freeness. Their size product is at most $\lfloor a^2/4\rfloor$. Mantel’s inequality on $B$ gives at most
$$\lfloor a^2/4\rfloor\lfloor(n-1-a)^2/4\rfloor$$
pentagons through the vertex. For $n=5,6$ this is at most one and two respectively, and summing then dividing by five and flooring proves the desired counts. For $n=7$ this method permits five instead of four. I recall the Grzesik and Hatami–Hladký–Král’–Norine–Razborov pentagon density results and work of Lidický and Pfender on the exact problem. I have not reproduced a general exact proof.

## 12 | partial

The standard Erdős–Rado induction gives $n!(k-1)^n$. For a family avoiding the requested sunflower, a maximal pairwise disjoint subfamily has at most $k-1$ members. Their union meets every member. Some point belongs to at least a $1/(n(k-1))$ fraction, and deleting it from those members preserves distinctness and sunflower avoidance, since a common core would just regain that point. Induct from at most one empty set.

A lower obstruction can be amplified from any fixed uniformity. Given a sunflower-free family of $M$ sets of size $r$, take independent copies on $m$ disjoint grounds and all unions choosing one set per copy. In a sunflower of $k$ such unions, each coordinate must consist of identical sets or $k$ distinct sets forming a sunflower. Indeed a repeated set equals the local common intersection and all other sets contain it, forcing equality by uniformity. Thus every coordinate is constant, contradicting distinctness. This forces $C\ge M^{1/r}$, in particular $C\ge k-1$ from singletons. For $k=3$, five edges of a pentagon avoid three disjoint edges and three concurrent edges, yielding $C\ge\sqrt5$. I recall the stronger logarithmic-base bounds of Alweiss, Lovett, Wu and Zhang and subsequent improvements. None of these arguments supplies a constant base.

## 13 | full

No. Take $n=14,k=6$ and distinguish six core points $U=\{\infty\}\cup\mathbb Z_5$. Use ten triples
$$\{\infty,i,i+1\},\qquad \mathbb Z_5\setminus\{i,i+2\}\quad(i\in\mathbb Z_5).$$
Exactly one of each complementary pair is selected, so these triples intersect pairwise. Every pair occurs twice. For finite pairs count diagonals avoiding them. The side $01$ leaves only $24$, while the diagonal $02$ leaves $13,14$. Sides gain one triple through infinity. Let $F$ contain all six-sets containing a selected triple. It is intersecting.

Every core subset $D$ of size zero, one or two can be written $H\setminus J$ for selected triples. Use identical triples for zero. For a singleton take a triple containing it and the other triple through the remaining pair. For a pair take a triple containing it, with third point $x$. Of the five triples through $x$, exactly $2+2-1=3$ meet that pair, so choose another for $J$. Augment $H,J$ by three outside points each to realize any prescribed outside difference of size $o\le3$. Take $3-o$ common points and $o$ extra points for $J$, all disjoint from the prescribed difference.

Also every unselected triple $D$ works with $o\le2$. Use $J=U\setminus D$, selected, and $H=D\cup\{x\}$ for $x\in J$. Every four-set contains a selected triple since the complement pair meets only $5+5-2=8$ selected triples. Add $2-o$ common outside points, the prescribed $o$ to $H$ and $1+o$ fresh ones to $J$. Thus the count is at least
$$22\sum_{o=0}^3\binom8o+10\sum_{o=0}^2\binom8o=2416>2380=\sum_{j=0}^5\binom{13}j.$$
This is the six-point design construction I associate with work on intersecting-family differences.
