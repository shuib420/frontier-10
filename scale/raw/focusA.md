# Role A | UTC start 2026-12-23T17:46:10Z | UTC finish 2026-12-23T17:51:51Z

## 1 | partial

I obtain the exponent $3/5$ by a method I recall from work on permutation twins by Bukh and collaborators. Set $t=\lfloor n^{1/5}\rfloor$. Run $\lfloor t^2/20\rfloor$ rounds on surviving entries. Take the first $6t^3$ survivors by index and group consecutive entries in their *value* order into triples. The sum of triple widths is at most $n$, so at most $n/(4t^2)$ triples have width exceeding $4t^2$. For sufficiently large $t$ at least $t^3$ narrow triples remain.

For each of the three value ranks within a triple, order the triples by the index of their corresponding entry. Two orders have a common subsequence of length $t$. Indeed label each triple by its three longest common subsequence lengths ending there, one per pair of orders. Any two triples occur in the same relative order in at least two orders, so the corresponding coordinate distinguishes them. Counting labels proves the claim.

Use the corresponding two entries of each selected triple in those common orders. Their comparisons agree because the value intervals are disjoint. Delete the initial batch and all surviving entries in the selected intervals, at most $6t^3+t(4t^2+1)$ deletions per round, so there are always enough survivors. Concatenation works because every future entry lies outside every selected interval and occurs later. This gives $\Omega(n^{3/5})$. The three-order estimate and deletion cost do not yield $2/3$.

## 2 | partial

Here is an exact finite reduction. For each linear subspace $W$ spanned by differences of points let
$$
h(W)=\sum_{\varnothing\ne A\subseteq S,\ \mathrm{span}(A-A)=W}(-1)^{|A|-1}.
$$
For each nonzero $u$ the number of projections equals $\sum_{W\subseteq u^\perp} h(W)$. Indeed each nonempty fiber contributes one by inclusion-exclusion. Consequently the condition is equivalent to even $h(W)$ in dimensions zero, one and two. Necessity follows by choosing a normal with kernel containing $W$ but no difference outside $W$ (avoid finitely many proper subspaces of $W^\perp$) and inducting on dimension. In particular $S$ must span affinely, since the sum of all $h$ is one. Each difference direction must have even total excess $\sum_L (|S\cap L|-1)$ over its occupied parallel lines.

This also rules out centrally symmetric examples by a separate argument. Translate the center to zero. Generic parity requires even cardinality, excluding the center. Choose a normal perpendicular to a point. Zero occurs and the other values pair off, contradicting evenness. 
In fact $|S|\ge 8$. Orthogonally project along any difference onto a plane. The resulting set still has even projection counts in that plane, spans the plane, and has fewer points. It has even size by a generic direction. Four planar points spanning the plane cannot work. With three collinear, a line joining the fourth to any of them gives a direction occurring in just one pair, yielding three distinct values along its normal. With no three collinear, each pair would have to be parallel to its complementary pair. For vertices $0,a,b,c$ with $a,b$ independent the first two parallelisms force $c=a+b$, which is not parallel to $a-b$. Thus at least six projected points are necessary, proving the claim by evenness of $|S|$. Existence at larger sizes is unresolved here.

## 3 | full

No. Use the usual circle-group construction on a real singular cubic, with parameters shifted off all color boundaries. For any multiple $n$ of three, take
$$
T=\{(j+1/3)/n:j=0,\ldots,n-1\},\quad
t_x=\tan(\pi(x+1/6)),\quad
P_x=(1+t_x^2,t_x(1+t_x^2)).
$$
No $x$ is a third-integer, so all tangents are finite. The slope from the origin recovers $t_x$, and these are distinct. Color by $\lfloor 3x\rfloor$. A line gives a nonzero polynomial of degree at most three in $t_x$, so four points cannot be collinear.

For three distinct parameters the collinearity determinant with columns $1,1+t^2,t+t^3$ equals the Vandermonde determinant times $t_x t_y+t_y t_z+t_z t_x-1$ by expansion. The cosine addition formula therefore gives collinearity exactly when $x+y+z$ is integral. Given two distinct points of one color, choose $z=-x-y\pmod 1$. This belongs to $T$ since $-2/3\equiv 1/3\pmod 1$ in numerator units. It cannot belong to the same open third of the unit interval, because three numbers in that third have sum strictly between consecutive integers. Thus it is distinct from both and supplies a third point of another color. Every candidate monochromatic line is excluded.

## 4 | partial

I get an exact recursion by insertion of the maximum. Given an avoider split as $L R$, insert the new largest entry at that gap if and only if both tests pass.

