# UTC start 2026-12-23T17:45:51Z · UTC finish 2026-12-23T17:51:14Z

## 1 | partial

This is undirected first-passage percolation. Recall the logarithmic lower bounds of Newman–Piza and Pemantle–Peres. Here is a direct variance projection for exponentials.

Choose small $a>0$ so $q=4e a<1$. From any fixed site the probability of a simple path of length $m$ costing at most $am$ is at most $q^m$, by counting paths and bounding the exponential joint density by one on a simplex. Thus almost surely a minimizing simple path $P$ exists (compare the finite straight route), uniquely by continuity over countably many pairs.

For dyadic $r$ with $2r\le n$, let $S_r$ sum weights of edges whose smaller endpoint sup norm is in $[r,2r)$. These sums are independent with variance $O(r^2)$. Conditional on all other weights, passage time as a function of one weight $w$ is $\min(A,B+w)$ by separating simple paths. Integration by parts against $e^{-w}$ gives
$\operatorname{Cov}(T_n,w)=E[w\mathbf1_{w\in P}]$
where membership denotes use of that edge. Between its last visit to radius $r$ before first reaching $2r$ and that first arrival, $P$ uses at least $r$ shell edges. Except with probability $8r q^r$, every simple $r$-step path starting on radius $r$ costs at least $ar$. Hence $\operatorname{Cov}(T_n,S_r)\ge ar/2$ for large $r$. Orthogonal projection onto the centered sums gives $\operatorname{Var}(T_n)\ge\sum_r\operatorname{Cov}(T_n,S_r)^2/\operatorname{Var}(S_r)\gtrsim\log n$. 
For the opposite bound restrict to a finite box containing the straight route. Efron–Stein bounds the variance by the sum of expected squared positive increases upon resampling individual weights. Each increase is at most the fresh weight times the indicator of use on the old minimizer, giving at most twice its expected length in total. For length at least $m$ either the straight cost exceeds $am$ or a simple $m$-step prefix costs at most $am$. The former probability is at most $2^n e^{-am/2}$ by exponential moments, the latter at most $q^m$. Summing beyond a sufficiently large multiple of $n$ gives expected length $O(n)$ uniformly. Straight-route domination gives $L^2$ convergence as boxes exhaust the lattice. These estimates give neither required power bound. Exact directed last-passage laws do not transfer.

## 2 | partial

The forced edges use exactly the top $h$ differences. This reduces the graceful-labeling problem to a smaller assignment with prescribed attachment labels. For trees with just a single chain of internal vertices, $n=2h+1$. Label the extra child of $v_{2j}$ by $h-j$, and that of $v_{2j+1}$ by $h+1+j$, for indices below $h$. These fill the remaining interval once, with differences $h-i$ at parent $v_i$. The singleton is immediate.

I also checked every shape through 21 vertices by the following reproducible recursion. Generate unordered trees of size $n$ by all pairs of generated trees with positive odd sizes summing to $n-1$, using a leaf at size one and discarding mirror duplicates. The numbers passing for odd sizes 1 through 21 were $1,1,1,2,3,6,11,23,46,98,207$, all shapes. For each longest branch, initialize a queue $Q$ with each off-branch subtree and the prescribed label of its parent. Let $U$ be unused labels and $D=\{1,\ldots,n-h-1\}$. Accept if any branch succeeds.

```
solve(Q,U,D):
    if Q empty: return true
    (tree,x),rest = head(Q),tail(Q)
    for y in U:
        d = abs(y-x)
        if d in D and solve(rest + [(child,y) for child in tree.children],
                            U minus {y}, D minus {d}): return true
    return false
```

Each step allocates one vertex and its one incoming edge, so the recursion is exhaustive. The graceful tree conjecture alone would give no branch prescription. A general extension argument remains missing.

## 3 | partial

This is the common-origin lonely runner conjecture with one stationary runner. For $k=1$ take $t=1/(2a_1)$. For $k\ge2$ I obtain the universal threshold
$\delta=1/(k+\sqrt{k^2-2k+2})$.
On the circle take bad sets $B_i=\{t:\|a_i t\|_{\mathbb R/\mathbb Z}<s/2\}$ of measure $s=2\delta$. Any two overlap by at least $s^2/2$.

