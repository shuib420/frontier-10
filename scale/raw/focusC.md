UTC start 2026-12-23T17:51:56Z · UTC finish 2026-12-23T17:57:22Z

## 1 | partial

I obtain the $\Omega(n^{3/5})$ scale I remember from Bukh and Rudenko. Set $m=\lfloor n^{3/5}\rfloor$. While at least $3m$ entries remain, take the first $3m$ and group them into triples of consecutive ranks **within this prefix**. At least $m/2$ triples have original value span at most $2n/m$, since the spans are disjoint. Retain these short triples.

Read their labels in order of occurrence of their smallest elements, then separately of their middle and largest elements, obtaining three permutations. For each label record three integers, one per pair of permutations, the longest common subsequence length ending there. These vectors are distinct. Indeed for any two labels some two permutations order them alike, giving a strict increase in the associated coordinate. Thus some pair has a common subsequence of length at least $h=\lfloor(m/2)^{1/3}\rfloor$. Keep exactly $h$ matching labels in it. Their two entries per label form disjoint twins because distinct triples are totally ordered by value.

Delete the prefix and every remaining entry within any selected triple's value interval. The cost is at most $3m+2nh/m=O(m)$ per round. Later pairs always compare the same way with both members of each earlier pair. Concatenating over $\Omega(n/m)$ rounds proves the bound. To reach $2/3$ by this strategy one would need a stronger selection step or lower deletion cost.

## 2 | partial

No example can lie in a union of two parallel planes. A planar set has a singleton projection perpendicular to its plane. Otherwise choose coordinates with the two occupied levels at heights $0,1$ and a horizontal vector $v$ separating every pair within each level (exclude finitely many lines). Let $A,B$ denote the two nonempty sets of horizontal scalar products. Directions $(v,t)$ have projection sets $A\cup(B+t)$. For $t>\max A-\min B$ the size is $|A|+|B|$, and at equality it drops by exactly one.

More generally, for every direction $w$ the sum of $|S\cap L|-1$ over occupied lines $L$ parallel to $w$ must be even. Take a generic direction in $w^\perp$, avoiding all further coincidences, and compare with an unrestricted generic projection. Thus even a single uniquely represented segment direction rules out the configuration.

There is also a divisibility restriction. If $S$ has no three collinear then every segment direction occurs an even number of times, forcing $4\mid |S|$ since $|S|$ and $\binom{|S|}2$ are both even. The two-level argument does not rule out simultaneous collisions among several level pairs for every choice of $v$. Existence in general is unresolved here.

## 3 | full

No. For any positive multiple $n$ of three take
$$
D=\{(i+1/3)/n:0\le i<n,\ i\in\mathbb Z\}.
$$
Color $s\in D$ by $\lfloor 3s\rfloor$. No element lies at a third boundary. Put $t_s=\tan(\pi(s+1/6))$ and take the point $(1+t_s^2,t_s(1+t_s^2))$. These parameters are finite and distinct, and $t_s$ is recovered as the ratio of the second coordinate to the first.

A line restricts to a nonzero polynomial $b t^3+a t^2+b t+a+c$ and so meets at most three points. For three distinct parameters the collinearity condition is exactly $t_1t_2+t_2t_3+t_3t_1=1$, by comparing the linear and cubic coefficients of the monic polynomial with those roots (the quadratic and constant terms are free). Expanding the cosine of the sum of the three angles gives the equivalent condition $s_1+s_2+s_3\in\mathbb Z$.

Given distinct same-color $s_1,s_2$, take $s_3=-s_1-s_2\pmod1$ in $[0,1)$. It belongs to $D$ since $-2/3\equiv1/3\pmod1$. Three numbers inside the same open third have sum strictly between consecutive integers, so $s_3$ has another color and is distinct. This supplies the required third point on every candidate line. The construction uses the familiar cubic group law, verified here directly.

## 4 | partial

An exact reduction isolates the contribution of permutations indecomposable under both sums. Let $F$ count nonempty avoiders and $B$ count those of length at least two that admit neither a direct nor a skew cut. A direct cut puts all lesser values first, a skew cut all greater values first. The two types cannot coexist because the first and last entries would have to compare both ways.

None of the three forbidden patterns has a skew cut, so arbitrary skew concatenations of avoiders are legal. Cutting at every skew cut gives a unique sequence of skew-indecomposables. Thus skew-decomposables contribute $F^2/(1+F)$.

