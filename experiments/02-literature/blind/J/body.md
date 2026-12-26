Write $n$ for the number of planes, $F_r(x)=\sum_{j=0}^r\binom{x}{j}$, and put
$$
D(x)=\sum_{j=0}^{d-1}(d-j)\binom{x}{j},\qquad
L(x)=D(x)-F_{d-1}(x)=\sum_{j=0}^{d-2}(d-1-j)\binom{x}{j}.
$$
Let $s=|S|=F_d(k)$, let $T$ be its complement, and write $b$ for the number of crossing edges. I obtain the requested inequality in the parameter range
$$
\boxed{\quad n\min\{n-d+2,\lfloor L(k)\rfloor+1\}\ \ge\ ds-L(k).\quad} \tag{1}
$$
There is also a local sufficient condition. On some plane, suppose fewer than $n-d+2$ facets have at least one incident chamber in $S$, and at most $L(k)$ facets have both chambers in $S$. Then $b\ge F_{d-1}(k)$. The same test works with $T$ in place of $S$, keeping the same $k$.

For all parameters I get
$$
b\ge D(k)+D(\ell)-D(n),\qquad F_d(\ell)=|T|. \tag{2}
$$
Here and below $\ell\ge k$ because $F_d$ is strictly increasing on $[d-1,\infty)$. The proof leaves a gap outside the sufficient conditions.

### Functions on chambers

Choose a positive side for each plane and record a chamber by its zero-one vector of sides. A feasible pattern gives just one chamber by convexity. Two chambers differing in a single bit share a facet, by joining interior points, and crossing a facet changes just one bit. On plane $i$ the other planes induce a general position arrangement in dimension $d-1$. Its chambers are the relative interiors of the facets lying on plane $i$. Each gives exactly one pair of adjacent chambers.

In dimension $r$ with $m$ planes there are $F_r(m)$ chambers. Inserting the last plane adds as many chambers as the induced arrangement on that plane has, giving the binomial recursion with value one for no planes or dimension zero. In dimension one the induced arrangement on a new point has one chamber. Since $s\ge 2^{d-1}$ and $2s\le F_d(n)$, necessarily $n\ge d$.

The squarefree monomials $x_I=\prod_{i\in I}x_i$ of degree at most $r$ form a basis for real functions on these chambers. In a vanishing linear combination, for each set $I$ of maximum degree with a nonzero coefficient choose a point on the intersection of those planes avoiding all others. Locally all $2^{|I|}$ patterns on $I$ occur with other bits fixed. Taking the alternating difference in the bits of $I$ isolates that coefficient, a contradiction. The constant case is immediate, and the count gives spanning.

For a set $U$ of chambers, scan the basis in increasing degree with lexicographic order on exponent vectors within each degree. Keep each column independent of its predecessors on $U$. The retained sets form a family $A_U$ closed under taking subsets. Indeed, if $x_I$ was dependent, multiply its relation by $x_j$ for $j\notin I$ and $|I|<d$. After $x_j^2=x_j$ every term on the right precedes $x_{I\cup\{j\}}$ by degree or lexicographic order. Also $|A_U|=|U|$ since restrictions span all functions.

Let $e(U)$ count internal edges. For each $i$, the differences of evaluations on the internal pairs differing in bit $i$ are independent linear functionals on functions on $U$, since the pairs are disjoint. They vanish on columns omitting $i$. Summing the resulting bounds yields
$$
 e(U)\le\sum_{I\in A_U}|I|=d|U|-W(U),\qquad
 W(U)=\sum_{I\in A_U}(d-|I|).
$$
For the entire arrangement equality holds since there are $nF_{d-1}(n-1)=\sum_{j=0}^d j\binom nj$ edges. Consequently
$$
 b\ge W(S)+W(T)-D(n). \tag{3}
$$

### A bound for subset-closed families

For completeness, if a nonempty family of $r$-sets has size $\binom xr$ with $x\ge r$, its shadow (all immediate subsets) has size at least $\binom x{r-1}$. Prove this by induction on the size of its ground set, discarding unused elements. The cases $r=1$ and a single member are direct. Otherwise the ground set size is at least $x$. An element of minimum degree occurs in $\binom y{r-1}\le (r/x)\binom xr=\binom{x-1}{r-1}$ members, with $y\ge r-1$. The other members number $\binom zr$, where $x>z\ge x-1$ and $z\ge r$. Apply induction to the other members and to the members containing the element after removing that element. Counting shadows without and with the element, respectively, gives at least
$\binom z{r-1}+\binom y{r-2}$.