Indeed divide their speeds by the gcd, which preserves the joint law for uniform $t$, obtaining coprime $a,b$. Rescale the circle to circumference $ab$. The two interval families have spacings $b,a$ and lengths $bs,as$. Center differences run through every integer residue once by CRT. Consequently the overlap proportion is
$\frac1{ab}\int_0^1 F_{as}(x) F_{bs}(x)\,dx$,
where $F_L$ periodizes the indicator of $(-L/2,L/2)$ by integer shifts. This follows by summing real-line intersection lengths over all integer displacements. If both lengths are below one, the integral is their minimum, at least their product. Otherwise the longer length $L$ gives $F_L\ge\lfloor L\rfloor\ge L/2$ almost everywhere and the other factor integrates to its length.

Subtracting just the overlaps with $B_1$ gives union measure at most $ks-(k-1)s^2/2=1$. Taking smaller $s$ makes this strict, then compactness gives the endpoint. Also $t=1/(k+1)$ solves the requested threshold whenever no speed is divisible by $k+1$ after common gcd removal. Speeds $1,\ldots,k$ force sharpness by the smallest circular gap among $0,t,\ldots,kt$. The general gap remains.

## 4 | partial

For the Kelly–Ulam reconstruction problem a unique induced subgraph can serve as a common coordinate system. Here is a sufficient condition. Suppose $G$ contains an induced $H$ of order $h\le n-3$ occurring on just one vertex set. For each outside vertex $v$ take the orbit of $N(v)\cap H$ under $\operatorname{Aut}(H)$. Assume all these orbits are distinct, and that one can choose representatives of them in just one way up to a simultaneous automorphism. This last assumption holds in particular for asymmetric $H$.

By Kelly's counting lemma, multiplicities of any proper induced type on $j$ vertices are the sum of its counts across cards divided by $n-j$, since every occurrence survives precisely that many deletions. Thus uniqueness of $H$ transfers to any graph sharing the deck. In the counts for size $h+1$, keep types containing $H$. Each contains it uniquely, so the remaining vertex specifies an orbit intrinsically. The resulting list recovers all outside vertices and, by the simultaneous assumption, their attachments up to isomorphism. For size $h+2$, each retained type likewise specifies a pair of distinct orbit names together with the adjacency bit of those two vertices. Every pair occurs exactly once. This reconstructs all edges.

The assumption about simultaneous representatives matters because independently aligning different copies can change the incidences. This argument leaves graphs without a suitable unique subgraph or distinguishable outside vertices untreated.

## 5 | partial

The Boltyanski–Hadwiger illumination problem is equivalent here to covering $K$ by at most 16 translates of $\lambda K$ for some common $0<\lambda<1$. Translate so $0\in\operatorname{int}K$. Given illuminating directions, each boundary point has a neighborhood admitting the same direction and positive step, by openness. Use a finite subcover and take the smallest such step $s$. By convexity any shorter positive step works on the covered points of $K$. For the remaining compact interior set shrink $s$ further if needed, using any one direction. Thus $K\subset\bigcup_v(\operatorname{int}K-sv)$. Since $\operatorname{int}K=\bigcup_{0<\lambda<1}\lambda K$ with interiors also exhausting it, compactness gives the asserted common factor. Conversely each translate $z+\lambda K$ moves its covered boundary points into the interior by $-z$, necessarily nonzero for such points.

In particular a product of smooth convex bodies of dimensions $d_i$ summing to four has a solution with $\prod_i(d_i+1)\le16$ directions. In each factor choose the unit vertices of a centered regular simplex. Every outer unit normal has negative dot product with one vertex since their sum vanishes and they span. At a smooth boundary point this suffices for illumination. Otherwise separating the failed points along steps tending to zero and taking a convergent subsequence of unit separating normals gives a supporting normal there with nonnegative dot product, contradicting uniqueness. Choose components independently and normalize the concatenation, using small enough common steps. Interior components impose no restriction. The four-interval product needs all 16 by the distinct open sign orthants at the corners. General nonsmooth bodies need a common inward direction for every normal at each point, which the smooth argument does not provide.

## 6 | partial

The de Bruijn–Erdős compactness criterion makes a negative answer equivalent to a finite unit-distance graph requiring seven colors. Indeed take the compact product $\{1,\ldots,6\}^{\mathbb R^2}$ of finite discrete spaces. Each edge constraint is closed, and finite collections can be satisfied whenever the finite induced graphs are colorable. The finite intersection property then gives a coloring without measurability assumptions.

One can even restrict a search for a negative certificate to real algebraic coordinates. For a fixed finite graph, realization by distinct points with prescribed edges of squared length one is an existential formula over the rationals using squared distances and strict inequalities. By quantifier elimination for real closed fields it has the same truth value over the real algebraic numbers and the reals. Extra edges cannot destroy an obstruction.