Of the forbidden patterns only $2143$ has a direct cut, uniquely between its two descents. In a decomposition at all direct cuts, at most one component can have size greater than one, since every such component has a descent. This is sufficient as well. Direct-decomposables beginning with a singleton contribute $xF$. Those beginning with a nonsingleton direct-indecomposable contribute $(F-x-xF)x/(1-x)$ since the suffix must be nonempty increasing. Hence
$$
B=F/(1+F)-x-2xF+x^2/(1-x).
$$
The proposed formula has $F=x+xF+F^2$. It remains to independently count $B$ and show it equals the right side evaluated at that proposed series. This would suffice because the displayed relation determines $F$ recursively from $B$.

## 5 | partial

Write $t=1/\sqrt7$ and absorb coefficient signs. If $\max a_i\ge t$, conditioning on all other signs gives two possibilities separated by at least $2t$, so at most one belongs to $(-t,t)$.

Here is another range using the classical Berry–Esseen inequality with universal constant $0.56$ (a remembered bound due to Shevtsova). For independent centered variables of total variance one this bounds Kolmogorov distance to the standard normal by $0.56$ times the sum of absolute third moments. Hence
$$
\Pr(|X|<t)\le 2t/\sqrt{2\pi}+1.12\sum_i|a_i|^3<1/2
$$
whenever $\sum_i|a_i|^3\le 0.17$. The bound uses only the maximum Gaussian density and applies at atoms by one-sided limits.

A further range is at least eight coefficients of magnitude $\ge t/2$. Condition on all but eight of these. Regard the plus signs as a subset of eight labels. Any inclusion adding at least two labels increases the sum by at least $2t$. Thus a random maximal chain formed by a uniform ordering hits at most two subsets producing values inside $(-t,t)$. A given $j$-set appears with probability $1/\binom8j$, so the sum of these reciprocal weights over successful sets is at most two. At most $70$ have weight $1/70$ and the remainder have weight at least $1/56$, giving at most $126$ of $256$ possibilities.

The threshold cannot increase. For seven equal coefficients the two central sign layers have absolute sum exactly $t$ and total mass $70/128>1/2$. The probability lower bound likewise cannot increase, by two equal coefficients. I associate the general anti-concentration problem with work by Hollom and Portier but do not reproduce a general theorem here. The remaining case has maximum below $t$, cubic sum above $0.17$, and fewer than eight coefficients at least $t/2$.

## 6 | partial

The estimate holds whenever $g=|f|$ is nondecreasing up to some point $p$ and nonincreasing thereafter. Write $L=g(-\infty), U=g(+\infty)$ and $H=\sup g$.

First $Mg$ has the same monotonicity. For $x<y<p$, every centered interval at $x$ with right endpoint at most $y$ has mean at most $g(y-)\le Mg(y)$ by taking small symmetric intervals. If the endpoint exceeds $y$, trim the left end to center at $y$. The part removed lies to the left of $y$ and has mean at most $g(y-)$. Thus the original mean is bounded by $Mg(y)$. At $y=p$ one must handle a possible jump.

Reflection proves monotonicity on the other open half-line. The value $Mg(p)$ is at most either one-sided limit of $Mg$, since each fixed-radius average is continuous. Conversely, for $x<p$ the trimming argument gives $Mg(x)\le\max\{g(p-),Mg(p)\}$, and similarly on the right. Since $Mg(p)\ge(g(p-)+g(p+))/2$, at least one of the two limits equals $Mg(p)$. Hence there is no extra dip.

The limits of $Mg$ are $L'=\max(L,(L+U)/2)$ and $U'=\max(U,(L+U)/2)$. Indeed small and arbitrarily large radii give the lower bounds. For centers tending left, intervals staying left of a fixed large central compact interval have means within $\epsilon$ of $L$. Those reaching it have radii tending to infinity, negligible compact contribution, and at most half their length in the right tail. Reflect for the other end. Consequently
$$
V(Mg)\le 2H-L'-U'\le V(f)-|L-U|/2.
$$
Here $V(f)\ge V(g)\ge2H-L-U$. Multiple peaks remain open in this argument.

## 7 | partial

I obtain $K_d(R)\gtrsim_d R\sqrt{\log R}$. Write $Y=X+Z$, density $p$, $J=\int|\nabla p|^2/p$. Differentiating the Gaussian kernel gives $\nabla\log p(Y)=-E[Z\mid Y]$, hence $b=d-J$ by orthogonal projection. The optimizer has $J=O_d(R^{-2})$. Indeed use as competitor a normalized squared smooth bump supported inside the unit ball dilated by $R$. Its Fisher information scales by $R^{-2}$ and convolution decreases it by conditional Jensen applied to the input score (differentiate the input density in convolution).