* No descent pair $a,b$ in $L$ (arbitrary positions) has $b$ smaller than some $c$ of $R$.
* There are no $a\in L$ and subsequence $b,c,d,e$ of $R$ with $d<a<b<e<c$.

Indeed any new forbidden occurrence must use the inserted entry as its maximum. The first test excludes precisely $a,b,\max,c$ with $b<\min(a,c)$, the two forbidden length-four patterns together. The second excludes precisely the remaining pattern. Each child has a unique parent by deletion. Thus starting from the empty word, replacing every word by all its passing children at each step enumerates without multiplicity.

I computed the counts through degree nine by those two loops, obtaining $1,1,2,6,22,90,394,1806,8558,41586$. These agree with the proposed large Schröder series shifted by one, as checked by squaring the radical to obtain $F^2-(3-x)F+2=0$. But counts of passing gaps alone do not give a succession rule. Both 231 and 321 have four gaps passing, with child gap counts respectively $4,4,5,5$ and $3,4,5,5$ as multisets. I lack a derivation of the quadratic equation valid in all degrees.

## 5 | partial

Set $s=1/\sqrt7$. If some $|a_i|\ge s$, condition on all other signs. The two possible sums differ by at least $2s$, so at most one is in $(-s,s)$. At the opposite extreme the classical Berry–Esseen inequality (using the known universal constant $0.56$ for independent summands) gives
$$
P(|X|<s)\le 2\Phi(s)-1+1.12\sum_i|a_i|^3
\le s\sqrt{2/\pi}+1.12\max_i|a_i|.
$$
Here $X$ denotes the sum, with variance one, and the open endpoints only help. This proves the claim for maximum coefficient at most $0.175$. In particular these two cases suffice whenever at most seven coefficients are nonzero, since then at least one reaches $s$.

A universal weaker conclusion follows from $E X^4=3-2\sum a_i^4\le3$. Writing $p=P(X^2\ge1/7)$, Cauchy–Schwarz applied to the covariance of $X^2$ and this event gives $(6/7)(1-p)\le\sqrt{2p(1-p)}$, hence $p\ge18/67$. Seven equal coefficients show the threshold itself cannot increase, since mass $70/128$ lies exactly at absolute value $s$. I have no proof at the stated threshold for general intermediate maxima.

## 6 | partial

Equality holds for nonnegative monotone functions. For nondecreasing $f$, every fixed-radius average is nondecreasing by translation, so the supremum is too. The limit at positive infinity is $a_+$ by fixed-radius comparison and the global upper bound. At negative infinity, half the interval has average at most $f(x)$ and half at most $a_+$, giving limsup at most $(a_-+a_+)/2$. For each fixed center, averages as the radius tends to infinity converge to that midpoint by Cesàro convergence on each half. This proves the matching lower bound and the claimed equality. Reflection handles nonincreasing functions. Thus the coefficient cannot increase.

More generally, for $g=|f|$ those same infinite-radius averages give $Mg\ge (|a_-|+|a_+|)/2$. Its end limits are exactly the larger of that midpoint and the corresponding end value. Indeed for any sequence of centers tending to the right, approximate the supremum to vanishing error. Along a subsequence the radii are bounded, giving the right limit of $g$, or tend to infinity. In the latter case any fixed compact transition interval has negligible relative length and at most half the interval lies to the left of it. This gives the asserted upper bound, and fixed radii and infinite radii supply the lower bound. The missing step is control of interior oscillations, the sharp centered maximal variation problem associated with Kurka's nonsharp bound.

## 7 | partial

I get $R\sqrt{\log R}\lesssim_d K_d(R)\lesssim_d R^2$. Write $f=\mu_R*\phi$ for the output density, $m(y)=y+\nabla\log f(y)$ for the posterior mean (differentiate the Gaussian density). Orthogonality gives $b=d-I(f)$ with $I(f)=\int |\nabla f|^2/f$. A competitor with density proportional to $(1-|x|^2/R^2)_+^2$ has Fisher information $O_d(R^{-2})$ by scaling, which convolution can only decrease by conditional Jensen on its score. Thus $\|\nabla f\|_1=O_d(R^{-1})$ by Cauchy–Schwarz. Uniqueness gives rotational symmetry. The radial density $p(r)=|\mathbb S^{d-1}|r^{d-1}f(re_1)$ satisfies $\sup p\le\|\nabla f\|_1$ by integrating $-p'$ toward infinity and dropping the nonpositive term.

