# UTC start 2026-12-23T17:40:04Z | UTC finish 2026-12-23T17:45:48Z

## 1 | partial

I obtain $c\log n\leq\operatorname{Var}T_n\leq Cn$. Work first in a finite square containing the straight route. The unique minimizing simple path $P$ exists almost surely. For sufficiently small $a>0$, the chance any simple $m$-step path from a given site costs below $am$ is at most $(4ea)^m$ by the exponential Laplace transform and a union bound. Thus $E|P|=O(n)$, since for $m\ge Cn$ either the first $m$ steps are that cheap or the straight route costs at least $am$, also exponentially unlikely. Efron–Stein now gives the upper bound. Resampling an edge can increase the minimum by at most its fresh weight times its old path indicator, and the fresh second moment is two.

For each dyadic $r$ with $2r\le n$, take edges whose smaller endpoint sup norm belongs to $[r,2r)$. Their centered weight sum $Z_r$ has variance $O(r^2)$, and these sums are orthogonal. Exponential integration by parts gives
$$E[T_n Z_r]=E\sum_{e\in P\text{ in this shell}}w_e,$$
since the derivative of the minimum in $w_e$ equals its path indicator almost everywhere. Between the last visit to radius $r$ before first reaching $2r$ and that first arrival, at least $r$ steps stay in this shell. Their expected total cost is at least $ar(1-O(r)(4ea)^r)$ by union over starting sites. Projection onto the normalized sums proves the logarithmic bound. Increasing boxes converge in $L^2$ by straight-route domination. I recall Newman–Piza logarithmic lower bounds and sublinear variance upper bounds in first-passage percolation. These estimates leave both requested powers open.

## 2 | partial

For the full binary tree whose internal vertices form a chain starting at the root, the prescribed path works at every height $h$. Here $n=2h+1$. Give the path its requested labels and give the spare child of each path vertex at depth $i<h$ the label
$$s_{2j}=h-j,\qquad s_{2j+1}=h+1+j.$$
The spare labels exhaust the middle interval $[\lceil(h+1)/2\rceil,2h-\lfloor(h+1)/2\rfloor]$ (for $h=0$ it is empty). The edge to the spare child has difference $h-i$, while the path differences descend from $2h$ through $h+1$.

For a general chosen path of positive length there is a constraint on extending this idea. Write $r=n-h-1$. The remaining labels form a consecutive interval of size $r$, hence difference $r$ must occur at a spare-child attachment. If the spare child at depth $i$ receives label $x$ then necessarily $x=r+i/2$ for even $i$, or $x=h-(i-1)/2$ for odd $i$, to realize this difference. Thus only a prescribed set of positions may initiate a descending construction. An edge internal to a hanging subtree can realize $r-1$ only by taking both endpoints of the middle interval. I do not know how to allocate these labels when several hanging subtrees branch. This is stronger than the ordinary graceful tree conjecture of Ringel and Kotzig.

## 3 | partial

For $k\ge2$ I can guarantee distance
$$d=\frac{1}{k+\sqrt{k^2-k+1}}.$$
On the probability circle write $B_i=\{t:\|a_i t\|<u\}$, with distance to the nearest integer and $0<u<1/2$. Each set has measure $2u$. Two such sets intersect in measure at least $u^2$. Indeed the tent $F(x)=(1-\|x\|/u)_+$ is the periodic convolution of the indicator of $[-u/2,u/2]$ with itself divided by $u$. Its Fourier coefficients are nonnegative, absolutely summable, and the constant is $u$. Thus $\int F(a_i t)F(a_j t)\,dt\ge u^2$ by retaining the constant-constant term. Adding all sets after the first and deducting their overlaps with the first bounds the union by $2ku-(k-1)u^2$. This is below one for $u<d$. Compactness yields the endpoint.

The requested distance holds if, after dividing all speeds by their gcd, none is divisible by $k+1$. Take $t=1/((k+1)\gcd_i a_i)$. For $k=2$, if a normalized speed $a$ is divisible by three, the other speed $b$ is coprime to it. At normalized times $(j+1/2)/a$ for $0\le j<a$, speed $a$ is opposite zero and speed $b$ runs through an equally spaced grid modulo one. Some grid point is within $1/(2a)$ of $1/2$, giving distance at least $1/3$. Rescale time by the reciprocal gcd. The requested bound is sharp for $1,\ldots,k$ by the shortest cyclic gap among $0,t,\ldots,kt$ modulo one, including coincidences. The general case is the lonely runner conjecture. The overlap estimate falls short when speeds include troublesome multiples.