Put $T=|Y|$, $S=|X|$. Integration by parts with the radial unit field gives $(d-1)E[1/T]\le\sqrt J$. With the field $e^{it|y|}y/|y|$ it gives $|t\,E e^{itT}|\le2\sqrt J$. Boundary terms vanish by Gaussian tails and bounded density at zero with $d\ge2$. Also $E[1/(1+S)]\lesssim_d 1/R$ by restricting to $|Z|\le1$.

Given $X$, let $G$ be the projection of $Z$ on its direction, using a fixed direction at zero. Then $E[|T-S-G|\mid X]\lesssim_d(1+S)^{-1}$. For $S\le1$ use $2|Z|$. Otherwise concavity of square root gives $0\le T-S-G\le |Z|^2/(2S)$. Thus
$$
|E e^{itS}|\lesssim_d e^{t^2/2}(|t|^{-1}+|t|)/R.
$$
For $H=\sqrt{(\log R)/2}$, the squared modulus integrates over $[-H,H]$ to $O_d(1/R)$. Use the trivial bound up to $1/R$, then integrate to $1$, then bound the remainder by $O_d(H^3R^{-3/2})$. Weighting by $1-|t|/H$ gives at least $H\sum p_j^2\ge H/K_d(R)$ for finitely many radial masses $p_j$, since the triangular weight has nonnegative Fourier transform $H\operatorname{sinc}^2(Hs/2)$. With infinitely many radii the lower bound is immediate. A matching upper bound is missing.

## 8 | partial

Suppose a rectangle of side lengths $W,H$ contains a fraction $p>1/2$ of its area in the set, with $pWH>4/(2p-1)$. Then the required triangle exists. Work inside this rectangle in aligned coordinates. Choose $1/2<q<p$ sufficiently close to $p$ that $qWH>4/(2q-1)$.

By Fubini some measurable horizontal section $A$ at height $y$ has length $>qW$. The set of heights with measurable positive-length sections has measure at least $pH$ since section lengths are at most $W$. Hence some such height $z$ satisfies $|z-y|>qH/2$. Let $h=2/|z-y|$. If no two points of $A$ differ by $h$, the translates $A,A+h$ are disjoint inside an interval of length $W+h$. Then
$$
2qW<2|A|\le W+h<W+4/(qH),
$$
contrary to our choice. Two points separated by $h$ and any point of the section at $z$ give area one.

In particular this treats sets with arbitrarily fragmented sections at uniformly high density in a sufficiently large rectangle. Lebesgue differentiation supplies high density only at possibly tiny scales. The argument gives no universal bound for sets spread thinly over large regions.

## 9 | partial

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

## 10 | partial

For planes of order $q$ the maximum intersection can be made $O(\log q)$. Independently include each point with probability $p=4\log(q)/(q+1)$ for large $q$. Each line has mean count $4\log q$, emptiness probability at most $q^{-4}$, and probability of count at least $12\log q$ at most $(e^2/27)^{4\log q}$ by the binomial Chernoff bound. The union bound over $q^2+q+1$ lines gives positive success probability. Finitely many small orders can use the entire plane.

Conversely any universal integer bound must be at least four. For a set of size $m$ with counts $1\le s_L\le C$, sum $(s_L-1)(C-s_L)\ge0$ over lines. Each point lies on $q+1$ lines and each ordered pair of distinct points determines one line, so
$$
0\le -m^2+[C(q+1)+1]m-C(q^2+q+1).
$$
For $C=3$ the discriminant is negative for all sufficiently large $q$, contradicting existence in planes of arbitrarily large prime order. This is a first- and second-moment barrier. For $C=4$ the discriminant is positive, so these estimates leave the constant-bound question unresolved.

## 11 | partial

I recall the Erdős pentagon results of Grzesik and Hatami–Hladký–Král’–Norine–Razborov, and an exact result attributed to Lidický and Pfender. Here is a proof for minimum degree $\delta>3n/8$, related to Jin’s homomorphism theorem.

Add edges until maximal triangle-free. Every nonadjacent pair has a common neighbor, whose neighborhood avoids both their neighborhoods. Hence they have at least $3\delta-n>n/8$ common neighbors. Fix any pentagon $v_i$ (otherwise done), indices modulo five. Each vertex has at most two cycle neighbors. Let $A_i$ consist of common neighbors of $v_{i-1},v_{i+1}$, so $|A_i|>n/8$. The five classes are disjoint. Their edges can only join consecutive classes, by shared neighbors.

