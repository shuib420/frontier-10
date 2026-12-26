# 000002 · Support of a least favorable distribution

[Survey index](../../README.md) · P06 · Research target

## What survived the first pass

Four drafts give a superlinear lower bound. The reviewed argument allows even half of the mixing mass to be covered by spheres with unrelated centers. A matching estimate for the optimizer is missing.

[Paper 02 · Gaussian shells](../../../../papers/02-shells/)

[PDF](../../../../papers/02-shells/main.pdf) · [TeX](../../../../papers/02-shells/main.tex) · [Follow-up review](../../reviews/P06.md) · [Second review](../../reviews/shells.md)

## Assigned question

Fix an integer d≥2. For R>0 and a probability distribution μ on the closed radius-R Euclidean ball about 0 in ℝᵈ, let X have law μ and let Z be independent with d independent standard normal coordinates. Define b(μ)=E‖X−E[X | X+Z]‖₂². Let μᵣ be the unique maximizer of b over those distributions, and let K_d(R) be the number of distinct radii ‖x‖₂ represented in its support. Determine the asymptotic order of K_d(R) as R tends to infinity for every fixed d, by proving matching upper and lower bounds up to constants depending only on d.

[Source](https://arxiv.org/pdf/2610.21726#page=20) · Barletta and Dytso, §V, last paragraph before Appendix A, growth-rate question. See also Theorem 6, (205), p. 18. Verified via https://borowiecki.dev/pdf/2610.21726#page=20.

Searched '"shell" "least favorable prior" vector bounded gaussian mean growth asymptotics Barletta Dytso December 2026'. https://hexagonmath.org/2612.02162v1 considers estimation of a single anisotropic linear functional. I found no matching rate for the vector problem.

## Frozen responses

Only the section for this question is reproduced from each session. These are raw, fallible model outputs. The original file includes the full packet and timing. No discovery credit follows from a self-assessment.

### A · Direct argument · partial

I get $R\sqrt{\log R}\lesssim_d K_d(R)\lesssim_d R^2$. Write $f=\mu_R*\phi$ for the output density, $m(y)=y+\nabla\log f(y)$ for the posterior mean (differentiate the Gaussian density). Orthogonality gives $b=d-I(f)$ with $I(f)=\int |\nabla f|^2/f$. A competitor with density proportional to $(1-|x|^2/R^2)_+^2$ has Fisher information $O_d(R^{-2})$ by scaling, which convolution can only decrease by conditional Jensen on its score. Thus $\|\nabla f\|_1=O_d(R^{-1})$ by Cauchy–Schwarz. Uniqueness gives rotational symmetry. The radial density $p(r)=|\mathbb S^{d-1}|r^{d-1}f(re_1)$ satisfies $\sup p\le\|\nabla f\|_1$ by integrating $-p'$ toward infinity and dropping the nonpositive term.

Take a Schwartz probability density $H$ with smooth Fourier transform supported in the unit ball (square a real bandlimited Schwartz function and normalize). Put $T=\sqrt{\log R}$ and $\widehat G(\xi)=\widehat H(\xi/T)e^{|\xi|^2/2}$ in angular frequencies. Then $\int G=1$ and $\int |xG(x)|dx\lesssim_d (1+T)^{O_d(1)}e^{T^2/2}$ by Fourier inversion with up to $d+2$ integrations by parts in a largest coordinate. Hence
$$
\|\mu_R*(T^d H(T\cdot))-f\|_1=\|f*G-f\|_1\le\|\nabla f\|_1\int |xG(x)|dx=o(1).
$$
Annuli of half-width $C/T$ around support radii thus carry at least half the output probability for fixed large $C$, proving the lower bound.

For the upper bound, $h(z)=\int\sum_j(ze_{1j}-m_j(y))^2\phi(y-ze_1)dy-b$ vanishes on support radii. Indeed mixing in a point mass at $re_1$ gives right derivative $h(r)$ by differentiating the integrated minimum quadratic loss (bounded by an integrable multiple of both densities since estimates stay bounded). Thus $h\le0$ on $[0,R]$ and averages to zero. This entire function has $h(3R)\ge4R^2-d$ and modulus $O(R^2 e^{32R^2})$ on $|z-3R|\le8R$ by Gaussian domination. Jensen's formula bounds zeros within $4R$ by $O(R^2)$. The orders remain separated.

[Unedited session](../../raw/focusA.md)

### B · Counterexample search · partial

I get $K_d(R)\gtrsim_d R\sqrt{\log R}$. Write $Y=X+Z$ with optimal law for $X$ and density $p$ for $Y$. Gaussian differentiation gives $\nabla\log p(Y)=-E[Z\mid Y]$, so $d-b=I(p)$, the Fisher information. Comparing with a scaled smooth prior proportional to a squared smooth bump in the unit ball gives $I(p)\le C/R^2$, since convolution averages the prior score conditionally and Jensen applies. Integration by parts gives $d^2\le E|Y|^2I(p)$, hence $P(|X|\ge2cR)\ge c'$ for small fixed $c>0$ and large $R$.

Choose smooth $0\le w\le1$ vanishing below $c$ and one above $2c$. Set $F_U(t)=E[w(|U|/R)e^{it|U|}]$. Integration by parts against $w(|y|/R)y/|y|$ yields $|tF_Y(t)|\le C/R$ by the divergence bound and Cauchy–Schwarz. Replacing the weight by its value at $X$ costs $O(1/R)$. Where that weight is nonzero,
$$0\le|X+Z|-|X|-Z\cdot X/|X|\le |Z|^2/(2|X|)$$
by convexity and square-root concavity. Thus $|F_Y-e^{-t^2/2}F_X|\le C(1+|t|)/R$.

For $T=\sqrt{(\log R)/2}$ this implies $\int_{-T}^T|F_X|^2\le C/R$. Use the trivial bound up to $1/R$, then integrate $C/(Rt)^2$ up to one and $Ce^{T^2}(1+T)^2/R^2$ thereafter. Inserting the triangular weight $(1-|t|/T)_+$ only decreases the integral. Its Fourier transform is nonnegative and equals $T$ at zero, so diagonal terms alone give at least $T(c')^2/K_d(R)$ by Cauchy–Schwarz, proving the bound.
For comparison $K_d(R)=O_d(R^2)$. The posterior mean estimator $m$ has risk at most $b$ everywhere on the ball. Indeed mix in a point mass of weight $h$. The new posterior means converge pointwise to $m$ by Gaussian positivity. The original-prior part of their risk is at least $(1-h)b$ after weighting, and optimality bounds total risk by $b$. Divide by $h$ and use bounded convergence on the added atom. Continuity then forces equality on the support. Uniqueness gives rotation invariance. The risk at $ze_1$ minus $b$ extends to an entire function by integrating $\sum_i(m_i(y)-z\delta_{i1})^2$ against the complex-shifted Gaussian and subtracting $b$. Its modulus is bounded by $(R+|z|)^2e^{(\Im z)^2/2}+d$ by Gaussian domination. At $3R$ it exceeds $4R^2-d-1$. Jensen's formula on disks centered there of radii $4R,8R$ bounds the zeros in the smaller by $O_d(R^2)$, counting all support radii. The gap remains.

[Unedited session](../../raw/focusB.md)

### C · Restriction · partial

I obtain $K_d(R)\gtrsim_d R\sqrt{\log R}$. Write $Y=X+Z$, density $p$, $J=\int|\nabla p|^2/p$. Differentiating the Gaussian kernel gives $\nabla\log p(Y)=-E[Z\mid Y]$, hence $b=d-J$ by orthogonal projection. The optimizer has $J=O_d(R^{-2})$. Indeed use as competitor a normalized squared smooth bump supported inside the unit ball dilated by $R$. Its Fisher information scales by $R^{-2}$ and convolution decreases it by conditional Jensen applied to the input score (differentiate the input density in convolution).

Put $T=|Y|$, $S=|X|$. Integration by parts with the radial unit field gives $(d-1)E[1/T]\le\sqrt J$. With the field $e^{it|y|}y/|y|$ it gives $|t\,E e^{itT}|\le2\sqrt J$. Boundary terms vanish by Gaussian tails and bounded density at zero with $d\ge2$. Also $E[1/(1+S)]\lesssim_d 1/R$ by restricting to $|Z|\le1$.

Given $X$, let $G$ be the projection of $Z$ on its direction, using a fixed direction at zero. Then $E[|T-S-G|\mid X]\lesssim_d(1+S)^{-1}$. For $S\le1$ use $2|Z|$. Otherwise concavity of square root gives $0\le T-S-G\le |Z|^2/(2S)$. Thus
$$
|E e^{itS}|\lesssim_d e^{t^2/2}(|t|^{-1}+|t|)/R.
$$
For $H=\sqrt{(\log R)/2}$, the squared modulus integrates over $[-H,H]$ to $O_d(1/R)$. Use the trivial bound up to $1/R$, then integrate to $1$, then bound the remainder by $O_d(H^3R^{-3/2})$. Weighting by $1-|t|/H$ gives at least $H\sum p_j^2\ge H/K_d(R)$ for finitely many radial masses $p_j$, since the triangular weight has nonnegative Fourier transform $H\operatorname{sinc}^2(Hs/2)$. With infinitely many radii the lower bound is immediate. A matching upper bound is missing.

[Unedited session](../../raw/focusC.md)

### D · Connection to prior work · partial

I obtain $R\sqrt{\log R}\lesssim_d K_d(R)\lesssim_d R^2$. Write $Y=X+Z$ with density $p$ and $m(y)=E[X\mid Y=y]$. Differentiation gives $m=y+\nabla\log p$, hence $b=d-I(p)$ by conditional orthogonality, where $I$ is Fisher information. A comparison prior with density a rescaled square of a smooth bump inside the unit ball has information $O_d(R^{-2})$, which convolution cannot increase by conditioning its score on the sum. Thus $\|\nabla p\|_1\le\sqrt{I(p)}\lesssim_d1/R$ at optimality.

By uniqueness $p$ is radial. The density $g(r)=|S^{d-1}|r^{d-1}p(re_1)$ of $|Y|$ vanishes at both endpoints. Its negative derivative part integrates to at most $\|\nabla p\|_1$, so $\|g'\|_1\lesssim_d1/R$ and $E[1/|Y|]\lesssim_d1/R$ by integrating the derivative formula. Hence $E[1/(1+|X|)]\lesssim_d1/R$ by conditioning on $|Z|\le1$. Given $X$, the excess of $|Y|$ over $|X|+Z_\parallel$ is nonnegative and has mean at most $\sqrt{|X|^2+d}-|X|$. Here $Z_\parallel$ is the component along $X$, using any direction at zero. Integration by parts therefore bounds the characteristic function of $|X|$ by
$$|\phi(t)|\lesssim_d e^{t^2/2}\left((R|t|)^{-1}+|t|/R\right).$$
For $T=\sqrt{(\log R)/2}$, squaring and integrating on $[1/R,1]$ and $[1,T]$, with the trivial bound near zero, gives $\int_{-T}^T|\phi|^2=O_d(1/R)$. Weighting by $1-|t|/T$ gives at least $T\sum w_i^2\ge T/K$ by the nonnegative squared-sinc transform, where $w_i$ are shell masses.

For the upper bound the risk $H(t)=E|m(te_1+Z)-te_1|^2-b$ is nonpositive on $[0,R]$ and zero on support radii by rotational invariance and first variation. Indeed mixing in mass $s$ at $te_1$ changes Bayes risk by $sH(t)+o(s)$ since refitting costs at most $4R^2s E_{te_1}[s\varphi_t/((1-s)p+s\varphi_t)]=o(s)$ by dominated convergence, with $\varphi_t$ the shifted Gaussian density. Continue the Gaussian kernel and polynomial square analytically. On $|t-3R|\le 8R$ the modulus is $O_d((1+R^2)e^{32R^2})$ while $H(3R)\ge4R^2-d$. Jensen's formula bounds zeros within $4R$ by $O_d(R^2)$. Matching these bounds remains open here.

[Unedited session](../../raw/focusD.md)