For comparison the standard seven-color construction follows by taking the triangular lattice with basis $u,v$ of length $4/5$ at angle $60^\circ$. Assign each point to a nearest lattice point, breaking ties arbitrarily, and color $iu+jv$ by $i+3j\pmod 7$. A cell lies within radius $4/(5\sqrt3)$ by equilateral triangulation. Same-color distinct centers have $i^2+ij+j^2$ for their index difference divisible by seven, hence distance at least $4\sqrt7/5$. Cell diameter is below one and the intercell gap exceeds one. I recall de Grey's five-color lower bound. Neither that result nor the algebraic reduction decides six.

## 7 | partial

For the counting version of the cycle double cover conjecture, there is exact multiplicativity across a three-edge cut whose edges have distinct endpoints on each side and whose shores are connected. Collapse each shore in turn to a single vertex, obtaining $G_1,G_2$. Both remain simple cubic and bridgeless (a bridge would lift to a bridge). Writing $F$ for the count, I get $F(G)=F(G_1)F(G_2)$.

At a vertex every pair of incident edges occurs together exactly once, by solving the three pair-sum equations with right side two. In particular no circuit is repeated. A circuit meets the cut evenly and thus in zero or two edges. The same pair-sum equations on cut edges give exactly one crossing circuit of each pair type. Restrict those circuits to each shore and close their paths through the collapsed vertex, retaining internal circuits. Conversely split circuits at each collapsed vertex and match paths by their unique common cut pair. Each match is a simple circuit since its two paths lie in disjoint shores. The two operations are inverse even with labeled edges and unordered covers.

As $n_1+n_2=n+2$, the proposed bound multiplies exactly. For $K_4$ there are just two covers, the four triangles and the three quadrilaterals. Indeed $3a+4b=12$ for their respective numbers, with no repetitions. Hence equality holds throughout the family formed by successive replacements of a cubic vertex by a triangle with one old incident edge at each new vertex, starting at $K_4$. The opposite shore is connected since a bridgeless cubic graph has no cut vertex (some component would have just one incident edge to it). This does not handle graphs without such cuts.

## 8 | partial

The $D_5$ roots $(\pm e_i\pm e_j)/\sqrt2$ for $i<j$ give 40 examples by taking both signs independently. Distinct roots sharing support have nonpositive product, and otherwise at most one coordinate contributes.

Here is an explicit Delsarte–Goethals–Seidel linear programming certificate for the upper bound 46. Define $P_0=1,P_1=x$ and
$(k+3)P_{k+1}=(2k+3)xP_k-kP_{k-1}$.
These are normalized zonal polynomials on $S^4$, so their Gram kernels are positive semidefinite by the spherical harmonic addition theorem. Set $f=\sum_{k=0}^{10}c_k P_k$ with
$$c=(995,4545,9438,13077,10679,5910,0,0,0,1535,154).$$
For reproducibility the following rational arithmetic verifies $f<0$ throughout $[-1,1/2]$.

```
for j = -8,...,3:
    x = (j+u)/8      # formal polynomial in u
    compute P[0..10] by the recurrence
    a[i] = coefficient of u^i in sum(c[k]*P[k], k=0..10)
    for h = 0,...,10:
        b[j,h] = sum(a[i]*binom(h,i)/binom(10,i), i=0..h)
max(b) = -81185310733/32212254720
```

Indeed $b[j,h]$ are the coefficients in the Bernstein basis $\binom{10}h u^h(1-u)^{10-h}$ by binomial expansion. This basis is nonnegative and sums to one on each rescaled interval. Consequently for $N$ vectors the sum of $f$ over all ordered pairs lies between $995N^2$ and $Nf(1)=46333N$, forcing $N\le46$. This leaves the requested 41 undecided.

## 9 | partial

Let $c_j$ count the walks and $M_j$ denote the mean square displacement. A geometric convolution inequality places a constraint on any joint enumeration and displacement estimates:
$$
\sum_{j=0}^n c_j M_j c_{n-j}\ \ge\ c\,n^2 c_n
$$
for some absolute $c>0$ and all large $n$. Indeed a ball of radius $\sqrt n/5$ has at most $(2\sqrt n/5+1)^2<n/2$ sites for large $n$. Every walk therefore has $\sum_j\|v_j\|^2\ge n^2/50$. Sum over walks and bound the number of extensions of each prefix by $c_{n-j}$, dropping the restriction against intersecting the prefix.