Take a Schwartz probability density $H$ with smooth Fourier transform supported in the unit ball (square a real bandlimited Schwartz function and normalize). Put $T=\sqrt{\log R}$ and $\widehat G(\xi)=\widehat H(\xi/T)e^{|\xi|^2/2}$ in angular frequencies. Then $\int G=1$ and $\int |xG(x)|dx\lesssim_d (1+T)^{O_d(1)}e^{T^2/2}$ by Fourier inversion with up to $d+2$ integrations by parts in a largest coordinate. Hence
$$
\|\mu_R*(T^d H(T\cdot))-f\|_1=\|f*G-f\|_1\le\|\nabla f\|_1\int |xG(x)|dx=o(1).
$$
Annuli of half-width $C/T$ around support radii thus carry at least half the output probability for fixed large $C$, proving the lower bound.

For the upper bound, $h(z)=\int\sum_j(ze_{1j}-m_j(y))^2\phi(y-ze_1)dy-b$ vanishes on support radii. Indeed mixing in a point mass at $re_1$ gives right derivative $h(r)$ by differentiating the integrated minimum quadratic loss (bounded by an integrable multiple of both densities since estimates stay bounded). Thus $h\le0$ on $[0,R]$ and averages to zero. This entire function has $h(3R)\ge4R^2-d$ and modulus $O(R^2 e^{32R^2})$ on $|z-3R|\le8R$ by Gaussian domination. Jensen's formula bounds zeros within $4R$ by $O(R^2)$. The orders remain separated.

## 8 | partial

One sufficient extra hypothesis is connectedness, and a weaker one is that the orthogonal projection onto the normal of some near-diameter chord contains the interval between the extreme projected values, possibly omitting endpoints. For bounded $A$ of diameter $D>0$, choose $x,y\in A$ at distance $L>D/2$. If the normal projection is an interval, and area one is absent, every point has distance at most $2/L$ from the line $xy$. Otherwise the intermediate projected value at distance $2/L$ would give area one. The width along the line is at most $D$, so $|A|\le4D/L<8$. If $A$ is connected one may take $L\uparrow D$, giving $|A|\le4$. If $A$ is unbounded and connected, choose any two distinct points as base. The same argument traps the set in a strip. Positive area gives three noncollinear points, hence two nonparallel strips, whose bounded intersection contradicts unboundedness.

In general an exact necessary condition for avoidance is that, for every direction and every fiber at normal coordinate $s$ with longitudinal coordinates $B_s$, the positive differences $(B_s-B_s)\cap(0,\infty)$ avoid every $2/|t-s|$ with $t\ne s$ an occupied normal coordinate. This follows by taking the base on that fiber. Large area alone does not give interval projections by the argument above, so the disconnected case remains open here.

## 9 | partial

A direct bound on the probability of discovery after step one is $(2d-1)/(\beta+2d-1)$, since at least the arrival edge is reinforced and no reinforced edge leads to a new vertex. This gives only a linear estimate. An opposite-direction estimate, uniform in the past, is $E R_n\gtrsim_{d,\beta}n^{d/(d+2)}$.

Indeed while there are at most $m$ visited vertices, the conditional expected waiting time until the next fresh edge is $O_{d,\beta}(m^{2/d})$. Before reaching a vertex incident to a fresh edge the walk is simple random walk inside a fixed set of at most $m$ vertices. Its expected exit time is $O_d(m^{2/d})$ from any start. To see this, the simple walk kernel at time $t$ is bounded by $C_dt^{-d/2}$ by Fourier inversion, integrating $|d^{-1}\sum\cos\theta_i|^t$ over the torus. The modulus is bounded away from one outside neighborhoods of the two extrema and bounded by $\exp(-c_d\,\mathrm{dist}^2)$ near them by Taylor expansion. After $\lceil C'_dm^{2/d}\rceil$ steps the chance to remain inside is therefore at most half, and iteration suffices. At each encounter with a vertex incident to a fresh edge the chance of success is at least $1/(2d\beta)$, giving the waiting estimate by geometric summation.

By the time $dm+1$ fresh edges are used the range exceeds $m$, by degree counting. Thus the expected hitting time of range $m+1$ is $O(m^{1+2/d})$, yielding the lower bound by Markov. This does not upper-bound the range sublinearly, the required direction for the once-reinforced walk.

## 10 | partial

