# Shortest straight cuts of a rectangle and sharp bounds on endpoint error

## Abstract

Every straight cut that halves a rectangle passes through its center. The shortest one joins the midpoints of the long sides. A square has exactly two shortest cuts, one in each side direction. For stock cut with a tolerance, we also determine how far the endpoints can be from a shortest exact cut, given an upper limit on cut length and a lower limit on the area of each piece. The worst error is attained with one piece exactly at its allowed minimum. Even for exact halves, the error can jump when the length limit first permits a cut across the longer dimension.

## Mathematics

### Exact bisection

Let \(R=[0,w]\times[0,h]\), with \(w\ge h>0\). A cut is the entire intersection of \(R\) with a line meeting its interior. We measure ordinary planar area and Euclidean length, ignoring blade width. The orientation of travel is irrelevant.

**Theorem 1.** A cut bisects area if and only if it passes through the center. The minimum length is \(h\). The vertical segment at \(x=w/2\) is the unique minimizer if \(w>h\). If \(w=h\), the horizontal segment at \(y=h/2\) is the only other minimizer.

**Proof.** A half-turn about the center exchanges the two pieces of any central cut. Moving its line parallel to itself by any positive distance toward either side takes a strip of positive area away from one half. Indeed, the strip contains part of a small disk about the center. Hence no displaced line bisects.

The half-turn also interchanges the endpoints of each central cut. They therefore lie on opposite sides, possibly at opposite corners. A cut spanning bottom to top has length at least \(h\), with equality only when vertical. One spanning left to right has length at least \(w\), with equality only when horizontal. These give precisely the stated cuts. \(\square\)

### How much can the endpoints miss by?

To compare two cuts, match their endpoints in pairs, one to one. The cost of a pairing is the larger of the two distances. Let \(D\) be the least cost over both pairings and all shortest exact cuts in Theorem 1. Thus a square allows either target. This measures how far the more displaced endpoint would have to move to restore an optimal cut.

Fix an area floor \(0<A\le wh/2\) for **each** piece and a length cap \(L>0\). Equivalently, the permitted deviation of each area from half is \(wh/2-A\). Put \(p=2A\).

**Theorem 2.** The largest possible \(D\) is the largest of the following available values. If none is available there is no feasible cut. Whenever a maximum exists, it is attained with smaller area exactly \(A\).

1. **Bottom to top.** If \(L\ge h\), include
   \[
   V=\min\left\{\frac w2,\ \frac w2-\frac Ah+\frac{\sqrt{L^2-h^2}}2\right\}.
   \]
2. **Left to right.** If \(w>h\) and \(L\ge w\), include
   \[
   H=\sqrt{\frac{w^2}{4}+\left(h-\frac Aw\right)^2}.
   \]
   For a square this family is already covered by rotating the first one.
3. **Adjacent sides.** Omit this family if \(L^2<2p\). Otherwise, for a square include
   \[
   C=\sqrt{w^2/4+(h-\sqrt p)^2}.
   \]
   For a nonsquare form the interval
   \[
   r=\frac{\sqrt{L^2+2p}+\sqrt{L^2-2p}}2,\qquad
   [a,b]=[\max\{p/w,p/r\},\min\{h,r\}].
   \]
   Omit the family if \(a>b\). On this interval define
   \[
   F(v)=w^2/4+(h-v)^2,\quad G(v)=h^2+(p/v-w/2)^2,\quad
   J(v)=w^2/4+v^2.
   \]
   Include
   \[
   C=\sqrt{\max_{v\in T}\min\{F(v),\max\{G(v),J(v)\}\}}.
   \]
   Start \(T\) with both interval endpoints and add \(h/2\) if it belongs to the interval. Put \(s=\max\{a,2p/w\}\). If \(s<b\), \(F(s)>G(s)\) and \(F(b)<G(b)\), also include the unique solution of \(F(v)=G(v)\) in \((s,b)\).

**Proof.** The three side pairs exhaust all cuts up to reflections. Allowing corners in more than one family causes no problem.

For bottom and top endpoints write their horizontal coordinates as \(m-t,m+t\), exchanging their order if needed so \(t\ge0\). The two areas are \(hm\) and \(h(w-m)\), by the trapezoid formula. The squared length is \(h^2+4t^2\). Matching each endpoint to the target on its own side gives
\[
D=|m-w/2|+t.
\]
The reversed pairing adds vertical travel. On a square, matching to the horizontal target costs at least \(h/2=w/2\), so it cannot do better. The area and length limits bound the two summands by \(w/2-A/h\) and \(\sqrt{L^2-h^2}/2\). The endpoints must also stay in the rectangle, giving \(D\le w/2\). Taking \(m=A/h\) and \(t=\min\{A/h,\sqrt{L^2-h^2}/2\}\) attains \(V\).

