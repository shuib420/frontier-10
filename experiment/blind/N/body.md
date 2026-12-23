I obtain a conditional upper bound of 32 and a necessary obstruction for any counterexample. The obstruction must occur separately in the radial ordering from **every** hull vertex. The unconditional question remains open in this argument.

### How to test for the obstruction

Take a hull vertex \(p\) of the proposed 33 points. Use affine coordinates \((u,v)\) with \(p=(0,0)\) and all other points in \(v>0\). Such a coordinate exists by strict separation of the vertex from the hull of the remaining points. Replace the remaining 32 points by

\[
 (x,y)=(u/v,1/v).
\]

Their abscissae are distinct by noncollinearity with \(p\). In increasing abscissa order, a cup has strictly increasing successive slopes and a cap has strictly decreasing successive slopes. One or two points count as both. Write \(c,h\) for the largest cup and cap lengths on a nonempty set \(S\).

Call a cut between consecutive points of \(S\) usable if, with nonempty left and right pieces \(L,R\), either of the following tests succeeds.

* Some maximum cup of \(L\) and maximum cap of \(R\) have the property that every line through two points of the chosen cup passes below every point of the chosen cap, and every line through two points of the chosen cap passes above every point of the chosen cup.
* The same test succeeds after reflecting all ordinates, \(y\mapsto-y\).

Only the two selected chains need satisfy the line conditions. They need not be unique. A line test on a singleton is vacuous.

**Necessary condition.** If there is no convex seven, then for every choice of \(p\) there is a contiguous interval of the 32 transformed points having no usable cut, with one of these profiles.

| Maximum cup | Maximum cap | Minimum interval size |
|---:|---:|---:|
|3|6|17|
|4|5|26|
|4|6|27|
|5|4|26|
|5|5|31|
|5|6|32|

Consequently a single ordering that avoids these obstructions suffices to prove the desired conclusion for that input. The search only needs intervals. One can also start at the full set and recursively split at any usable cut, stopping when \(c+h\le8\) or when no cut works. Successful reduction to the small-parameter leaves proves the conclusion.

### Proof

Within the open half-plane the transformation preserves segments in both directions. Indeed, transformed convex combinations use the original coefficients reweighted proportionally to the positive denominators, and the map is its own inverse. Thus convex position is preserved away from \(p\). A transformed cup together with the original vertex \(p\), after pulling back the cup, is in convex position. Each consecutive cup edge supports the cup from below by slope monotonicity. The upper side of its line \(y=mx+b\) pulls back to \(1>mu+bv\), containing \(p\) strictly. Hence each such edge exposes its two endpoints on the new hull, and \(p\) remains extreme. In particular under the no-seven hypothesis we have \(c\le5,h\le6\) throughout. A convex set of size greater than seven also gives seven by deletion.

For a nonempty set with parameters bounded by \(c,h\), a general bound without any cut condition is
\[
 B(c,h)=\binom{c+h-2}{c-1}.
\]
For a proof, if either parameter is one the bound is one. Otherwise color the points ending a cup of length \(c\) red. The nonred points have maximum cup at most \(c-1\). A cap of length \(h\) in the red points could be extended backwards by the penultimate point of a witnessing cup ending at the first cap point. Its last cup slope has to exceed the first cap slope, since a smaller slope extends the cup and equality violates general position. Thus the red points have maximum cap at most \(h-1\). Induct and add by the binomial identity.

Use the following smaller budget, symmetric and nondecreasing in both parameters, for \(1\le c,h\le6\).
\[
 D(c,h)=
 \begin{cases}
 B(c,h)&c+h\le8,\\
 \displaystyle\sum_{i=6-h}^{c-1}\binom5i&c+h>8.
 \end{cases}
\]
The rows in increasing \(c\), with columns in increasing \(h\), are
\[
\begin{pmatrix}
1&1&1&1&1&1\\
1&2&3&4&5&6\\
1&3&6&10&15&16\\
1&4&10&20&25&26\\
1&5&15&25&30&31\\
1&6&16&26&31&32
\end{pmatrix}.
\]

At a cut of the first kind put \(a=c(L), b=h(R)\). Appending the rightmost selected cap point extends the selected cup. Prepending the leftmost selected cup point extends the cap. The two resulting chains are respectively the lower and upper boundaries of their union, by the slope inequalities, so all \(a+b\) chosen points are extreme. For two singletons this holds directly. Therefore
\[
 a<c,\qquad b<h,\qquad a+b\le6.
\]
The key inequality is
\[
 D(a,h)+D(c,b)\le D(c,h).
\]
For \(c+h\le8\) this follows from monotonicity and the binomial identity. Otherwise increase \(a,b\) if necessary to sum to six within their strict bounds, possible since \((c-1)+(h-1)\ge6\). Then \(a+h,c+b\ge7\). The displayed sum formula for \(D\) also holds when the parameters sum to seven or eight, by the single-term case and the binomial identity respectively. The two summation intervals partition the parent interval at index \(a=6-b\), proving the inequality. Reflection just swaps the parameters.

Initially \(32>D(5,6)=31\). Whenever a set exceeds its actual budget and admits a usable cut, at least one child exceeds its own budget by the inequality and monotonicity. Descend to that child. The size decreases strictly. The terminal interval cannot have parameter sum at most eight by the general bound. Reading off the remaining possibilities gives precisely the table.

### Sharp example and limits

Here is a 32-point construction in ordinary Cartesian coordinates demonstrating how close this budget comes to the question. Build \(T(c,h)\) for parameters from one to six. If either is one use one point. Otherwise put
\[
 a=c-1,\qquad b=\min(h-1,6-a).
\]
Place \(T(a,h)\) on the left and \(T(c,b)\) on the right, translating the latter vertically high enough that the first cut test holds for **all** cross comparisons. This is possible because only finitely many lines are involved and translation shifts each right line by the same amount. Mixed triples are strictly oriented, so general position follows inductively.

A cup using both sides can contain only one right point because a left point followed by two right points makes a cap. Likewise a crossing cap contains only one left point. Hence the cup and cap bounds hold by induction. In a convex subset meeting both sides, the lower chain contains only the rightmost right point from that side, and the upper chain only the leftmost left point from that side. Thus the left points form a cup and the right points a cap, bounding the total by \(a+b\le6\). Subsets confined to one side are handled inductively. The budget calculation above is an equality for these choices of \(a,b\), so the sizes are \(D(c,h)\). In particular \(T(6,6)\) has \(31+1=32\) points and avoids seven.

The top split in the example illustrates why singleton sides matter. For \(c=h=6\), \(a=5,b=1\), the right side has no pair line. The only mixed comparison needed is that the new right point stands above each left line. This suffices to extend a five-point cup to six and never to seven. At the other extreme, if both sides are singletons, the unique segment counts as both chains and the bound is two.

The missing step is to rule out the large, unsplittable intervals in the table simultaneously over all hull vertices, or exhibit an actual counterexample. The recurrence only controls a split once the required chains exist. The calculation checks the finite recurrence and the constructed example, and cannot guarantee cuts on arbitrary data.
