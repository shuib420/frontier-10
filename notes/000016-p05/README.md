# 000016 · Total variation under centered averaging

[Study index](../../scale/README.md) · P05 · Research target

## What survived the first pass

The monotone and single-peak restrictions remove oscillations that the full variation inequality must handle.

## Assigned question

For g:ℝ→ℝ let V(g) be the supremum of ∑ᵢ₌₁ᵐ |g(xᵢ)−g(xᵢ₋₁)| over all finite strictly increasing lists x₀,…,xₘ. Suppose V(f)<∞ and write a₊ and a₋ for the respective limits of f at +∞ and −∞. Set M f(x)=sup_{r>0} (1/(2r))∫_{x−r}^{x+r}|f(y)|dy. Must V(M f)≤V(f)−(1/2)·abs(|a₊|−|a₋|) hold for every such f?

[Source](https://arxiv.org/pdf/2407.06734#page=2) · Hagelstein, Kosz and Stempak, §1, Conjecture Δ, inequality (1.1).

Searched '"variation" "centered maximal" 2026 sharp conjecture solution BV real line discrete'. https://arxiv.org/abs/2610.18544 treats characteristic functions in dimension one. I found no proof of the full inequality with the endpoint term.

## Frozen responses

Only the section for this question is reproduced from each session. These are raw, fallible model outputs. The original file includes the full packet and timing. No discovery credit follows from a self-assessment.

### A · Direct argument · partial

Equality holds for nonnegative monotone functions. For nondecreasing $f$, every fixed-radius average is nondecreasing by translation, so the supremum is too. The limit at positive infinity is $a_+$ by fixed-radius comparison and the global upper bound. At negative infinity, half the interval has average at most $f(x)$ and half at most $a_+$, giving limsup at most $(a_-+a_+)/2$. For each fixed center, averages as the radius tends to infinity converge to that midpoint by Cesàro convergence on each half. This proves the matching lower bound and the claimed equality. Reflection handles nonincreasing functions. Thus the coefficient cannot increase.

More generally, for $g=|f|$ those same infinite-radius averages give $Mg\ge (|a_-|+|a_+|)/2$. Its end limits are exactly the larger of that midpoint and the corresponding end value. Indeed for any sequence of centers tending to the right, approximate the supremum to vanishing error. Along a subsequence the radii are bounded, giving the right limit of $g$, or tend to infinity. In the latter case any fixed compact transition interval has negligible relative length and at most half the interval lies to the left of it. This gives the asserted upper bound, and fixed radii and infinite radii supply the lower bound. The missing step is control of interior oscillations, the sharp centered maximal variation problem associated with Kurka's nonsharp bound.

[Unedited session](../../scale/raw/focusA.md)

### B · Counterexample search · partial

For continuous nonnegative $f$ increasing weakly to a peak at $p$ and decreasing weakly thereafter the proposed inequality is an equality. More generally the same holds if $|f|$ has this shape and is continuous and $V(f)=V(|f|)$.

Write $g=|f|$. For $x<y\le p$ consider an average at $x$ of radius $r$. If $r\le y-x$ it is at most $g(y)\le Mf(y)$ by continuity. Otherwise shrink the interval from the left by $2(y-x)$, leaving its right endpoint fixed. The resulting interval is centered at $y$ and all removed values are at most $g(y)$. Hence the original average is bounded by $Mf(y)$. Reflection handles the other side, so the maximal function has the same monotonicity and peak height.

Write $L,R$ for the end limits of $g$. For any bounded function with these limits, its difference from the corresponding step function has centered maximal function vanishing at either infinity. Indeed outside a fixed compact interval the error is arbitrarily small, while averages reaching the compact interval have radius tending uniformly to infinity. Taking differences of suprema thus gives end limits $\max(L,(L+R)/2)$ and $\max(R,(L+R)/2)$ for $Mf$, by direct step-function averaging. Their sum exceeds $L+R$ by $|L-R|/2$. Subtraction from twice the common peak proves equality. This verifies sharpness. I recall Kurka’s bounded variation estimate with a larger constant. Multiple peaks invalidate the removed-interval comparison and are unresolved here.

[Unedited session](../../scale/raw/focusB.md)

### C · Restriction · partial

The estimate holds whenever $g=|f|$ is nondecreasing up to some point $p$ and nonincreasing thereafter. Write $L=g(-\infty), U=g(+\infty)$ and $H=\sup g$.

First $Mg$ has the same monotonicity. For $x<y<p$, every centered interval at $x$ with right endpoint at most $y$ has mean at most $g(y-)\le Mg(y)$ by taking small symmetric intervals. If the endpoint exceeds $y$, trim the left end to center at $y$. The part removed lies to the left of $y$ and has mean at most $g(y-)$. Thus the original mean is bounded by $Mg(y)$. At $y=p$ one must handle a possible jump.

Reflection proves monotonicity on the other open half-line. The value $Mg(p)$ is at most either one-sided limit of $Mg$, since each fixed-radius average is continuous. Conversely, for $x<p$ the trimming argument gives $Mg(x)\le\max\{g(p-),Mg(p)\}$, and similarly on the right. Since $Mg(p)\ge(g(p-)+g(p+))/2$, at least one of the two limits equals $Mg(p)$. Hence there is no extra dip.

The limits of $Mg$ are $L'=\max(L,(L+U)/2)$ and $U'=\max(U,(L+U)/2)$. Indeed small and arbitrarily large radii give the lower bounds. For centers tending left, intervals staying left of a fixed large central compact interval have means within $\epsilon$ of $L$. Those reaching it have radii tending to infinity, negligible compact contribution, and at most half their length in the right tail. Reflect for the other end. Consequently
$$
V(Mg)\le 2H-L'-U'\le V(f)-|L-U|/2.
$$
Here $V(f)\ge V(g)\ge2H-L-U$. Multiple peaks remain open in this argument.

[Unedited session](../../scale/raw/focusC.md)

### D · Connection to prior work · partial

The inequality holds when $g=|f|$ is nondecreasing up to a point $p$ and nonincreasing thereafter. Write $A=g(-\infty)$ and $B=g(+\infty)$. For $x<y<p$, take an interval centered at $x$ with average $h$. If $h\le g(y)$ then $Mg(y)\ge h$ by monotonicity near $y$, except possibly at a jump. At a jump one can instead use the left limit $g(y-)$ in this entire argument, since $Mg(y)\ge g(y-)$. Explicitly, if $h>g(y-)$, its right endpoint must exceed $y$. Keep that endpoint and move the center to $y$. The removed initial segment ends to the left of $y$ and has values at most $g(y-)$, so the average increases. Thus $Mg$ is nondecreasing on $(-\infty,p)$ and symmetrically nonincreasing on $(p,\infty)$.

A possible dip at $p$ requires care. Put $L=g(p-), U=g(p+)$. Every left-centered average is at most $\max(L,(L+U)/2)$ since at most half its length lies to the right, and similarly on the right. Moreover $Mg(p)=(L+U)/2$ by shrinking intervals. Continuity of each fixed-radius average implies both one-sided limits dominate $Mg(p)$, so the smaller-side limit equals it. Hence there is no dip. At either infinity $Mg$ dominates the corresponding tail limit and also $(A+B)/2$ by expanding radii. Therefore
$$V(Mg)\le2\sup g-A-B-|A-B|/2=V(g)-|A-B|/2,$$
which suffices by contraction under absolute values. The centered maximal variation problem for several peaks is left open.

[Unedited session](../../scale/raw/focusD.md)
