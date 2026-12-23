# Independent review of the Gaussian shell bound

**Verdict.** I found no mathematical gap in the version of `papers/shells/main.tex` read at the start of this review. The sharpness result concerns freely chosen radii. The growth rate for an exact least favorable prior remains undetermined.

## Correctness

- **Tube bound.** The radial Jacobian contributes a nonpositive term to $-p'$. Integrating to a sequence along which $p$ vanishes gives $p(u)\le\epsilon$ uniformly in the center. The origin has zero output mass. This covers dimension one and zero radius.
- **Deconvolution.** The nonnegative kernel comes from squaring a real Schwartz function. The inverse multiplier can change sign. Its integral is one, and $d+2$ integrations by parts leave a first absolute moment bounded by a constant times $(1+T)^{2d+2}e^{T^2/2}$ since the radial tail integrates $r^{-2}$. Translation in $L^1$ therefore costs $o(1)$ at the chosen cutoff. The mass calculation gives $3/8-1/8=1/4$ even with intersecting tubes.
- **Optimizer.** Conditioning on the output identifies the residual variance of the signal with that of the noise. The squared bump has information $O_d(R^{-2})$ even at zeros, where its gradient vanishes. Convolution decreases information. Thus $\epsilon\le C_d/R$ suffices.
- **Sharpness.** The covariance identity has the correct sign. Factoring the weight difference and applying the uniform fourth moment bound gives cost $O(P/(K^3h^2))$ per unit length. Integrating over length $6Kh$ gives the claimed order. The transverse identity follows from $\Delta_S u_i=-(d-1)u_i$. The two projected terms need only the factor-two inequality after averaging.

**Independent check.** Run `python3 replication/reviews/shells.py`. In three dimensions I integrated $(q'-2q/r)^2/q$ using the exact radial density $q(r)=\sum_s p_s(r/s)[\phi_1(r-s)-\phi_1(r+s)]$. At $K=3,8,32,128,512,2048$, scaled information $K^2 I/\log K$ ranged from 6.66 to 47.68. Halving the mesh changed results by less than $10^{-12}$. This is a floating-point diagnostic with Gaussian tails truncated at eleven standard deviations.

## Priority and revision

[Barletta and Dytso](https://xsci.com/preprint/doi/10.66977/xsci.2610.001x.pdf), Theorems 5–6 and (207), confirm the scalar precedent and the linear vector comparison. [Dytso et al.](https://www.princeton.edu/~adytso/papers/LFDforMMSE.pdf), Proposition 4, states finite radial support. Credit the spacing proposal to [XSci, v1, “XSci (AI review)”](https://xsci.com/preprint/doi/10.66977/xsci.2610.001x), Major Concerns item 1. The draft's ordinal “Second review” is misleading. Targeted web and arXiv searches found no earlier matching vector bound. [The stronger scalar channel result](https://arxiv.org/abs/2612.01667) optimizes mutual information. These searches cannot establish priority.

**Optional strengthening.** Fix $T=\max(1,\sqrt{\log(1+K)})$. For mass $\alpha$ on the union, the same proof gives $3\alpha/4\le 2KM_d\epsilon/T+C_d\epsilon(1+T)^{m_d}e^{T^2/2}\le C'_d K\epsilon/T$. This gives a quantitative bound for every mass fraction.

AI mathematical review, without formal verification. UTC from `date -u`, 2026-12-23 19:15:47 to 2026-12-23 19:18:24.
