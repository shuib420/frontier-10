UTC start 2026-12-23T17:40:36Z · finish 2026-12-23T17:45:28Z

## 1 | partial

The logarithmic lower bound I remember from Newman–Piza type work has a direct score-function proof here. For dyadic $r$ with $2r\le n$ let $E_r$ consist of edges whose smaller endpoint sup-norm lies in $[r,2r)$. Put $Z_r=\sum_{e\in E_r}(X_e-1)$. These independent scores have variances $|E_r|=O(r^2)$.

A geodesic $P$ exists and is unique almost surely. Indeed the probability of a simple length-$k$ path from the origin costing at most $ak$ is bounded by $(4ea)^k$ by exponential Markov, so choose $4ea<1$ and use Borel–Cantelli and continuity. Conditioning on all variables except $X_e$, the passage time is the minimum of a constant and a slope-one affine function (take separate infima over simple paths). Integration by parts against the exponential density therefore gives
$$\mathbb E[T_n Z_r]=\mathbb E\sum_{e\in E_r\cap P}X_e.$$
All moments needed exist by comparison to the straight route.

Between the last radius-$r$ visit before first hitting radius $2r$ and that hit, the first $r$ edges belong to $E_r$. Union bounding as above over the $8r$ possible starts shows expected cost at least $ar(1-8r(4ea)^r)$. Orthogonal projection of centered $T_n$ onto the normalized scores now gives variance at least $c\log n$. 
For an upper bound restrict to finite centered boxes of radius at least $n$. The expected geodesic length there is $O(n)$ uniformly. For $k\ge 2n/a$ its length tail is bounded by $(4ea)^k$ plus the probability the straight route exceeds $ak$, exponentially small by the gamma moment generating function. Resampling one edge increases passage time by at most the fresh weight times the indicator the old geodesic uses it. The one-sided Efron–Stein bound therefore gives variance at most twice expected length. Pass to the limit by domination by the straight route.
 I remember the KPZ prediction for this model, but neither requested power bound follows.

## 2 | partial

The extreme tree with all internal vertices on the prescribed path always works. Write $n=2h+1$, where $h$ is its height, and $r=\lfloor h/2\rfloor$. The singleton is trivial. Give the spine the required labels. Its differences are $2h,2h-1,\ldots,h+1$. Its unused labels are $r+p$, $1\le p\le h$. For the extra leaf at each even spine index $2j<h$, its difference is $u+p$ with $u=r-j$. At each odd index $2j+1<h$ its difference is $u+(h+1-p)$ with $u=h-r-1-j$.

If $h=2r$, the even group has offsets $1,\dots,r$, the odd group $0,\dots,r-1$. If $h=2r+1$, the groups have offsets $0,\dots,r$ and $1,\dots,r$ respectively. In the group beginning at one set the variable part ($p$ or $h+1-p$) equal to $u$, and in the group beginning at zero set it equal to $u+1$. This takes disjoint initial and terminal blocks of $p$ exhausting all labels. The resulting differences are precisely all evens and all odds in $[1,h]$.

As a separate diagnostic I found witnesses through 29 vertices by recursively forming unordered pairs of full subtrees of each possible size, trying deepest spines and backtracking over unused labels with distinct unused differences. This is computational evidence only. The graceful tree conjecture is related, but would not supply these forced labels. Branching off the spine introduces extra internal edges unhandled here.

## 3 | partial

I recognize the lonely runner conjecture. Two stress tests show tightness and a sufficient arithmetic condition. Write $q=k+1$ and let $\|x\|$ denote distance to the integers. For speeds $1,\ldots,k$, arrange $0,t,\ldots,kt$ modulo one in cyclic order. Some cyclic gap is at most $1/q$, including zero in case of coincidence, so some $\|it\|\le1/q$. Equality in the minimum requires every gap to equal $1/q$, equivalently $t$ modulo one is $b/q$ with $\gcd(b,q)=1$. This also verifies the conjecture for this family.

More generally any tuple avoiding multiples of $q$ works at $1/q$. Here is a reduction allowing multiples. Take an integer $2\le p\le q/2$ and suppose exactly $s<p$ speeds are coprime to $p$, all others divisible by $p$. If the divisible subtuple admits a time $t_0$ at the required threshold, consider $t_0+j/p$, $0\le j<p$. Divisible speeds retain their positions. Each coprime speed visits a translated regular $p$-gon, so the open forbidden arc of length $2/q\le1/p$ eliminates at most one choice. A good choice survives. For instance this proves the claim if the divisible speeds divided by $p$ avoid multiples of $q$, using $t_0=1/(pq)$. After common-factor removal, a minimal counterexample in $k$ must consequently have at least $p$ speeds prime to each prime $p\le q/2$. These restrictions do not exclude all tuples.