I obtain an $O(\log q)$ cap in every plane of order $q$. In the standard projective-plane parameters there are $v=q^2+q+1$ points and equally many lines, each of size $q+1$. For large $q$, choose each point independently with probability $p=4\log(q)/(q+1)$. Each line is empty with probability at most $q^{-4}$. Writing $X$ for its chosen count, $E 2^X=(1+p)^{q+1}\le q^4$, so
$$
P(X\ge 16\log q)\le q^{4-16\log 2}.
$$
The union bound over lines makes the total failure probability less than one. For bounded orders one can use all points and enlarge the implicit constant.

There is also a simple restriction on a possible constant. Put $s=|S|$ and let $x_L$ be its line counts. Summing $(x_L-1)(x_L-C)\le0$ and counting ordered pairs gives
$$
s(s-1)-C(q+1)s+Cv\le0.
$$
In particular $C<4$ is impossible for sufficiently large orders, because the discriminant is $(C^2-4C)q^2+O_C(q)$. Arbitrarily large orders exist over prime fields. Neither this second-moment inequality nor independent sampling resolves a constant cap of four or larger.

## 11 | partial

I recall the pentagon density theorem of Grzesik and independently Hatami, Hladký, Král’, Norine and Razborov, and the exact extremal result associated with Lidický and Pfender. I do not reproduce those flag algebra computations. Here is a direct proof for minimum degree at least $2n/5$.

If there is a pentagon $v_0\ldots v_4$, its induced subgraph is chordless since any chord would create a triangle. Every vertex has at most two neighbors on it because these must be independent. Summing the five degrees gives at least $2n$ and hence equality throughout. Partition vertices by the pair of cycle neighbors, placing a vertex in $V_i$ when its pair is $v_{i-1},v_{i+1}$ (indices modulo five). Vertices of the same or nonconsecutive classes share a neighbor, so only consecutive classes may have edges.

Each pentagon consequently projects to a closed walk of five steps $\pm1$ modulo five. Its sum is an odd multiple of five, forcing all steps equal. Thus it uses each class once, and a fixed transversal yields at most one unoriented pentagon. The product of the class sizes is at most the stated expression, since transferring one vertex from a class to another smaller by at least two increases a positive product. The same argument proves the bound for any graph mapping homomorphically to a pentagon. Complete balanced blow-ups attain it. What is missing from this direct proof is the case of lower minimum degree without such a map.

## 12 | partial

The classical Erdős–Rado sunflower induction proves the explicit threshold $(k-1)^n n!$. For $n=1$, $k$ distinct singletons suffice. For larger $n$, take a maximal disjoint subfamily. If it contains at least $k$ sets they have common empty core. Otherwise its union has at most $n(k-1)$ elements and meets every set. Some element belongs to more than $(k-1)^{n-1}(n-1)!$ members. Deleting it from just these members preserves distinctness, and induction gives a sunflower that lifts on adding the element back to every petal set.

A related restriction yields the desired exponential estimate. If each nonempty residual family $\{A\setminus B:A\in\mathcal F,\ B\subseteq A\}$ for $|B|<n$ has a hitting set of size at most a fixed $D$, repeated branching on these transversals yields $|\mathcal F|\le D^n$. Indeed at depth $i$ each branch fixes an $i$-subset and its children still cover all members containing that subset. Each terminal leaf represents one member. Sunflower avoidance alone only supplies a transversal of size $(n-i)(k-1)$ by the elementary argument. I recall much stronger logarithmic-base results following Alweiss–Lovett–Wu–Zhang, but have no constant-base proof.

## 13 | full

No. Take $n=7,k=3$, let $H=\{2,3,4\}$ and $U=\{5,6,7\}$, and use the Hilton–Milner family
$$
\mathcal F=\{H\}\cup\{A\in\tbinom{[7]}3:1\in A,\ A\cap H\ne\varnothing\}.
$$
All members other than $H$ share 1 and meet $H$. The empty difference is available. Every singleton is available as well. Using strings for triples, witnesses for $1,2,5$ respectively are $123\setminus234$, $123\setminus134$ and $125\setminus123$. Permuting within $H$ and within $U$ covers the rest.

There are at least fifteen different two-element differences. The three pairs inside $H$ occur by symmetry from $123\setminus145$. All nine pairs crossing from $H$ to $U$ occur from $125\setminus134$. The three pairs joining 1 to $U$ occur from $125\setminus234$. These types are disjoint. Thus there are at least $1+7+15=23$ differences, whereas the proposed bound is $1+6+15=22$. In fact this list is exhaustive. No difference contains two elements of $U$ because no member does. A member containing 1 loses it against every other member containing 1, and loses its entire intersection with $H$ against $H$. Thus pairs joining 1 to $H$ cannot occur either.
