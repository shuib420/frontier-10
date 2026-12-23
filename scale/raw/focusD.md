# D | UTC start 2026-12-23T17:52:05Z | UTC finish 2026-12-23T17:57:29Z

## 1 | partial

The three-permutation longest common subsequence argument of Beame, Huynh-Ngoc and its application to twins by Bukh and Rudenko give a useful benchmark. Here is the argument. Among any three orders on $m$ labels some pair agrees on a subsequence of length at least $m^{1/3}$. Label each element by the three longest common subsequence lengths ending there, one per pair. For any two elements some two orders put them in the same order, so that coordinate strictly increases. Hence the triples are distinct.

Set $m=\lfloor n^{3/5}\rfloor$. While at least $6m$ entries remain, take the first $6m$ remaining entries, sort by value, and group into consecutive triples. At least $m$ triples span at most $n/m$ each since the spans are disjoint. Choose $m$ of these, and read their smallest, middle and largest representatives respectively in position order, obtaining three orders on the triple labels. Take $\lceil m^{1/3}\rceil$ common labels from an agreeing pair. The corresponding two lists have identical patterns, by disjointness of the spans.

Append these lists to the previous ones and discard the prefix and all remaining entries in the selected spans. Later entries compare identically with both representatives of each earlier label. Each round costs at most $6m+\lceil m^{1/3}\rceil(1+n/m)=O(n^{3/5})$ entries. This proves length $\Omega(n^{3/5})$. The common subsequence guarantee is too short to reach the requested exponent by this balance.

## 2 | partial