To see this suffices, $\binom t{r-1}$ is concave as a function of $\binom tr$ for $t\ge r-1$. The reciprocal of its derivative with respect to that variable is
$$
\frac1r\left(t-r+1+\frac1{\sum_{j=0}^{r-2}1/(t-j)}\right),
$$
which is increasing. The secant slope from $z$ to $x$ thus does not exceed that from $x-1$ to $x$, namely $(r-1)/(x-r+1)$. This is at most $\binom y{r-2}/\binom y{r-1}$, proving the induction step.

If $|U|=F_d(u)$ with $u\ge d-1$, let $h_j$ be the number of retained sets of size $j$. The differences $h_j-\binom uj$ can change sign only from positive to negative, ignoring zeros. Indeed, a strict excess at level $j\ge 2$ forces a strict excess one level down by the shadow bound with parameter greater than $u$. At level zero there is equality. The differences sum to zero, so all prefix sums are nonnegative. Summing the prefixes through levels $0,\ldots,d-1$ yields $W(U)\ge D(u)$. This proves (2) by (3).

### Recovering the missing rank from one plane

Let $V_j$ be the space of functions of degree at most $j$ on the whole arrangement. For $U$ let $K_j(U)$ consist of the functions in $V_j$ vanishing outside $U$. From the column selection rule, the rank on $T$ through degree $j$ is the number of retained columns there through that degree. Hence
$$
 D(n)-W(T)=\sum_{j=0}^{d-1}\dim K_j(S). \tag{4}
$$

Fix plane $i$. Write $a_i$ for the number of its internal $S$ pairs, $b_i$ for its crossing pairs and $m_i=a_i+b_i$. Restrict a function $p\in K_{d-1}(S)$ to the two incident chambers at every facet of this plane. This gives two functions $p_0,p_1$ on the induced arrangement. The map to this pair is injective. Indeed, writing $p=A+x_i B$ with $A,B$ independent of bit $i$, the two restrictions are $A,A+B$. Their coefficients are uniquely recoverable by the basis result in dimension $d-1$ because both degrees are at most $d-1$.

Any nonzero function of degree at most $d-2$ on this induced arrangement is nonzero at least $n-d+2$ times. To verify this, take a leading monomial $x_I$ in the same degree and lexicographic order. The function and its products with each bit outside $I$ have distinct leading monomials $x_I,x_{I\cup\{j\}}$ by squarefree reduction. They are independent by the basis property since their degrees are at most $d-1$. They vanish off the same original support, which must therefore have size at least $1+(n-1)-|I|\ge n-d+2$.

If $m_i<n-d+2$, then $p_1-p_0=B$ has degree at most $d-2$ and support size at most $m_i$, so it vanishes. Thus the common restriction is supported only at the $a_i$ internal pairs. Injectivity gives $\dim K_{d-1}(S)\le a_i$. For $p$ of degree at most $d-2$ each restriction itself vanishes by the same support argument, so $K_{d-2}(S)=0$. Equations (3) and (4) now give
$$
 b\ge D(k)-a_i.
$$
This proves the local test. Interchanging sides gives the variant because $D(\ell)\ge D(k)$.

If the requested inequality fails, then $\sum_i m_i=e(S)+b<ds-D(k)+F_{d-1}(k)=ds-L(k)$. Yet every $i$ has either $m_i\ge n-d+2$ or $m_i\ge a_i\ge\lfloor L(k)\rfloor+1$ by the local test. This contradicts (1).

### Example and limits

In three dimensions use the three coordinate planes followed by
$$
 x+t y+t^2 z=t^3,\qquad t=1,2,3.
$$
Take the eight chambers incident to the origin. All have the last three signs negative. Here $n=6$, $k=3$, $F_2(k)=7$, $D(k)=12$, and $L(k)=5$. The separate exact enumeration gives internal counts $(4,4,4,0,0,0)$ and crossing counts $(0,0,0,7,4,4)$. The fifth plane has $m_5=4<5$ and $a_5=0$, giving a bound of 12 against the actual 15. The calculation checks general position by determinants and lists all signs around each triple intersection. Reaching the chamber count 42 certifies completeness.

At the endpoint $n=d=3$, choose the four chambers on one side of the first plane. Here $k=\ell=2$ and the cut has four edges, exactly $F_2(2)$. Bound (2) gives $2D(2)-D(3)=4$ in this example, and in general can fall short. For instance, take $d=3$, $n=8$, $s=F_3(6)=42$ out of 93 chambers. Then $\ell<7$, and (2) gives less than $D(6)+D(7)-D(8)=21$, below the required 22. Condition (1) also fails. The unresolved step is to control the rank loss in (4), or compensate for it with stronger internal edge bounds, when all planes meet many chambers of each color. The finite checks do not settle that case.