## 4 | partial

The deck determines the edge count $m$ by summing card edge counts and dividing by $n-2$. Thus each card $H$ records the degree $m-e(H)$ of its missing vertex. More generally every induced count of a fixed $s$-vertex graph for $s<n$ is determined by summing its counts in cards and dividing by $n-s$. This is the induced version of Kelly's counting lemma.

A connected graph has at least two connected cards by deleting either of two leaves of a spanning tree. A disconnected graph has at most one, since connectivity after a deletion requires exactly two original components and removal of a singleton component. In the disconnected case recover multiplicities of connected components by descending order of size. From the induced count of each connected type subtract all contributions from already recovered larger components. The remainder counts components of that exact type since a connected copy cannot span components.

There is also direct reconstruction when the degree spread is at most one. Write the minimum degree as $d$, so all degrees are $d$ or $d+1$. If there is a vertex of degree $d$ whose neighbors all have degree $d$, its deletion gives exactly $d$ vertices of degree $d-1$. Conversely that observable card condition with missing degree $d$ forces precisely those neighbors, allowing unique reinsertion. This includes every regular graph. The mixed case without such a vertex lacks this identification, and I have no general solution to the Kelly–Ulam reconstruction conjecture.

## 5 | partial

The bound holds whenever, after an invertible affine transformation,
$$[-1,1]^4\subset K\subset[-R,R]^4,\qquad R<2.$$
Indeed take all sign vectors divided by two, which are unit vectors. Fix $R-1<s<1$. For any $x\in K$ choose the sign in each coordinate opposite to that coordinate, choosing either at zero. Moving by $2s$ times this unit vector puts every coordinate in absolute value at most $\max(s,R-s)<1$. Affine transformations preserve illumination by transforming directions linearly and renormalizing. This class includes nonsmooth perturbations of parallelotopes. The constant 16 is necessary for the cube, since the directions entering at different vertices belong to disjoint open orthants.

For another class, if $B_2^4\subset K\subset R B_2^4$ with $R<2/\sqrt3$, the eight signed coordinate directions suffice. Cancel the largest coordinate in absolute value. The remaining norm is at most $\sqrt3 R/2<1$, and the canceled coordinate is nonzero at every boundary point. Neither containment assumption is automatic. In particular a simplex has asymmetry exceeding that of these sandwiches. Indeed in barycentric coordinates about any interior center one coordinate of the center is at most $1/5$. Reflecting the associated vertex through that center and scaling its displacement by $1/2$ already gives a negative coordinate, impossible under either symmetric sandwich with ratio below two. I recall this general problem as Hadwiger's illumination conjecture.

## 6 | partial

An unrestricted coloring with six colors exists exactly when every finite subset admits one. Give the six colors the discrete topology. The product over the plane is compact by Tychonoff, and the requirement on each pair is clopen. Finite colorability gives the finite intersection property on these requirements, proving sufficiency. This is the de Bruijn–Erdős compactness argument and requires no measurability.

For comparison one can color with seven directly. Tile by regular hexagons of circumradius $r$ where $1/(\sqrt{21}-2)<r<1/2$. Assign boundary ties to any incident cell. Write centers as $iu+jv$ in a triangular lattice basis of length $\sqrt3r$ and angle $60^\circ$. Use color $i+3j$ modulo seven. For a nonzero same-color displacement of indices $(a,b)$, the positive integer $a^2+ab+b^2$ vanishes modulo seven by $a\equiv-3b$. Hence the center separation is at least $\sqrt{21}r$, and even the closest possible points in distinct such cells are more than one unit apart. The within-cell diameter is below one.

In fact these hexagons cannot be colored individually with just six colors. A center and its six neighbors are pairwise separated by distances $D\in[\sqrt3r,2\sqrt3r]$. The open incircles of any two cells realize unit distance since $D-\sqrt3r<1<D+\sqrt3r$. Thus these seven cells need distinct colors.

I recall de Grey's finite five-chromatic lower bound. The compactness criterion still requires either a finite witness against six or a uniform finite coloring argument. The seven-color lattice construction gives neither.

## 7 | partial

Write $N(G)$ for the count. In any cover the three incident edge pairs at each vertex occur exactly once each. Indeed if their multiplicities are $a,b,c$, all three pairwise sums equal two. Thus no circuit repeats.

