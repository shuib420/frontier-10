# 000022 · Monochromatic lines in the plane

[Study index](../../scale/README.md) · C01 · Historical control

## What survived the first pass

All four authors give cubic constructions. The [finite check](../../scale/checks/witnesses.py) confirms the modular conditions in A and B. These are historical counterexamples.

[Review of the historical controls](../../scale/reviews/controls.md)

## Assigned question

Is there an integer N such that every finite set of at least N distinct points in the real plane, with no four collinear and each point given one of three colors, determines a monochromatic line? A line qualifies if it contains at least two points of the set and all points of the set on it have the same color.

[Source](https://arxiv.org/pdf/0912.1150#page=7) · Pór and Wood, On Visibility and Blockers (2009 preprint), §8, Conjecture 10, k = 3 and ℓ = 4.

No. Gruslys, A counterexample to a geometric Hales-Jewett type conjecture (2014), Theorem 3, p. 2, gives examples for every n ≥ 2. https://arxiv.org/pdf/1409.0362#page=2

## Frozen responses

Only the section for this question is reproduced from each session. These are raw, fallible model outputs. The original file includes the full packet and timing. No discovery credit follows from a self-assessment.

### A · Direct argument · full

No. Use the usual circle-group construction on a real singular cubic, with parameters shifted off all color boundaries. For any multiple $n$ of three, take
$$
T=\{(j+1/3)/n:j=0,\ldots,n-1\},\quad
t_x=\tan(\pi(x+1/6)),\quad
P_x=(1+t_x^2,t_x(1+t_x^2)).
$$
No $x$ is a third-integer, so all tangents are finite. The slope from the origin recovers $t_x$, and these are distinct. Color by $\lfloor 3x\rfloor$. A line gives a nonzero polynomial of degree at most three in $t_x$, so four points cannot be collinear.

For three distinct parameters the collinearity determinant with columns $1,1+t^2,t+t^3$ equals the Vandermonde determinant times $t_x t_y+t_y t_z+t_z t_x-1$ by expansion. The cosine addition formula therefore gives collinearity exactly when $x+y+z$ is integral. Given two distinct points of one color, choose $z=-x-y\pmod 1$. This belongs to $T$ since $-2/3\equiv 1/3\pmod 1$ in numerator units. It cannot belong to the same open third of the unit interval, because three numbers in that third have sum strictly between consecutive integers. Thus it is distinct from both and supplies a third point of another color. Every candidate monochromatic line is excluded.

[Unedited session](../../scale/raw/focusA.md)

### B · Counterexample search · full

No. Take any positive multiple $n$ of three. For $j=0,\ldots,n-1$ put
$$\theta_j=\pi/6+\pi(j-1/3)/n,\qquad t_j=\tan\theta_j,\qquad P_j=(1+t_j^2,t_j+t_j^3).$$
Color $P_j$ by $j\bmod 3$. A pole would require $j\equiv(n+1)/3\pmod n$, impossible. The parameters are distinct modulo the period of tangent, and the ratio of the second coordinate to the first recovers $t_j$.

A vertical line meets this curve at most twice. A nonvertical line $y=mx+b$ cuts out
$$t^3-mt^2+t-m-b=0,$$
so no four are collinear. Three distinct parameters are collinear precisely when their pairwise product sum is one. Necessity follows by Viète, and sufficiency by choosing $m$ as their sum and $b$ as their product minus $m$. Expanding the cosine of the angle sum and dividing by the three nonzero cosines shows this condition is equivalent to
$$i+j+k\equiv1\pmod n.$$

For a same-color pair $i,j$ take the unique $k\equiv1-i-j\pmod n$. It has color $1+i\bmod 3$, hence is distinct from both. Thus every line through a same-color pair contains a third point of another color. This uses the familiar trigonometric group law on an acnodal cubic from ordinary-line constructions, derived here explicitly.

[Unedited session](../../scale/raw/focusB.md)

### C · Restriction · full

No. For any positive multiple $n$ of three take
$$
D=\{(i+1/3)/n:0\le i<n,\ i\in\mathbb Z\}.
$$
Color $s\in D$ by $\lfloor 3s\rfloor$. No element lies at a third boundary. Put $t_s=\tan(\pi(s+1/6))$ and take the point $(1+t_s^2,t_s(1+t_s^2))$. These parameters are finite and distinct, and $t_s$ is recovered as the ratio of the second coordinate to the first.

A line restricts to a nonzero polynomial $b t^3+a t^2+b t+a+c$ and so meets at most three points. For three distinct parameters the collinearity condition is exactly $t_1t_2+t_2t_3+t_3t_1=1$, by comparing the linear and cubic coefficients of the monic polynomial with those roots (the quadratic and constant terms are free). Expanding the cosine of the sum of the three angles gives the equivalent condition $s_1+s_2+s_3\in\mathbb Z$.

Given distinct same-color $s_1,s_2$, take $s_3=-s_1-s_2\pmod1$ in $[0,1)$. It belongs to $D$ since $-2/3\equiv1/3\pmod1$. Three numbers inside the same open third have sum strictly between consecutive integers, so $s_3$ has another color and is distinct. This supplies the required third point on every candidate line. The construction uses the familiar cubic group law, verified here directly.

[Unedited session](../../scale/raw/focusC.md)

### D · Connection to prior work · full

No. The usual group law construction on an isolated-node real cubic gives a counterexample, with a shift in the parameters that matters for the coloring.

Let $m$ be any positive multiple of three. For $0\le i<m$ take
$$
\theta_i=\frac{(i+1/3)\pi}{m},\qquad t_i=\cot\theta_i,\qquad
P_i=(1+t_i^2,t_i(1+t_i^2)).
$$
Color by $i\bmod 3$. The points are distinct since $y/x=t_i$. A line $Ax+By+C=0$ gives the nonzero polynomial $Bt^3+At^2+Bt+A+C$, so it contains at most three points. Three distinct parameters lie on a line precisely when the sum of their pairwise products is one. Necessity follows from the cubic coefficients, and conversely a monic cubic with coefficient of $t$ equal to one has the displayed form. Dividing the sine addition formula for three angles by the product of their sines shows this criterion is equivalent to
$$ i+j+k\equiv-1\pmod m. $$

For a pair $i,j$ of the same color, the prescribed third index $k$ exists uniquely modulo $m$ and has residue $-1-2i\equiv i-1\pmod 3$. In particular it is distinct from both and has another color. Every possible monochromatic pair therefore lies on a line containing another color. Arbitrarily large $m$ are available.

[Unedited session](../../scale/raw/focusD.md)