For a nonsquare cut from left to right, order the endpoint heights as \(y_1\le y_2\). Each endpoint is horizontally \(w/2\) from the vertical target. Pairing the lower one to the bottom minimizes the greater vertical travel, which is
\[
\max\{y_1,h-y_2\}\le h-A/w
\]
because their average lies in \([A/w,h-A/w]\). The horizontal cut at height \(A/w\) attains \(H\) as soon as the width fits the cap.

For adjacent sides reflect the cut to endpoints \((u,0),(0,v)\), where \(0<u\le w,\ 0<v\le h\). The corner triangle has area \(uv/2\le wh/2\). Hence \(uv\ge p\), and \(u^2+v^2\le L^2\) requires \(L^2\ge2p\).

For both squares and nonsquares use the expressions \(F(v)=w^2/4+(h-v)^2\) and \(J(v)=w^2/4+v^2\) on \(0<v\le h\). Consider the vertical target. Matching \((0,v)\) to the top gives squared cost \(F(v)\), since the other endpoint travels at most \(w/2\). Reversing the pairing gives squared distances \(K(u)=h^2+(u-w/2)^2\) and \(J(v)\).
Thus the best squared cost for this target is
\[
\min\{F(v),\max\{K(u),J(v)\}\}. \tag{1}
\]

For a square, the horizontal target gives the same calculation with \(u,v\) exchanged. Using just the first pairing for each target gives
\[
 D^2\le w^2/4+(h-\max\{u,v\})^2\le w^2/4+(h-\sqrt p)^2.
\]
Take \(u=v=\sqrt p\), which fits since \(p\le h^2\) and \(2p\le L^2\). Then \(K(u)-F(v)=h\sqrt p>0\), so neither reversed pairing improves the cost. This proves sharpness.

For a nonsquare, (1) equals \(D^2\). We can achieve the maximum with \(uv=p\). Indeed, if \(K(u)\ge J(v)\), reduce \(v\) to \(p/u\). The larger term \(K(u)\) stays fixed while \(F(v)\) can only increase. If \(K(u)<J(v)\), reduce \(u\) to \(p/v\). Now \(F(v)\) and \(J(v)\) stay fixed, so the inner maximum cannot decrease. In both cases length can only decrease.

With \(u=p/v\), the side restrictions become \(p/w\le v\le h\). The length condition is
\[
v^2+p^2/v^2\le L^2
\quad\Longleftrightarrow\quad
|v-p/v|\le\sqrt{L^2-2p}.
\]
Since \(v-p/v\) increases strictly on \(v>0\), solving the two endpoint equations gives \(p/r\le v\le r\). This yields precisely \([a,b]\) when nonempty.

Finally \(K(p/v)=G(v)\), and (1) is the larger of \(\min(F,J)\) and \(\min(F,G)\). The former increases up to \(h/2\) and decreases thereafter. For the latter, both functions decrease up to \(2p/w\) within the feasible interval. Beyond that point \(G\) increases while \(F\) decreases. Thus a maximum of \(\min(F,G)\) is found at an endpoint of \([a,b]\) or at the specified crossing. In particular, if \(s\) is interior and \(F(s)\le G(s)\), the minimum at \(s\) is no greater than at \(a\), and it decreases to the right. This also handles a tie at the turning point. Testing \(T\) therefore suffices, and the maximizing \(v\) together with \(u=p/v\) constructs the required cut. \(\square\)

### Examples and boundaries

On a \(20\) by \(8\) sheet with \(A=64\) and \(L=10\), the width exceeds the cap and a corner cut would require \(L^2\ge256\). Thus \(D\le10-8+3=5\). The segment from \((9,0)\) to \((15,8)\) has length \(10\), gives areas \(96\) and \(64\), and misses the two target endpoints by \(1\) and \(5\).

For a \(6\) by \(6\) square with \(A=8\) and \(L=6\), spanning opposite sides gives at most \(5/3\). Cutting from \((4,0)\) to \((0,4)\) instead gives the maximum \(\sqrt{13}\), even with the choice of either target.

