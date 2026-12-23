The answer is affirmative by a known theorem. The self-contained argument here is partial. Write the absolute coefficients in decreasing order as \(a\ge b\ge\cdots\), padding with zeros if necessary, and let \(S\) be their random signed sum. Changing deterministic signs preserves its law. I prove \(\Pr(|S|\le1)\ge1/2\) in either of the following regimes.

* \(a+b\le1\) and \(a\ge(1+\sqrt2)/(3+\sqrt2)\).
* \(a\le 1/250\).

The first proof also gives a general concentration comparison for sums with bounded steps.

### A counting inequality

For any signed sum \(X\) with independent fair signs and absolute coefficients at most one, put \(p=\Pr(|X|\le1)\). For every real \(c\),
\[
\Pr(c<X\le c+1)\le p.
\]
To prove this, use absolute coefficients. Whenever two coefficients \(d,e\) are below \(1/2\), condition on the product of their signs. Their contribution becomes a single fair sign times either \(d+e\) or \(|d-e|\), still at most one and independent of the remaining signs. The inequality for both conditional laws implies it for their mixture. Iteration reduces the problem to at most one coefficient below \(1/2\). Fix its sign if present, giving an offset \(h\) with \(|h|\le1/2\).

Partition the sign configurations into chains of increasing sums with consecutive gaps in \([1,2]\) and endpoint midpoint in \([-1/2,1/2]\). Start with the singleton \(h\). When adjoining a coefficient \(d\in[1/2,1]\), a chain \(x_1,\ldots,x_l\) gives two translated lists \(x_i\pm d\). One option is to append \(x_l+d\) to the minus list, keeping the remaining plus list as another chain. The other option prepends \(x_1-d\) to the plus list, keeping the rest of the minus list. The longer chain retains midpoint \(m\) and the new gap is \(2d\). For \(l>1\) the shorter chain has respective midpoint
\[
m+d-(x_l-x_{l-1})/2,\qquad m-d+(x_2-x_1)/2.
\]
To control the signs of both corrections, insert coefficients in decreasing order. Then every previous gap is at least \(2d\), so the first correction lies in \([-1/2,0]\) and the second in \([0,1/2]\). Choose the first for nonnegative \(m\), the second otherwise. For a singleton discard the empty list.

Each chain hits \([-1,1]\) since its endpoints straddle its midpoint and no gap exceeds two. At most one entry lies in a half-open interval of length one. Counting equiprobable configurations and averaging proves the inequality.

### Conditioning on the largest sign

The case \(a=1\) gives equality in the absolute bound with probability one. Otherwise let \(X\) be the remaining sum divided by \(1-a\), with variance \(V=(1+a)/(1-a)\). Under the first regime its coefficients are at most one and \(V\ge2+\sqrt2\). Put \(q=\Pr(|X|>V)\). By symmetry the desired probability is \((1+p-q)/2\), so it suffices to show \(p\ge q\).

For any positive integer \(j\le V\), compare \(X^2\) to the baseline \(j^2\). On the far tail the gain is at least \(V^2-j^2\). The central loss is at most \(j^2p\) in expectation, and on each band \(k<|X|\le k+1\), \(1\le k<j\), the expected loss is at most \(2p(j^2-k^2)\) by symmetry and the counting inequality. Hence if \(q>p\) and \(j<V\),
\[
V>j^2+(V^2-D_j)p,\qquad
D_j=2j^2+2\sum_{k=1}^{j-1}(j^2-k^2)=(4j^3+3j^2-j)/3.
\]
Interpolate the two bounds for \(j=m,m+1\), where \(m=\lfloor\sqrt V\rfloor\), with weights making the mean of \(j^2\) equal to \(V\). Both indices are strictly below \(V\). The corresponding mean of \(D_j\) is
\(D_m+2(m+1)(V-m^2)\). This is at most \(V^2\). For \(m=1\) the difference is \(V^2-4V+2\), for \(m=2\) it is \((V-3)^2+1\), and for \(m\ge3\) it starts nonnegative at \(m^2\) since \(m^4\ge D_m\), then increases. Thus the interpolated strict inequality gives \(V>V\), impossible.

### Small coefficients

Let \(f(x)=\Pr(|x+U|\le3/4)\), where \(U\) is the sum of four independent uniforms on \([-1/16,1/16]\). Then \(f\le 1_{[-1,1]}\). Each uniform averaging operator replaces one derivative by a difference divided by \(1/8\), by the fundamental theorem of calculus. Thus \(f\) is three times continuously differentiable with piecewise linear third derivative, since the once-averaged indicator is continuous and piecewise linear. Off the finitely many breakpoints its fourth derivative is
\[
8^4\sum_{k=0}^4 (-1)^k {4\choose k}1_{[-3/4,3/4]}(x+(4-2k)/16).
\]
The five arguments span only \(1/2\), so the nonzero indicator entries form a prefix or suffix, possibly empty or full. Partial sums of \((1,-4,6,-4,1)\) have absolute value at most three in either direction. Thus the third derivative has Lipschitz constant \(3\cdot8^4\). Integrating the Lipschitz bound gives Taylor error at most \(3\cdot8^4|t|^4/24\) through degree three for increment \(t\).

Replace signs one at a time by independent standard normals. Conditional on the other terms the first three moments agree and the fourth moments are one and three respectively. The resulting standard normal \(G\) therefore satisfies
\[
|Ef(S)-Ef(G)|\le3\cdot8^4\sum_i a_i^4/6\le 8^4/(2\cdot250^2).
\]
Integrating the normal density using \(e^{-t^2/2}\ge1-t^2/2\) and \(EU^2=1/192\) gives
\[
Ef(G)\ge0.79(3/4-(3/4)^3/6-(3/4)/384).
\]
Subtracting \(8^4/(2\cdot250^2)\) still gives more than one half.

### Examples and limits

For coefficients \((3,2,2,2,1,1,1,1)/5\) the squared numerators sum to 25 and \(V=4\). Here \(a+b=1\). The check counts 194 of the 256 sign choices in the closed interval, giving \(97/128\). For two equal nonzero coefficients the sum vanishes half the time and otherwise has magnitude \(\sqrt2\), showing sharpness. That example violates the step condition. The argument lacks a general comparison for steps exceeding one after scaling and leaves intermediate largest coefficients untreated.

The limitation of the counting argument alone can be seen even at \(V=3\). Consider a symmetric law with absolute values \(0,1.01,2.01,r\) of respective probabilities \(0.24,0.48,0.03,0.25\), where
\[
r^2=4(3-0.48(1.01)^2-0.03(2.01)^2)=9.556596.
\]
This has variance three and \(r>3.01\). Distinct atoms are at least one apart, each of mass at most \(0.24\), so the full half-open interval comparison holds. Yet \(q=0.25>0.24=p\). This law cannot be a finite fair signed sum since its atom masses are not all dyadic. It shows why a further property of signed sums would be required to handle that variance by this approach.