In particular if $c_n\asymp\mu^n(n+1)^\theta$ for $0\le\theta<1$, this yields $\sum_{j\le n}M_j\gtrsim n^{2-\theta}$ and $\limsup\log M_n/\log n\ge1-\theta$. The count hypothesis is additional, and even the predicted $\theta=11/32$ would give only $21/32$ this way.

Unconditionally I recall Duminil-Copin and Hammond's sub-ballisticity theorem for uniform nearest-neighbor self-avoiding walks on $\mathbb Z^d$, $d\ge2$. For each fixed $\varepsilon>0$ a maximum distance exceeding $\varepsilon n$ has exponentially small probability. This applies to the present uniform measure and gives $M_n/n^2\le\varepsilon^2+e^{-c_\varepsilon n}$ for sufficiently large $n$ since displacements never exceed $n$. Thus $M_n=o(n^2)$, which still allows logarithmic exponent two. Neither estimate supplies the scaling conjecture.

## 10 | partial

This is Turán's tetrahedron problem. Induced restriction to a uniformly chosen $m$-set preserves the forbidden configuration condition and has expected density equal to the original density for $n\ge m\ge3$. The extremal densities are therefore nonincreasing and have a limit.

For the cyclic Turán construction take balanced classes $A,B,C$, all transverse triples and the types $AAB,BBC,CCA$. A four-set containing three in a class misses that triple. For a $2+2$ split only one doubled type is allowed. For $2+1+1$ the doubled class cannot take both singleton classes as successor. Thus the construction is valid and yields limiting density $6(1/27+3/54)=5/9$.

For an upper estimate let $d_{xy}$ count completions of the pair $xy$, and $m$ now denote the number of triples. On a present triple $xyz$, an outside vertex can complete at most two of its pairs. Hence
$$
\frac{9m^2}{\binom n2}\le \sum_{xy}d_{xy}^2
=\sum_{xyz\text{ present}}(d_{xy}+d_{xz}+d_{yz})
\le (2n-3)m .
$$
Consequently the limiting density is at most $2/3$. More precisely the final inequality discards $2N_1+2N_2$ where $N_i$ counts four-sets containing exactly $i$ present triples. Each such set contributes $i(3-i)$ slack. Stronger flag-algebra upper estimates are remembered from Razborov's work. The argument here lacks a sufficiently strong joint constraint on this slack and pair-degree variance to force $5/9$.

## 11 | partial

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

## 12 | partial

The question is equivalent, allowing a change of exponent, to a polylogarithmic loss in the expectation upper bound. Indeed $P(L_n\ge mk)\le P(L_n\ge k)^m$. Cut at the first prefix achieving length $k$. Its LIS is exactly $k$, and the remaining segment must achieve $(m-1)k$. By the strong Markov property its relative increments are fresh and its length is at most $n$. Induct. Thus a median-scale upper bound gives $EL_n=O(k)$ by summing geometric tails, and Markov gives the converse with an extra logarithm.

The following argument in the spirit of Angel–Balka–Peres shows that $a<1$ cannot work. Stop at first hitting $H=2^m$. Use the segment from the last zero to that hit. It is a successful crossing, a walk conditioned to hit the upper endpoint before returning to the lower one, by independent trials at zero.

For a crossing of $[b,b+2d]$, retain all midpoint visits. Recurse on the segment to the first midpoint hit and the segment from the last midpoint visit to the upper endpoint, stopping at unit intervals. This gives an ordered subsequence. The two child paths are independent successful crossings. Indeed by strong Markov at first midpoint, success requires a successful left crossing followed by exit above. Each fresh midpoint excursion hits an endpoint before returning with probability $1/d$ by gambler's ruin, equally split between sides. Conditioning on exit above leaves the geometric number of midpoint visits unchanged and makes the terminal excursion a successful right crossing independent of previous trials.

Thus at each fixed $d=1,2,\ldots,H/2$ restricted to powers of two, the $H/(2d)$ counts are independent geometric variables of mean $d$. Their sum has mean $H/2$ and variance at most $Hd/2$. Summing standard deviations gives total standard deviation $O(H)$, versus mean $mH/2$. Choose dyadic $H\asymp\sqrt n/(\log n)^\varepsilon$ for $0<\varepsilon<1-a$. Reflection and the central limit theorem give hitting before $n$ with high probability. Chebyshev now beats the proposed threshold. The upper bound for some $a\ge1$ remains open here.
