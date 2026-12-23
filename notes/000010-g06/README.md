# 000010 · Illuminating a convex body in four dimensions

[Study index](../../scale/README.md) · G06 · Research target

## What survived the first pass

Containment in two suitably positioned convex bodies gives a useful sufficient condition. Arbitrary four-dimensional bodies remain outside the proof.

## Assigned question

Let K be any compact convex subset of Euclidean R⁴ with nonempty interior. Must there be a set D of at most 16 unit vectors such that for every boundary point x of K, some v in D and some real t > 0 satisfy x+tv in the interior of K?

[Source](https://arxiv.org/pdf/2510.25968#page=1) · Arman, Kaire and Prymak, §1, p. 1, definition of illumination and the H(n) = 2ⁿ conjecture with n = 4. Only the upper bound is requested.

Searched “2026 December illumination conjecture 4 dimensions convex bodies Hadwiger 16 proof 4D”. https://arxiv.org/abs/2611.32334 concerns dimension three. https://hexagonmath.org/pdf/2612.01867v1#page=1 claims 30 directions under central symmetry in dimension four. No general four-dimensional proof or counterexample located.

## Frozen responses

Only the section for this question is reproduced from each session. These are raw, fallible model outputs. The original file includes the full packet and timing. No discovery credit follows from a self-assessment.

### A · Direct argument · partial

The bound holds whenever, after an invertible affine transformation,
$$[-1,1]^4\subset K\subset[-R,R]^4,\qquad R<2.$$
Indeed take all sign vectors divided by two, which are unit vectors. Fix $R-1<s<1$. For any $x\in K$ choose the sign in each coordinate opposite to that coordinate, choosing either at zero. Moving by $2s$ times this unit vector puts every coordinate in absolute value at most $\max(s,R-s)<1$. Affine transformations preserve illumination by transforming directions linearly and renormalizing. This class includes nonsmooth perturbations of parallelotopes. The constant 16 is necessary for the cube, since the directions entering at different vertices belong to disjoint open orthants.

For another class, if $B_2^4\subset K\subset R B_2^4$ with $R<2/\sqrt3$, the eight signed coordinate directions suffice. Cancel the largest coordinate in absolute value. The remaining norm is at most $\sqrt3 R/2<1$, and the canceled coordinate is nonzero at every boundary point. Neither containment assumption is automatic. In particular a simplex has asymmetry exceeding that of these sandwiches. Indeed in barycentric coordinates about any interior center one coordinate of the center is at most $1/5$. Reflecting the associated vertex through that center and scaling its displacement by $1/2$ already gives a negative coordinate, impossible under either symmetric sandwich with ratio below two. I recall this general problem as Hadwiger's illumination conjecture.

[Unedited session](../../scale/raw/w1A.md)

### B · Counterexample search · partial

For the Hadwiger illumination problem, parallelotopes force the exact proposed bound. An invertible affine change preserves illumination by transforming each direction by its linear part and normalizing. At a cube vertex $s\in\{-1,1\}^4$ the illuminating vectors must satisfy $s_i v_i<0$ for every coordinate. These sixteen requirements are pairwise disjoint. The sixteen normalized sign vectors suffice, by choosing opposite signs at all saturated coordinates of any boundary point.

This extends to $K=K_1\times K_2$ for planar convex bodies each with a unique outer unit normal at each boundary point. For either factor take the three unit directions spaced by $120^\circ$. For each boundary normal one direction has negative inner product with it. This implies illumination. Otherwise there would be arbitrarily small positive steps staying outside the interior. Separating their endpoints from the interior with unit normals and passing to a convergent subsequence yields a supporting normal at the starting point with nonnegative inner product, violating uniqueness. Interior starting points allow any direction. Pair the directions independently and normalize in four dimensions. Both factors admit simultaneous sufficiently small positive steps by convexity, so nine suffice.

The cube directions themselves fail even on the sign-symmetric cross-polytope at a coordinate vertex, where three outward increments dominate one inward decrement. I have no general bound of sixteen for arbitrary nonsmooth bodies.

[Unedited session](../../scale/raw/w1B.md)

### C · Restriction · partial

I recall Hadwiger's illumination conjecture. The bound holds under a quantitative rounding hypothesis, including nonsmooth bodies. After an invertible affine change suppose $B_2^4\subset K\subset rB_2^4$ with $r<(1-\cos^2(\pi/8)/2)^{-1/2}$. In each of two orthogonal coordinate planes take eight equally spaced unit directions. For any $x\in\partial K$, one planar projection of $-x$ has norm at least $\|x\|/\sqrt2$. Choose its nearest direction $v$ in angle. Then $t=-x\cdot v\ge\|x\|\cos(\pi/8)/\sqrt2>0$ and
$$
\|x+tv\|^2=\|x\|^2-t^2<1.
$$
The interior ball suffices. Pulling back directions and normalizing preserves illumination.

Separately all bodies with unique supporting hyperplane everywhere need only five directions, the coordinate axes and the normalized negative all-ones vector. For each unit outward normal some direction has negative dot product. If points arbitrarily close along that ray were outside the interior, separating unit normals there would have a subsequential limit supporting at the original point with nonnegative dot product, contradicting uniqueness.

The cube needs 16 since distinct vertices require different open orthants, and all 16 diagonal directions suffice. Neither the rounding condition nor smoothness is automatic, so the general bound remains open here.

[Unedited session](../../scale/raw/w1C.md)

### D · Connection to prior work · partial

The Boltyanski–Hadwiger illumination problem is equivalent here to covering $K$ by at most 16 translates of $\lambda K$ for some common $0<\lambda<1$. Translate so $0\in\operatorname{int}K$. Given illuminating directions, each boundary point has a neighborhood admitting the same direction and positive step, by openness. Use a finite subcover and take the smallest such step $s$. By convexity any shorter positive step works on the covered points of $K$. For the remaining compact interior set shrink $s$ further if needed, using any one direction. Thus $K\subset\bigcup_v(\operatorname{int}K-sv)$. Since $\operatorname{int}K=\bigcup_{0<\lambda<1}\lambda K$ with interiors also exhausting it, compactness gives the asserted common factor. Conversely each translate $z+\lambda K$ moves its covered boundary points into the interior by $-z$, necessarily nonzero for such points.

In particular a product of smooth convex bodies of dimensions $d_i$ summing to four has a solution with $\prod_i(d_i+1)\le16$ directions. In each factor choose the unit vertices of a centered regular simplex. Every outer unit normal has negative dot product with one vertex since their sum vanishes and they span. At a smooth boundary point this suffices for illumination. Otherwise separating the failed points along steps tending to zero and taking a convergent subsequence of unit separating normals gives a supporting normal there with nonnegative dot product, contradicting uniqueness. Choose components independently and normalize the concatenation, using small enough common steps. Interior components impose no restriction. The four-interval product needs all 16 by the distinct open sign orthants at the corners. General nonsmooth bodies need a common inward direction for every normal at each point, which the smooth argument does not provide.

[Unedited session](../../scale/raw/w1D.md)