Take disjoint bridgeless cubic graphs $G_1,G_2$, delete one edge in each and match the two pairs of exposed ends by two new edges. Then
$$N(G)=2N(G_1)N(G_2).$$
Every circuit crossing the cut uses both cut edges, so exactly two cross. Cutting both circuits gives on each side two simple paths joining the exposed ends. Closing them with the deleted edge reconstructs a cover. Conversely, cutting open the two circuits through each deleted edge and matching the resulting paths in either bijection gives simple crossing circuits. These two choices give distinct multisets since the two paths on each side differ already at their first edge. This proves the formula, preserving the proposed bound under this composition.

Replacing a vertex by a triangle also doubles the count. The three crossing circuits pair up the three external edges in each possible way once, by the same pair equations. They contract to a cover. Each crossing can route directly or via the third triangle vertex. If $q$ routes are indirect and $b$ copies of the internal triangle occur, internal length gives $3+q+3b=6$. Thus either all direct with the triangle, or all indirect without it, and both work. Starting with $K_4$, whose four triangles and whose three quadrilaterals give two covers, these operations prove the inequality on an infinite class. I recall the exponential cycle double cover conjecture. I lack the bound on cores without these reductions.

## 8 | partial

There can be at most 20 lines through the origin in $\mathbb R^5$ whose distinct unit representatives have absolute inner products at most $1/2$. Indeed let the representatives be $x_1,\dots,x_m$, put $t_{ij}=x_i^Tx_j$ and $S=\sum_{ij}t_{ij}^2$. For any list of vectors in dimension $d$, the squared Frobenius norm of its Gram matrix is at least the squared trace divided by $d$, by Cauchy–Schwarz on the eigenvalues. Thus $S\ge m^2/5$. Apply this again to the traceless symmetric matrices $x_i x_i^T-I/5$ in dimension 14. Their squared norms are $4/5$, giving
$$\frac{16m^2}{350}\le\sum_{ij}(t_{ij}^2-1/5)^2
\le\frac{3m}4-\frac{3S}{20}+\frac{m^2}{25}.$$
The upper bound uses $t^4\le t^2/4$ off diagonal. Substitution yields $m\le21$. Equality forces $\sum_i x_ix_i^T=(21/5)I$ by equality of the five eigenvalues, and every off-diagonal square is zero or $1/4$. Each row sum of squares would then be both $21/5$ and an integer multiple of $1/4$, impossible.

Consequently 41 vectors cannot contain 20 antipodal pairs. Taking one from each pair and the leftover vector would give 21 such lines. Forty are feasible using all vectors $(\pm e_i\pm e_j)/\sqrt2$ for $i<j$, the classical $D_5$ roots, by direct support comparison. The gap is configurations with at least three unpaired vectors, where large negative inner products invalidate the fourth-power estimate.

## 9 | partial

Two rigorous endpoint theorems I recall yield
$$E\|v_n\|^2\to\infty,\qquad E\|v_n\|^2=o(n^2).$$
Specifically the endpoint delocalization theorem of Duminil-Copin, Glazman, Hammond and Manolescu gives $p_n=\sup_x P(v_n=x)\to0$ for uniform nearest-neighbor self-avoiding walks from zero on the square lattice. Duminil-Copin and Hammond's sub-ballisticity theorem gives exponentially small probability of displacement at least $\epsilon n$ for each fixed $\epsilon>0$ in the same model. I invoke these published results, without reproving them.

For the first implication choose $r=\lfloor1/(4\sqrt{p_n})\rfloor$. The box of radius $r$ has mass at most $(2r+1)^2p_n\le1/2$ eventually, so the second moment is at least $r^2/2$. For the other implication use the deterministic step bound to get
$$E\|v_n\|^2/n^2\le\epsilon^2+P(\|v_n\|\ge\epsilon n),$$
then send $n$ to infinity followed by $\epsilon$ to zero.

For clarity about the gap, a sufficient strengthening would be $p_n\le n^{-3/2+o(1)}$ together with $P(\|v_n\|>n^{3/4+\delta})\le n^{-1/2}$ eventually for each small fixed $\delta>0$. The same two estimates would give the target logarithmic exponent. Neither rate follows from these inputs.

## 10 | partial

Write $p$ for the density. Averaging over vertex deletions proves that the extremal densities decrease weakly, hence converge. Turán's cyclic construction partitions into three nearly equal classes and takes transversal triples plus triples with two in one class and one in the next cyclic class. Four vertices with three in a class miss a triple. In a $2+2$ split one direction is prohibited, and in a $2+1+1$ split one singleton has the wrong direction from the doubleton. The limiting density is $2/9+1/3=5/9$.

