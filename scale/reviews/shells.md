# Gaussian shells · independent model review

**Verdict.** I found no material gap in the manuscript's lower bound or in the additional sharpness example in P06. The example settles the order of the universal information bound. The example leaves open a matching upper bound for the optimal prior's shell count. This is a mathematical review by a model, with no formal certification or claim of priority.

## Lower bound

The score identity uses only integrability of the Gaussian noise. The prior may have infinite moments. In polar coordinates about any center, the Jacobian contributes a nonpositive term to the negative radial derivative. Integrating to a sequence along which the radial density tends to zero avoids imposing a tail condition. The estimate covers dimension one, radius zero, overlaps and arbitrary angular laws.

The cutoff is valid because the inverse transform of a real even bump is real. Squaring gives a nonnegative kernel. The derivative estimates cost at most $T^d(1+T)^{d+2}$ before the exponential. After integration by parts the first absolute moment has an integrable $O(r^{-2})$ radial tail. The signed kernel has integral one, so the translation estimate applies. With $T^2=\log(1/\epsilon)$ the error is bounded by a polynomial in $T$ times $\sqrt{\epsilon}$. The tube union therefore retains at least $(1/2)(3/4)-1/8=1/4$ of the output mass. The two cases for $\epsilon$ cover every $K\ge1$.

For the maximizer, orthogonality gives the risk $d-I(f)$ and the squared bump gives $\epsilon\le C_d/R$. Hence $T^2\ge\log(R/C_d)$ for large $R$. The covering conclusion needs no symmetry. Counting occupied radii uses the support of the radius law. Its known finiteness is recalled in [Barletta and Dytso, p. 17, before (196)](https://borowiecki.dev/pdf/2610.21726#page=17). Their [Theorem 6, (205)–(207)](https://borowiecki.dev/pdf/2610.21726#page=18) gives the linear vector comparison.

## Sharpness in P06

The square-root weights retain their Lipschitz bound across both endpoints after extension by zero. The covariance identity follows by differentiating $g/P$. The uniform fourth moment and Cauchy–Schwarz bound the central integral by $O((Kh)^{-2})$. The squared periodic score is $O(h^{-2}K^{-4\pi^2})$, and the exterior Gaussian second moment is at most $3/(Kh)^2$ by the fourth moment.

For the spherical lift, condition on direction before bounding the parallel score. At fixed radius $s$, the spherical gradient of $\phi_d(y-su)$ is $-s(I-uu^\top)\nabla_y\phi_d(y-su)$. Integration by parts therefore gives the stated negative sign. In dimension one the tangential projection vanishes. Since $S>Kh$, the tangential contribution costs at most $(d-1)^2/(Kh)^2$ before combining the components. This proves the matching $O_d(\log K/K^2)$ information bound using exactly $K$ positive radii.