The following exact parity test uses only finitely many directions. Write $D$ for the unoriented directions of differences of distinct points. For a linear subspace $L$ put
$$e(L)=\sum_{F} (|F\cap S|-1),$$
summing over distinct translates of $L$ meeting $S$. The property is equivalent to even $|S|$, even $e(\ell)$ for every $\ell\in D$, and even $e(\ell+\ell')$ for distinct directions in $D$. Indeed the number of levels is $|S|-e(u^\perp)$. A plane through zero contains zero, one, or at least two directions in $D$. The first two cases give deficits zero and $e(\ell)$ respectively, and the last determines the plane. Generic planes and generic planes containing a prescribed direction realize the first two tests.

In particular a solution cannot be covered by two parallel planes. Within one plane a normal gives just one level. For two occupied planes choose a linear functional on their common direction space separating the points within each layer. Its extension to space can shift one projected layer arbitrarily relative to the other, up to common translation. First make the layers disjoint, then make the maximum of the first coincide with the minimum of the second. Exactly one level is lost, violating parity. Central symmetry also fails since a projection vanishing on one centered point gives zero and opposite pairs. The finite parity conditions for general configurations remain unresolved here.

## 3 | full

No. The usual group law construction on an isolated-node real cubic gives a counterexample, with a shift in the parameters that matters for the coloring.

Let $m$ be any positive multiple of three. For $0\le i<m$ take
$$
\theta_i=\frac{(i+1/3)\pi}{m},\qquad t_i=\cot\theta_i,\qquad
P_i=(1+t_i^2,t_i(1+t_i^2)).
$$
Color by $i\bmod 3$. The points are distinct since $y/x=t_i$. A line $Ax+By+C=0$ gives the nonzero polynomial $Bt^3+At^2+Bt+A+C$, so it contains at most three points. Three distinct parameters lie on a line precisely when the sum of their pairwise products is one. Necessity follows from the cubic coefficients, and conversely a monic cubic with coefficient of $t$ equal to one has the displayed form. Dividing the sine addition formula for three angles by the product of their sines shows this criterion is equivalent to
$$ i+j+k\equiv-1\pmod m. $$

For a pair $i,j$ of the same color, the prescribed third index $k$ exists uniquely modulo $m$ and has residue $-1-2i\equiv i-1\pmod 3$. In particular it is distinct from both and has another color. Every possible monochromatic pair therefore lies on a line containing another color. Arbitrarily large $m$ are available.

## 4 | partial

There is a reduction to counting a restricted class of skew-indecomposables. Write $F$ for the series of nonempty avoiders and $G$ for the skew-indecomposable ones. Each forbidden pattern has no proper nonempty prefix consisting of its largest letters, as seen by inspection. Thus an occurrence in a skew sum must lie within one component. Cutting at every prefix consisting of the largest letters uniquely factors any permutation, giving $F=G/(1-G)$. The proposed formula is equivalent to $F=x+xF+F^2$, or
$$G=x+G^2/(1-G).$$
Consequently the unresolved enumeration asks for the same coefficients as ordered rooted trees with no unary nodes, counted by leaves.

One exact test for growing the class may be useful. Insert a new maximum at the cut $P|Q$ of an avoider. It is legal precisely under both conditions below.

* Every bottom of an inversion in $P$ exceeds every letter of $Q$.
* For every four letters $b,c,d,e$ in order in $Q$ with $d<b<e<c$, the prefix $P$ contains no $a$ with $d<a<b$.

Indeed a new forbidden pattern must use the maximum. In either length-four pattern the maximum is third, and an inversion followed after the maximum by a value above its bottom gives exactly one of the two patterns, according to the value's comparison with the inversion top. In the length-six pattern the maximum is second and the inequalities are exactly the remaining requirements. Deletion of the maximum gives a unique parent. This gives an exact recursion, but I have no derivation of the tree equation from it.

## 5 | recall

I recall the sharp anti-concentration theorem of Hollom and Portier for Rademacher sums as giving, in its first positive range,
$$
\inf_{m\ge1,\,\sum c_i^2=1}
\Pr\left(\left|\sum_{i=1}^m c_i\varepsilon_i\right|\ge t\right)=\tfrac12
\qquad (0<t\le1/\sqrt7).
$$
This statement directly gives an affirmative answer, including the endpoint. I am relying on memory of that theorem, without independently proving the small-coefficient part here.

For a direct check when some $|a_i|\ge1/\sqrt7$, condition on all other signs. The two possible sums differ by at least the length of the open interval $(-1/\sqrt7,1/\sqrt7)$, so at most one lies inside. Equal coefficients on two terms yield equality. The endpoint also matters for the general case. With seven equal positive coefficients, the absolute sum equals $1/\sqrt7$ on $2\binom73=70$ of the $128$ sign vectors, so at any strictly larger threshold the probability falls to at most $58/128<1/2$. Thus a result omitting the endpoint on the upper side would need careful interpretation, though a bound at every smaller threshold extends by continuity from above.

## 6 | partial

The inequality holds when $g=|f|$ is nondecreasing up to a point $p$ and nonincreasing thereafter. Write $A=g(-\infty)$ and $B=g(+\infty)$. For $x<y<p$, take an interval centered at $x$ with average $h$. If $h\le g(y)$ then $Mg(y)\ge h$ by monotonicity near $y$, except possibly at a jump. At a jump one can instead use the left limit $g(y-)$ in this entire argument, since $Mg(y)\ge g(y-)$. Explicitly, if $h>g(y-)$, its right endpoint must exceed $y$. Keep that endpoint and move the center to $y$. The removed initial segment ends to the left of $y$ and has values at most $g(y-)$, so the average increases. Thus $Mg$ is nondecreasing on $(-\infty,p)$ and symmetrically nonincreasing on $(p,\infty)$.

A possible dip at $p$ requires care. Put $L=g(p-), U=g(p+)$. Every left-centered average is at most $\max(L,(L+U)/2)$ since at most half its length lies to the right, and similarly on the right. Moreover $Mg(p)=(L+U)/2$ by shrinking intervals. Continuity of each fixed-radius average implies both one-sided limits dominate $Mg(p)$, so the smaller-side limit equals it. Hence there is no dip. At either infinity $Mg$ dominates the corresponding tail limit and also $(A+B)/2$ by expanding radii. Therefore
$$V(Mg)\le2\sup g-A-B-|A-B|/2=V(g)-|A-B|/2,$$
which suffices by contraction under absolute values. The centered maximal variation problem for several peaks is left open.

## 7 | partial

I obtain $R\sqrt{\log R}\lesssim_d K_d(R)\lesssim_d R^2$. Write $Y=X+Z$ with density $p$ and $m(y)=E[X\mid Y=y]$. Differentiation gives $m=y+\nabla\log p$, hence $b=d-I(p)$ by conditional orthogonality, where $I$ is Fisher information. A comparison prior with density a rescaled square of a smooth bump inside the unit ball has information $O_d(R^{-2})$, which convolution cannot increase by conditioning its score on the sum. Thus $\|\nabla p\|_1\le\sqrt{I(p)}\lesssim_d1/R$ at optimality.

By uniqueness $p$ is radial. The density $g(r)=|S^{d-1}|r^{d-1}p(re_1)$ of $|Y|$ vanishes at both endpoints. Its negative derivative part integrates to at most $\|\nabla p\|_1$, so $\|g'\|_1\lesssim_d1/R$ and $E[1/|Y|]\lesssim_d1/R$ by integrating the derivative formula. Hence $E[1/(1+|X|)]\lesssim_d1/R$ by conditioning on $|Z|\le1$. Given $X$, the excess of $|Y|$ over $|X|+Z_\parallel$ is nonnegative and has mean at most $\sqrt{|X|^2+d}-|X|$. Here $Z_\parallel$ is the component along $X$, using any direction at zero. Integration by parts therefore bounds the characteristic function of $|X|$ by
$$|\phi(t)|\lesssim_d e^{t^2/2}\left((R|t|)^{-1}+|t|/R\right).$$
For $T=\sqrt{(\log R)/2}$, squaring and integrating on $[1/R,1]$ and $[1,T]$, with the trivial bound near zero, gives $\int_{-T}^T|\phi|^2=O_d(1/R)$. Weighting by $1-|t|/T$ gives at least $T\sum w_i^2\ge T/K$ by the nonnegative squared-sinc transform, where $w_i$ are shell masses.

For the upper bound the risk $H(t)=E|m(te_1+Z)-te_1|^2-b$ is nonpositive on $[0,R]$ and zero on support radii by rotational invariance and first variation. Indeed mixing in mass $s$ at $te_1$ changes Bayes risk by $sH(t)+o(s)$ since refitting costs at most $4R^2s E_{te_1}[s\varphi_t/((1-s)p+s\varphi_t)]=o(s)$ by dominated convergence, with $\varphi_t$ the shifted Gaussian density. Continue the Gaussian kernel and polynomial square analytically. On $|t-3R|\le 8R$ the modulus is $O_d((1+R^2)e^{32R^2})$ while $H(3R)\ge4R^2-d$. Jensen's formula bounds zeros within $4R$ by $O_d(R^2)$. Matching these bounds remains open here.

## 8 | partial

A sufficient geometric condition is area strictly greater than four and an interval as the projection in at least one direction. In particular connectivity suffices with any fixed threshold greater than four. This uses only slicing.

Rotate so the vertical projection is an interval $I$. If its length $W$ is finite and positive, Fubini gives some horizontal slice of length strictly greater than $4/W$. Its diameter is at least its length, so there are two points in it with separation $s>4/W$. From the common height $h$ at least one end of $I$ is at distance at least $W/2$. In that direction the height at distance $2/s$ from $h$ lies strictly inside $I$. By the definition of projection a point of the set exists at this height. These three points form a triangle of area $s(2/s)/2=1$. For unbounded $I$ any positive-length slice works by moving toward an unbounded end. A zero-length projection cannot have positive area.

The same argument gives an upper bound $4m$ on the area of a triangle-avoiding set whose projection in some direction consists of at most $m$ intervals, by intersecting the set with each associated strip. This does not control arbitrary measurable sets. In particular positive measure of a projection alone does not ensure that the required displaced height belongs to it.

## 9 | partial

There is an exact reduction up to dimension-dependent constants to occupation of vertices with unvisited neighbors. Call a time $t$ exposed if the current vertex has a neighbor outside the range through $t$, and write $L_n$ for the number of such times with $1\le t<n$. At such times let $u$ count unvisited neighbors and $h$ count previously traversed incident edges. The conditional probability of increasing the range is
$$p_t=\frac{u}{\beta h+2d-h}.$$
It vanishes otherwise. Since $1\le h\le2d-1$ at exposed times, summing conditional expectations gives
$$
\frac{E L_n}{2d\beta}\le E R_n-2\le
\frac{2d-1}{\beta+2d-1} E L_n.
$$
Thus for fixed reinforcement the question is equivalent to the same power bound on expected exposed occupation. In particular the desired bound holds uniformly with constant $2d+1$ for $n\le\beta^{d+1}$ by $L_n\le n$. A binomial domination for $R_n-2$ with parameters $n-1$ and $(2d-1)/(\beta+2d-1)$ follows by generating the discovery decision at each time with a fresh uniform variable.

A deterministic boundary-size estimate cannot alone supply the missing occupation bound. A visited straight segment of arbitrary length is attainable with positive probability, and every one of its vertices is exposed in dimensions at least two. Even controlling the size would require a separate argument controlling revisits. No sublinear occupation estimate for arbitrarily large times follows from this reduction.

## 10 | partial

For a plane of order $q$, a logarithmic bound holds from elementary sampling, without coordinates. There are $v=q^2+q+1$ lines of $q+1$ points each. Select points independently with probability $p=4\log(v)/(q+1)$ when this is below one. For each line the count has mean $\lambda=4\log v$, probability of zero at most $v^{-4}$ and probability of at least $3\lambda$ at most $(e^2/27)^\lambda$ by the binomial Chernoff bound. The sum over all lines of both probabilities is below one. If the displayed probability would reach or exceed one, take every point. This gives $C=12\log v$.

Conversely $C=2$ is impossible in every plane of order $q\ge2$. If $s$ points meet every line in one or two points, the lines with two points are in bijection with the $\binom{s}{2}$ pairs. Counting incidences then yields
$$q^2+q+1=s(q+1)-\binom{s}{2}\le(q+1)(q+2)/2,$$
where the quadratic on integers is maximized at $q+1$ and $q+2$. This contradicts $q>1$. The original question asks whether some absolute larger constant works. Sampling here pays a logarithmic cost to eliminate empty lines and does not settle that issue.

## 11 | recall

I recall Lidický and Pfender's exact pentagon theorem, following the asymptotic results of Grzesik and independently Hatami, Hladký, Král’, Norine and Razborov. The exact statement I recall is that a balanced blow-up of the five-cycle maximizes the number of pentagons in a triangle-free graph on each fixed number of vertices, with an additional extremizer on eight vertices. This is the substantive external input and I do not independently prove it here.

To translate it, every pentagon of a triangle-free graph is induced since any chord would cut off a triangle. In the blow-up, projecting a five-cycle onto its part indices gives a closed five-step walk on the five-cycle. The steps are $\pm1$ modulo five. Their sum must be divisible by five and odd, hence equal to $5$ or $-5$. Thus the pentagon uses every part exactly once. Conversely every choice of one vertex in each part gives one pentagon up to rotation and reversal. The count is the product of the five part sizes. Moving one unit from a larger to a smaller part differing by at least two increases the product for positive sizes, so the balanced value is exactly $q^{5-r}(q+1)^r$. The asymptotic theorem alone would not justify this rounding.

## 12 | partial

A fragment argument in the spirit of the modern sunflower bounds (Alweiss–Lovett–Wu–Zhang and Rao) gives $(O(k\log(2n)))^n$. Here are details. Put $L=1+\lfloor\log_2 n\rfloor$, $p=1/(2kL)$ and $\kappa=1024/p$. Given more than $\kappa^n$ sets, choose a largest core $C$ contained in more than $\kappa^{n-|C|}$ members. Its size is below $n$. A uniform random remainder $S$ of a member containing it satisfies
$\Pr(F\subseteq S)\le\kappa^{-|F|}$ for nonempty $F$ by maximality.

For any current distribution on sets of size at most $r$ satisfying that inclusion bound with factor two, expose a fresh Bernoulli-$p$ subset $W$ of the ground set. For each current $S$ choose a smallest $F\subseteq S$ such that $W\cup F$ contains a support set. The probability over $S,W$ that $|F|>r/2$ is at most
$$2\cdot2^r(p\kappa)^{-r/2}\le2\cdot16^{-r}.$$
Indeed encode by $U=W\cup F$ and $F$. Minimality makes $F$ disjoint from $W$ and contained in every support set inside $U$, giving at most $2^r$ choices. Recover $W=U\setminus F$, whose probability is at most $p^{-|F|}$ times that of $U$, and charge originals containing $F$ by the inclusion bound.

Repeat with $r=n,\lfloor n/2\rfloor,\ldots,1$, discarding bad originals and replacing survivors by their fragments. Stop on losing half the original mass. Until then the normalized inclusion bound holds since fragments shrink. Expected total loss is at most $\sum_{r\ge1}2\cdot16^{-r}=2/15$, so by Markov success has probability at least $11/15$. On success an empty fragment certifies the union of exposures contains an original remainder by backward substitution.

This union has Bernoulli density at most $1/(2k)$. Independently color each element uniformly with one of $2k$ colors. By monotonicity each color class contains a remainder with probability at least $11/15$. The expected number of successful colors exceeds $k$, giving $k$ disjoint nonempty remainders. Restoring $C$ gives the sunflower. Removing the logarithm remains unresolved here.

## 13 | full

No. Take $n=7$, $k=3$, $B=\{2,3,4\}$ and $D=\{5,6,7\}$. Use the Hilton–Milner construction consisting of $B$ together with all triples containing $1$ and meeting $B$. Star members intersect at $1$, and each intersects the extra triple by definition.

The empty set occurs. Every singleton occurs. For $1$ subtract $B$ from $\{1,2,3\}$. For $x\ne1$, take $b\in B\setminus\{x\}$ and subtract $\{1,b,y\}$ from $\{1,b,x\}$ with $y$ outside that latter triple.

Among pairs avoiding $1$, every pair $P$ meeting $B$ occurs. Indeed $\{1\}\cup P$ is a member and one can subtract a star member whose other two elements are outside $P$, including some $b\in B\setminus P$. These give $\binom62-\binom32=12$ distinct pairs. Additionally $\{1,x\}$ occurs for each $x\in D$ by subtracting $B$ from $\{1,2,x\}$.

The total is at least $1+7+12+3=23$, strictly above $1+6+15=22$. The strict hypothesis $n>2k$ holds.

In fact the same construction works for $n=2k+1$, $k\ge3$, taking $B,D$ of size $k$ and the star restricted to meeting $B$. Relative to all subsets avoiding $1$ of size at most $k-1$, at most $k$ are lost. For a target $P$ of size at most $k-2$, complete $\{1\}\cup P$ to a star member $A$ using some $b\in B\setminus P$ among the additions. Replace $P$ by equally many elements outside $A$ to get the subtrahend. The same procedure works at size $k-1$ if $P$ meets $B$, by choosing replacements including a point of $B\setminus P$. Only the $k$ subsets of $D$ of size $k-1$ are unaccounted for. Subtracting $B$ from star members gains every $\{1\}\cup T$ with $T\subseteq D$, $|T|\le k-2$, since the slots left can be filled from $B$. The net gain is at least $2^k-2k-1>0$.