On a \(10\) by \(4\) sheet with \(A=3/2,\ L=\sqrt{10}\), only corner cuts fit. At \(u=3,v=1\) the first pairing has squared cost \(34\), but reversing gives \(\max\{20,26\}=26\). For \(v\ge2\), \(F(v)\le29\). For \(v\le2\), we have \(3/2\le u\le\sqrt{10}\), so \(K(u)\le28.25\) and \(J(v)\le29\). The cut \(u=3/2,\ v=2\) gives squared cost \(29\) under both pairings, attaining the true maximum.

For exact halves, an adjacent-side triangle requires \(uv=wh\), so it can only be half the rectangle along a diagonal. For \(L\ge h\) the maximum simplifies to
\[
\begin{cases}
\sqrt{L^2-h^2}/2,& w>h,\quad L<w,\\
\sqrt{w^2+h^2}/2,& w>h,\quad L\ge w,\\
\min\{h,\sqrt{L^2-h^2}\}/2,&w=h.
\end{cases}
\]
For example, on a \(5\) by \(4\) sheet this rises from a limiting \(3/2\) just below \(L=5\) to \(\sqrt{41}/2\) at \(5\). The horizontal bisector becomes feasible there. On a square that bisector is itself optimal. Consequently a length ratio tending to one cannot by itself force a uniformly small endpoint error across nonsquares approaching a square. Take \(h=1,\ w=L=1+1/n\) and the horizontal bisector as \(n\) tends to infinity.

### Cost, scope and check

With side lengths known, constructing a central cut by symmetry and choosing a shortest cut both use constant storage and arithmetic. The latter requires only a side comparison and halving the longer dimension. The tolerance rule uses four scalar inputs, constant storage and no preprocessing. With exact real arithmetic it requires at most five square roots outside the crossing calculation, comparing the corner candidates before taking their square root. The additional calculation, if needed, is one isolated root of
\[
v^4-2hv^3+wpv-p^2=0,
\]
obtained by multiplying \(F-G\) by \(v^2\). For an approximation, bisect \([s,b]\) using the sign of \(F-G\). After \(n\) steps the midpoint yields an absolute error in the maximum distance of at most
\[
\max\{1,p/a^2\}(b-s)/2^{n+1}
\]
in exact arithmetic. Indeed the endpoint positions change by at most \(\max\{1,p/a^2\}\) times the change in \(v\). Each pairing cost obeys that same bound by the triangle inequality, and taking minima and maxima preserves it. This costs \(n\) sign evaluations and constant additional storage.

Establishing the limits on an actual cut requires measuring its length and areas or locating its endpoints on known sides and applying the formulas above. Measurement uncertainty, finite blade width and curved paths are outside the model.

Running \(\texttt{python3 revised.py}\) enumerated 9,845 chords with integer endpoints on rectangles of integer sides \(1\le h\le w\le10\). It computed areas from signed polygon sums and tried every target pairing. Each chord obeyed the bound at its own smaller area and length. The script also checked feasibility and actual paired distances for the returned corner witnesses. Ten selected grid maxima agreed with the rule, including a doubled version of the \(10\) by \(4\) example and an interior crossing at \(u=1,v=2\) on a \(17\) by \(5\) rectangle. The unscaled \(10\) by \(4\) calculation returned squared error \(29\). These finite tests use floating-point arithmetic and 60 bisection steps when needed. They cannot certify exact roots or establish sharpness over the continuum.

## Sources and contribution

- The closest result on straight cuts is A. Grüne, R. Klein, C. Miori and S. Segura Gomis, [*Chords halving the area of a planar convex set*, §2, pp. 207–208, definitions (3)–(5) and the observation after Figure 1 in Proposition 1](https://files.ele-math.com/articles/mia-10-17.pdf#page=3). Their directional uniqueness and minimum-width equality for centrally symmetric sets give Theorem 1 directly by comparing the two coordinate spans, including the equality directions for a square.
- Y. Altshuler and A. M. Bruckstein, [*On Short Cuts or Fencing in Rectangular Strips*, §2, Theorem 1, pp. 3–5 and §3, opening paragraph](https://arxiv.org/pdf/1011.5920#page=3), give the same half-area minimum in a larger class of boundaries.
- G. Chasapis, P. Nayar and T. Tkocz, [*Slicing ℓp-balls reloaded*, Theorem 21, p. 16](https://www.math.cmu.edu/users/ttkocz/mypapers/mathematics/khinchin-sec.pdf#page=16), give a quantitative bound in terms of the normal direction for central cube sections, including the square.

Beyond the minimum-width result, Theorem 2 reduces the sharp endpoint displacement under joint length and area tolerances to finitely many candidates with at most one isolated quartic root, and gives an attaining cut. The search identified no equivalent formula in these sources and does not establish priority.