## 4 | partial

For the Kelly–Ulam reconstruction problem, disconnected graphs and graphs with disconnected complement cannot supply counterexamples. A connected graph has at least two connected cards, by removing leaves of a spanning tree. A disconnected graph has at most one connected card when $n\ge3$, since the deleted vertex must be an isolated component and all remaining vertices must form a single component. Thus the deck detects disconnectedness.

For every graph type $H$ on $h<n$ vertices the number $N(H)$ of induced copies is the sum of the respective counts in all cards divided by $n-h$, since each vertex subset inducing $H$ survives exactly that many deletions. For a disconnected graph, work downwards in size over connected $H$. Each copy lies wholly in a component. Subtract from $N(H)$ the total contributed by already recovered larger components, using each component's multiplicity. The remainder counts components isomorphic to $H$, because equal-sized connected components contribute only themselves and smaller ones cannot contribute. No component of order $n$ must be recovered. This proves reconstruction, including arbitrary repeated components.

Complementing every card gives the complement deck, proving the second assertion. This leaves graphs connected on both sides. In that case the single unknown component is too large for the counting identity, and I lack a way to recover it.

## 5 | partial

For the Hadwiger illumination problem, parallelotopes force the exact proposed bound. An invertible affine change preserves illumination by transforming each direction by its linear part and normalizing. At a cube vertex $s\in\{-1,1\}^4$ the illuminating vectors must satisfy $s_i v_i<0$ for every coordinate. These sixteen requirements are pairwise disjoint. The sixteen normalized sign vectors suffice, by choosing opposite signs at all saturated coordinates of any boundary point.

This extends to $K=K_1\times K_2$ for planar convex bodies each with a unique outer unit normal at each boundary point. For either factor take the three unit directions spaced by $120^\circ$. For each boundary normal one direction has negative inner product with it. This implies illumination. Otherwise there would be arbitrarily small positive steps staying outside the interior. Separating their endpoints from the interior with unit normals and passing to a convergent subsequence yields a supporting normal at the starting point with nonnegative inner product, violating uniqueness. Interior starting points allow any direction. Pair the directions independently and normalize in four dimensions. Both factors admit simultaneous sufficiently small positive steps by convexity, so nine suffice.

The cube directions themselves fail even on the sign-symmetric cross-polytope at a coordinate vertex, where three outward increments dominate one inward decrement. I have no general bound of sixteen for arbitrary nonsmooth bodies.
## 6 | partial

The standard seven-color hexagon construction for Hadwiger–Nelson uses a triangular lattice of centers with basis vectors of length $d$ meeting at $60^\circ$, where $1/(\sqrt7-2/\sqrt3)<d<\sqrt3/2$. Assign every point to a nearest center, breaking ties arbitrarily. The perpendicular bisectors to the six neighboring centers bound a hexagon of circumradius $d/\sqrt3$. Color center $(i,j)$ in lattice coordinates by $i+3j\pmod7$. For equal colors the difference $(a,b)$ satisfies $a^2+ab+b^2\equiv0\pmod7$ by substitution. Distinct such centers are at least $d\sqrt7$ apart. Thus same-cell distances are below one, and same-color distances across cells exceed one.

There is a precise six-color obstruction for this construction if one insists that the closed radius-$d/\sqrt3$ disks around like-colored centers have mutual gap greater than one. A center and its six neighbors have pairwise center distances at most $2d$, and $2d-2d/\sqrt3<1$. All seven must therefore differ under that rule. This does not exclude exploiting the actual shapes or other partitions. I recall de Grey's lower bound of five, without reproducing it. Neither that result nor this calculation rules out unrestricted six-colorings or supplies one.

## 7 | partial

Write $N(G)$ for the number in the question. From disjoint bridgeless cubic graphs $G_i$ delete one edge $a_ib_i$ each and insert $a_1a_2,b_1b_2$. The resulting simple cubic graph is connected and bridgeless. The new edges lie on a cycle, and old cycles using a deleted edge can be rerouted via the other side. Then
$$N(G)=2N(G_1)N(G_2).$$