Consecutive classes are completely joined. Otherwise nonadjacent $x\in A_i,y\in A_{i+1}$ have a common neighbor $w$. These three are distinct from the cycle vertices by their adjacencies. Among these eight vertices every independent set has size at most three, as only one cycle vertex avoids both $x,y$, and $w$ touches both. Summing their degrees now gives at most $3n$, impossible.

An outsider touching two classes must therefore touch classes $i,i+2$. Replace $v_i,v_{i+2}$ in the cycle by the two neighbors. In the new partition the outsider belongs to class $i+1$ and the old cycle vertices remain in their respective classes. Completeness forces membership in the original $A_{i+1}$, impossible.

There are fewer than $3n/8$ outsiders. Each thus touches exactly one class $i$. If it misses $v_i$, common neighbors with each of $v_i,v_{i\pm2}$ give three disjoint outsider sets exceeding $n/8$ each. Thus it touches $v_i$, and the same reasoning forces outsider groups touching $v_{i\pm2}$ of size $>n/8$. Iterating forces all five, impossible.

Every pentagon traverses all classes since five increments $\pm1$ summing to zero modulo five agree. Thus the count is bounded by $\prod |A_i|$, maximized by balancing. Lower degrees remain untreated.

## 12 | partial

Under the restriction that distinct members have intersections of size at most $t<n$, a sunflower-free family satisfies
$$
|\mathcal F|\le(k-1)^{t+1}\frac{n!}{(n-t)!}.
$$
This yields a constant to the $n$th power even when $t$ grows as $A n/\log n$ with fixed $A$ and $n\ge2$, since the factorial quotient is at most $n^t$.

For $t=0$ the members are disjoint, so at most $k-1$ occur. Otherwise take a maximal disjoint subfamily. It has fewer than $k$ members, and its union of size at most $(k-1)n$ hits every member. Some point occurs in at least $|\mathcal F|/((k-1)n)$ members for a nonempty family. Removing it from just these members preserves distinctness, reduces the intersection bound to $t-1$, and cannot produce a sunflower, since restoring that point would enlarge the common core. Induction proves the formula.

This is the classical Erdős–Rado argument with early termination. Taking $t=n-1$ brings back the factorial loss. I remember the stronger general logarithmic-base bound of Alweiss, Lovett, Wu and Zhang and subsequent refinements. The argument here does not give a constant base for unrestricted intersections.

## 13 | full

No. Take $k=3,n=7$, $T=\{2,3,4\}$ and $U=\{5,6,7\}$. Use the triple $T$ together with all triples containing $1$ and meeting $T$. Two of the latter share $1$, and each meets $T$ by definition.

The empty difference occurs. All singletons occur as well. The singleton $\{1\}$ comes from $\{1,2,3\}\setminus T$. For $x\in T\cup U$, choose $t\in T\setminus\{x\}$ and $y\in(T\cup U)\setminus\{x,t\}$. Then $\{1,t,x\}\setminus\{1,t,y\}=\{x\}$.

Every pair $D\subseteq T\cup U$ meeting $T$ occurs. Take $A=\{1\}\cup D$ and $B=\{1,t,u\}$ where $t\in T\setminus D$ and $u\in U\setminus D$. Then $A\setminus B=D$. This gives $\binom62-\binom32=12$ pairs. Three further pairs $\{1,u\}$ for $u\in U$ arise from $\{1,2,u\}\setminus T$.

Thus at least $1+7+12+3=23$ distinct differences occur, exceeding $1+6+15=22$. This family is the familiar Hilton–Milner construction, with the counts checked directly.

In fact take any $k\ge3$, $n=2k+1$, partition the ground set into $\{1\},T,U$ with $|T|=|U|=k$, and use the same rule for $k$-sets. For any $D\subset T\cup U$ of size $j\le k-2$, choose a shared set $H$ disjoint from $D$ of size $k-j$ containing $1$ and an element of $T$. Then $A=H\cup D$, $B=H\cup E$ work for any $j$-set $E$ outside $A$. For $j=k-1$ and $D$ meeting $T$, take $H=\{1\}$ and require $E$ to meet $T$, possible since $D$ misses some element of $T$. Thus only $k$ subsets of $U$ of size $k-1$ are unaccounted for in the proposed bound. Subtracting $T$ from members containing $1$ adds every $\{1\}\cup D'$ with $D'\subset U$, $|D'|\le k-2$, giving a surplus of at least $2^k-2k-1>0$.