Here is an elementary upper bound. Let $X$ count triples on a uniform four-set, and $q=P(X\in\{1,2\})$. For pair degrees $d_e$, counting ordered distinct triples sharing a pair gives
$$2q=E[X(3-X)]=8p-\frac{\sum_e d_e(d_e-1)}{\binom n4}
\le 8p-12p^2+O(1/n),$$
since the mean degree is $(n-2)p$ and the mean square dominates its square.

On five vertices the triple count $Y$ satisfies $2Y\le15$ by summing the five four-set counts. If $Y=7$ these counts must be $3,3,3,3,2$. Thus $10p=EY\le6+P(Y=7)\le6+5q$. Combining gives limiting density at most $(1+\sqrt{41/5})/6$. I recall Razborov's flag algebra upper bounds improve this. The inequalities here do not force the cyclic construction to be optimal.

## 11 | partial

I obtain $c\sqrt t\le E R_t\le C t^{2/3}$ using the classical discrete Beurling estimate, following the idea of Kesten's DLA radius bound. The form invoked is that a planar simple random walk from outside radius $r$ about a site has probability at most $C/\sqrt r$ to reach unit distance while avoiding a connected lattice obstacle joining that site to outside radius $r$. This is the inward annulus crossing estimate. Enlarging the inner radius by a fixed factor only changes the constant.

The first hit is always a new site since each old site is surrounded by $B$. Thus $t+1\le1+2R_t(R_t+1)$. While $R_s\ge r$, the connected set $B$ has Euclidean diameter at least $r/\sqrt2$. From any candidate site in $B$ it reaches distance at least $r/(2\sqrt2)$. By the cited estimate the conditional probability of adding that particular site is at most $C/\sqrt r$, uniformly from sufficiently far starting points and hence in the limit.

If radius $2r$ is reached by time $t$, trace parents of the attaining site, each an older neighbor, backwards to the last ancestor at radius $r$. The first $r$ forward steps from that ancestor were added in order while radius was at least $r$. Union over ancestors, step directions and ordered times bounds the probability by
$$4r\,4^r\binom tr(C/\sqrt r)^r\le4r(4eCt/r^{3/2})^r.$$
Taking $r=\lceil A t^{2/3}\rceil$ for large $A$ and using $R_t\le t$ proves the claim. No matching power follows.

## 12 | partial

A multiscale argument gives $L_n\le\sqrt n\exp(O(\sqrt{\log n\log\log n}))$ with probability tending to one. This follows the scaled local-time approach I recall from Angel, Balka and Peres.

Choose $d=\lceil\sqrt{\log n/\log\log n}\rceil$, $b=\lceil n^{1/(2d)}\rceil$, $N=b^{2d}=O(n)$, and extend the walk to $N$. Subdivide time recursively into $b^2$ equal children for $d$ levels. In a parent of length $(bs)^2$, each child has length $s^2$. For any fixed spatial interval of length $s$, the expected number of children visiting it is $O(b)$ uniformly in starting position. Indeed after a visit the next $s^2$ steps have expected occupation $\gtrsim s^2$ in the interval enlarged by $2s$ on each side, by strong Markov and Chebyshev. These windows overlap at most twice. Expected occupation through the parent plus one child is $O(bs^2)$ by summing the binomial point bound $C/\sqrt{j+1}$ times $O(s)$.

Restarting at the next child boundary after every $Cb$ visiting children gives a geometric tail by Markov's inequality for large $C$. Hence simultaneously all parents and grid intervals $[js,(j+1)s)$ meeting $[-N,N]$ have at most $C'b\log N$ visiting children with high probability by polynomial union bound. Also the walk range is at most $\sqrt N\log N$ with high probability by Kolmogorov's inequality.

For any nondecreasing subsequence let $P_l$ count occupied level-$l$ blocks. Its ranges within occupied parents sum to at most the whole range by monotonicity. Counting grid intervals they meet gives
$$P_l\le C'b\log N(2P_{l-1}+b^l\log N),\qquad s=\sqrt N/b^l.$$
Iterating after division by $b^l$ gives $P_d\le \sqrt N b(C''\log^2 N)^d$, as claimed. The factor $b$ and the accumulated losses exceed every fixed polylogarithm.