At every cubic vertex each pair of incident edges occurs exactly once among the circuits, by solving the three pair-sum equations with right side two. Hence no circuit repeats. Exactly two circuits cross the new cut, since a crossing uses both cut edges. Restricting each to each side gives a simple path that closes with the deleted edge. Together with the internal circuits these recover a cover on each side. Conversely each pair of covers permits exactly two pairings between their paths. Both give covers by simple circuits, and the path pairings are recoverable since the paths differ already at their first edges. This proves the formula without symmetry factors.

On $K_4$ lengths must sum to twelve, so there are either four triangles or three quadrilaterals. Each option uses all circuits of its length and works. Thus repeated joins of $K_4$ attain exactly $2^{n/2-1}$ by induction. Any violation would also propagate under joining with $K_4$. 
There is another exact join. Delete a vertex from each graph and match their three neighbors across sides. Each remainder is connected since a cubic cut vertex would force a bridge. Every old cycle through the vertex can again be rerouted through the other remainder, and each new edge lies on a cycle using another matched edge. Crossing circuits use two of the three cut edges. Since each cut edge appears twice, each pair occurs once. Close each restricted path through the deleted vertex on its side. Conversely the pair rule at the deleted vertices forces a unique matching of crossing paths, giving $N(G)=N(G_1)N(G_2)$. The target multiplies exactly since two vertices disappeared. These stress tests leave the exponential cycle double cover conjecture open for graphs without such decompositions.

## 8 | partial

The forty $D_5$ roots $(\pm e_i\pm e_j)/\sqrt2$, $i<j$, work by direct dot products. Any code retaining at least 37 of these roots still has size at most forty.

Include all roots actually present among the retained ones. For any nonroot candidate $x$, write $a\ge b\ge c\ge d\ge e$ for its ordered coordinate magnitudes and $s=1/\sqrt2$. Each pair with sum exceeding $s$ forces a different missing root by matching signs. Thus $a+e\le s$, since otherwise four pairs violate. Put $A=s-a$, where $s/2<a\le s$ by normalization.

If $b+c\le s$, then
$$1\le a^2+A^2+b^2+2c^2\le a^2+A^2+\max(3s^2/4,a^2+2A^2).$$
Indeed use $c\le b$ for $b\le s/2$, otherwise maximize the convex $b^2+2(s-b)^2$ on $[s/2,a]$. The first alternative is below one, and $2a^2+3A^2$ reaches one only at $a=s$ by convexity. Equality requires $b=s,c=d=e=0$, impossible for a nonroot.

Thus the three largest coordinates force exactly three missing roots on their triangle. All nonroots share this signed triangle, and $d,e\le A$. For two nonroots take $x$ with larger $A$, and flip common signs to positive. Since $a\le s<b+c$, the triple $(a,b,c)$ is a nonnegative combination of the three pair indicators (coefficients $(a+b-c)/2$ and permutations). Their dot products with the second vector exceed $s$. Writing $p=a+b+c$, the full dot product therefore exceeds $sp/2-2A^2$. But $ap\ge1-2A^2$ and
$$1-2A^2-a(2s+4A^2/s)=2A(s-A)(s-2A)/s\ge0.$$
Hence the dot product exceeds $1/2$. At most one nonroot can occur, requiring three deletions. Less overlap with every rotated root system remains unresolved.

## 9 | partial

A folded-walk stress test gives a weak fixed-length lower bound without any scaling assumption. Let $R$ be the endpoint norm of a uniform walk and $M$ its maximum coordinate magnitude over all times. Distinctness gives $(2M+1)^2\ge n+1$.

Choose a signed coordinate attaining $M$ with fixed tie breaking. Reflect the suffix after its first attainment in the lattice line where this signed coordinate equals $M$. The new walk is self-avoiding because the strict prefix lies below the line and the reflected suffix lies on or above it. Its endpoint's signed coordinate is $2M$ minus the original endpoint coordinate, hence at least $M$. Given an image with endpoint norm $R'$, there are at most $4\lfloor R'\rfloor$ preimages. Indeed choose the signed coordinate and a positive integer $M\le R'$, then undo the reflection at the first attainment.

Sum $M$ over the original walks, grouping by image. Each image contributes at most $4(R')^2$. Dividing by the total number of walks gives
$$\frac{\sqrt{n+1}-1}{8}\le\mathbb E R^2\le n^2.$$
This calculation explains why a large span alone is insufficient. Reflection can have multiple inverse levels and even the deterministic span bound has only diffusive order. I recall the $3/4$ displacement exponent predicted through SLE for planar self-avoiding walks, but have no matching bounds on the second moment.

## 10 | partial

The limit exists. Restrict an extremizer on $n$ vertices to a uniformly chosen $m$-set, $3\le m\le n$. Expected density is unchanged and cannot exceed the optimum at $m$, so densities decrease weakly and are bounded below.

For a stress test of Turán's $(3,4)$ conjecture, partition into three cyclically indexed classes. Take all transversal triples and all triples with two points in class $i$ and one in $i+1$. A four-set with three points together misses that triple. A $2+2$ split misses one orientation, and a $2+1+1$ split misses the doubled class with its predecessor. Balanced classes therefore give limiting density $6/27+9/27=5/9$.

For an elementary opposite bound let $m$ now denote the number of chosen triples and $d_{ij}$ their pair degrees. On any chosen triple, the three pair degrees sum to at most $3+2(n-3)$, since each outside point completes at most two pairs. Summing and applying Cauchy gives
$$9m^2/\binom n2\le\sum_{i<j}d_{ij}^2\le (2n-3)m.$$
The limiting upper bound is $2/3$. I remember sharper flag algebra bounds, which this argument does not prove. To close the gap one must strengthen the estimate or exhibit a denser construction.

## 11 | partial

I recall Kesten's planar DLA upper bound. Here is its counting step using the classical discrete Beurling estimate as an input. In the form needed, simple random walk starting outside radius $2r$ around $x$ has probability at most $C r^{-1/2}$ to reach radius one without hitting a nearest-neighbor path joining radius one to radius $r$ in the intervening annulus (absolute changes in the inner radius only change the constant). This is a named theorem, not proved here.

Every addition lies outside the occupied cluster and adjacent to it, since the walk cannot first enter $B$ at an occupied site. For a proposed addition $x$ with $\|x\|_1\ge R/2$, its occupied neighbor connects to the origin through occupied sites. This path crosses the annulus around $x$ out to Euclidean radius $R/4$. The estimate, applied before taking the starting-point limit, bounds conditional addition probability by $C'R^{-1/2}$. An ineligible site has probability zero.

If $R_t\ge R$, follow earlier occupied parents backwards from a radius-$R$ site for $k-1$ steps, $k=\lfloor R/2\rfloor$. These $k$ sites are all in the outer region. Union bounding their locations and ordered birth times gives
$$\Pr(R_t\ge R)\le 4R\,4^{k-1}\binom tk(C'R^{-1/2})^k.$$
For $R\ge A t^{2/3}$ with $A$ large the bound is $O(R2^{-k})$, so tail summation gives $\mathbb E R_t=O(t^{2/3})$. Packing gives $t+1\le1+2R_t(R_t+1)$. No matching exponent or strict improvement of the lower exponent follows.

## 12 | partial

The dyadic construction I remember from Angel, Balka and Peres rules out every $a<1$. Stop at the first hit of $H=2^m$. Restrict to the segment from the last zero before that hit. For each dyadic interval $[u,v]$ in $[0,H]$ of length $2d\ge2$, take its successful crossing from $u$ to $v$ without returning to $u$, stopping on first arrival. Record every midpoint visit. Recurse on the left using the segment ending at the first midpoint visit, and on the right starting at the last midpoint visit. All recorded values in time order are nondecreasing since the left records are strictly smaller and the right records strictly larger.

Each segment marginally has the law of a walk from its lower endpoint conditioned to hit the upper before a positive-time return. For the root this follows by repeating independent attempts until success. For the left child the strong Markov property at first midpoint hit makes subsequent success probability constant. For the right child the last departure is a successful midpoint-to-upper attempt. Indeed successive attempts from the midpoint end in a return or an endpoint hit. By gambler's ruin each hits an endpoint with probability $1/d$, split equally, so conditioning on the upper win leaves the visit count geometric with parameter $1/d$ and gives the final attempt the asserted law.

Thus each count falls below $\epsilon d$ with probability at most $\epsilon$. The sum of weights $d$ is $mH/2$. By Markov, except with probability $2\epsilon$, at least half this weight survives, giving length at least $\epsilon mH/4$. Choose $H$ the largest power of two below $\delta\sqrt n$. By reflection and the central binomial bound the chance of missing $H$ before $n$ is $O(\delta+n^{-1/2})$. For fixed positive small $\epsilon,\delta$ the length beats $\sqrt n(\log n)^a$ eventually when $a<1$. Sending both constants to zero proves the claim. I have no suitable upper bound for larger $a$.
