The proposed value is
\[
L=\log_2 Z,\qquad Z=2^{h_n}+(r-1)2^{h_{n-1}},\qquad
h_m=H(B_m).
\]
I obtain the sharp upper bound \(H(\sum_i X_i)\le L\) under either of two hypotheses.

1. Some \(n-1\) laws are symmetric about centers whose average is \(r/2\). In particular they may all be symmetric about \(r/2\).
2. At least \(n-2\) individual laws are supported on \(\{0,r\}\), with arbitrary endpoint probabilities.

In each family equality requires exactly the proposed configuration up to permutation. It is also a strict local maximum in the full product of probability simplices. My argument leaves the general global question open.

### The reference law

Use bits throughout. Put \(p_m(j)=2^{-m}\binom mj\) for \(0\le j\le m\) and define
\[
G_m(j)=-\log_2 p_m(j)-h_m.
\]
Then \(E G_m(B_m)=0\). Write \(S=\sum_iX_i=rK+R\) with \(0\le R<r\). Set \(m(0)=n\), \(m(a)=n-1\) for \(a>0\), and \(q_a=2^{h_{m(a)}}/Z\). The proposed sum has law
\[
P_*(rj+a)=q_a p_{m(a)}(j)
\]
on its entire range. Indeed the special variable selects the residue with probabilities \(q_a\), and conditional on zero residue it contributes one extra fair coin to the quotient. Thus \(q_0=w\), and direct averaging gives entropy \(L\). Also \(h_n>h_{n-1}\), since adding a fair coin strictly mixes two distinct translates by strict concavity of entropy.

For a general sum law \(P\), its cross entropy against \(P_*\) gives
\[
H(P)=L+E G_{m(R)}(K)-D(P\Vert P_*). \tag{1}
\]
Here \(D(P\Vert Q)=\sum_x P(x)\log_2(P(x)/Q(x))\) with zero terms omitted. It is nonnegative with equality only for identical laws, by the logarithm inequality.

If \(P=P_*\), the individual laws are determined up to permutation. For \(\zeta=\exp(\pi i/r)\) the generating polynomial of \(P_*\) has a zero of order exactly \(n-1\), since it has \(n-1\) factors \((1+z^r)/2\) and the special factor has positive imaginary part at \(\zeta\). Any probability polynomial on \(0,\ldots,r\) vanishing at \(\zeta\) has no interior mass, by the same imaginary-part test, and then must be \((1+z^r)/2\). Its zero is simple. Independence and polynomial division now give the assertion.

### A counting bound

For odd \(d\) with \(1\le d<N\), a family of subsets of \([N]=\{1,\ldots,N\}\) in which any two have symmetric difference of size at most \(d\) has size at most
\[
M(N,d)=2\sum_{j=0}^{(d-1)/2}\binom{N-1}{j}.
\]
Use \(M(N,-1)=0\), since a nonempty family cannot have negative diameter.

Here is a proof. Repeatedly apply either of the following operations to the whole family, moving each eligible set only if its destination is absent before the operation.

* Delete a fixed element \(i\) from sets containing it.
* Replace a fixed \(j\) by \(i<j\) in sets containing \(j\) but missing \(i\).

These preserve size and cannot increase the diameter. For a deletion to increase a pair's distance, the other set must retain \(i\), so its deletion was already present. The original moving set and that deletion had the new distance. For a replacement to increase distance, the other set must retain \(j\) and lack \(i\), so again its replacement was already present and supplies the same comparison. Two sets moving together preserve their distance. Every nontrivial operation decreases the sum of all element labels over all sets. The final family is closed under subsets and replacements by smaller unused labels.

Induct on \(N\). When \(d=N-1\), complementary pairs give the bound \(2^{N-1}=M(N,d)\). Otherwise split the final family into sections \(F_0,F_1\) according as \(N\) is absent or present, dropping \(N\) in the latter. The diameter of \(F_0\) is at most \(d\). For \(A,B\in F_1\), the original family after compression contains \(A\cup\{N\}\) and \(B\setminus A\), so \(|A\cup B|\le d-1\). If \(|A\mathbin{\triangle} B|\ge d-1\), they must be disjoint with union size \(d-1\). Choose \(i<N\) outside the union and replace \(N\) by \(i\) in \(B\cup\{N\}\). The resulting set and \(A\cup\{N\}\) have distance \(d+1\), a contradiction. This also rules out a nonempty \(F_1\) when \(d=1\) by taking \(A=B\). Hence the claimed bound follows from
\(M(N-1,d)+M(N-1,d-2)=M(N,d)\).

### Symmetric summands

First assume every law is symmetric about a center \(a_i\), with \(\sum_i a_i=nr/2\). Condition on each distance from the corresponding center. Every realized distance is at most \(r/2\) because both reflected points belong to \([0,r]\). Then
\[
T=S/r=n/2+\tfrac12\sum_{i=1}^n c_i\varepsilon_i,
\qquad 0\le c_i\le1,
\]
where \(c_i=2|X_i-a_i|/r\) and the signs are independent and fair, including a harmless extra sign at each zero coefficient. Define \(g(t)=G_n(t)\) at integers and \(g(t)=G_{n-1}(\lfloor t\rfloor)\) elsewhere on \([0,n]\).

For any real coefficients of absolute value at most one such that no sign vector gives an integer \(T\), put \(J=\lfloor T\rfloor\). For integers \(\lceil n/2\rceil\le j\le n-1\),
\[
\Pr(J\ge j)=\Pr\Big(\sum_i c_i\varepsilon_i>2j-n\Big)
\le \Pr(B_{n-1}\ge j). \tag{2}
\]
Indeed, two sign vectors in this event differing in \(s\) coordinates have the average of their two signed sums at most \(n-s\), because the differing coordinates cancel. Thus \(s\le 2(n-j)-1\). Identifying signs with subsets and dividing the counting bound by \(2^n\) gives (2) by binomial symmetry. Both \(J\) and \(B_{n-1}\) are symmetric about \((n-1)/2\). Since \(G_{n-1}\) increases with distance from that center, summing its successive increments against the two-sided tail bounds yields \(E g(T)\le0\).

Return now to \(0\le c_i\le 1\). If all coefficients equal one, \(T\) is \(B_n\) and the expectation is zero. Otherwise choose \(c_i<1\) and perturb it by \(+\delta\) and \(-\delta\) separately, keeping absolute values at most one. Take \(\delta>0\) sufficiently small that no noninteger sign sum crosses or reaches an integer, which is possible by finiteness. The integer cases necessarily have \(1\le T=k\le n-1\). Their new scores, averaged over the two perturbations, exceed the old ones since
\[
\frac{G_{n-1}(k-1)+G_{n-1}(k)}2-G_n(k)
=h_n-h_{n-1}-\tfrac12\log_2\!\frac{4k(n-k)}{n^2}>0.
\]
Thus the original expectation is at most zero in every case. Averaging over the distances gives \(E G_{m(R)}(K)\le0\), so (1) proves the bound.

If one law is arbitrary, replacing it by the average of itself and its reflection replaces the sum law by the average of itself and its reflection about \(nr/2\). This holds because the other summands together are symmetric about \((n-1)r/2\), and the arbitrary law is reflected about \(r/2\). Since the score \(g(S/r)\) is reflection invariant, the same expectation bound holds even before replacement. Equality in (1) now forces \(P=P_*\).

### Two unrestricted summands

We first verify that the entropy of a sum \(Y\) of \(m\ge1\) independent Bernoulli variables of arbitrary probabilities is at most \(h_m\), with equality only for the fair binomial law. Let \(p\) be the average probability. The cases \(p=0,1\) are immediate. For \(0<p<1\), let \(b\) be the binomial law with parameters \(m,p\). The sequence \(f(j)=-\log_2 b(j)\) is convex by the ratio of successive binomial masses. Averaging two probabilities \(u,v\) while fixing their sum increases the conditional expectation of \(f(Y)\) by
\[
\tfrac14(u-v)^2[f(k+2)-2f(k+1)+f(k)]
\]
when the other trials sum to \(k\). Iteratively averaging the smallest and largest probabilities converges to all probabilities equal, since the sum of squared deviations decreases by half the squared range each time. Consequently
\(H(Y)\le E f(Y)\le H(b)\).

For completeness, \(H(b)\) is strictly concave in \(p\). For \(m=1\) this follows by differentiation. For \(m\ge2\), differentiate
\[
(\ln 2)H(b)=m[-p\ln p-(1-p)\ln(1-p)]-E_b\ln\binom mY
\]
twice. Differentiation of a binomial average of order \(m\) gives \(m\) times the order \(m-1\) average of the forward difference, by differentiating each term. With \(U\sim\mathrm{Bin}(m-2,p)\), the second derivative of the displayed right side is
\[
-\frac{m}{p(1-p)}
+m(m-1)E\left[\ln\left(1+\frac1{U+1}\right)
+\ln\left(1+\frac1{m-1-U}\right)\right]<0.
\]
Indeed \(\ln(1+x)<x\) for \(x>0\), and by the binomial expansion
\(E[1/(U+1)]=(1-(1-p)^{m-1})/((m-1)p)\), with the reversed version for the other term. Symmetry gives the unique maximum at \(1/2\). Equality in the entropy bound then requires equality of the law of \(Y\) and \(b\) by zero relative entropy.

Now write \(S=rV+A+B\), with \(V\) a sum of \(n-2\) independent Bernoulli variables independent of the last two inputs \(A,B\). Conditional on \(R=a>0\), the carry \(\lfloor(A+B)/r\rfloor\) is a Bernoulli variable independent of \(V\). For \(R=0\) its unnormalized probabilities at \(0,1,2\) are
\[
u=\Pr(A=0)\Pr(B=0),\quad
v=\Pr(A+B=r),\quad
t=\Pr(A=r)\Pr(B=r).
\]
The two endpoint contributions to \(v\) already give \(v\ge 2\sqrt{ut}\). Thus \(u+vz+tz^2\) factors into linear terms with nonnegative coefficients, since its roots when quadratic are real and nonpositive. Normalizing at one gives a sum of two independent Bernoulli trials in law. A missing degree is supplied by a deterministic zero trial, and a root at zero gives a deterministic one trial. Ignore residues of zero probability.

Hence \(H(K\mid R=a)\le h_{m(a)}\). With \(\rho\) the law of \(R\), the chain rule gives
\[
H(S)\le H(\rho)+\sum_a\rho_a h_{m(a)}
=L-D(\rho\Vert q)\le L.
\]
Equality requires the reference residue law and the fair conditional binomials, hence \(P=P_*\).

### Unrestricted local behavior

At the proposed point, fix one of the first \(n-1\) variables. The derivative of entropy per unit of probability transferred infinitesimally from either endpoint to a fixed interior \(b\) equals the difference of expected scores \(-\log_2 P_*\) when this variable is fixed at the new and old values. This follows by differentiation since \(P_*\) is positive everywhere. The old score expectation is \(L\) by reflection and averaging the two endpoints.

For the new value, the other ordinary variables contribute \(rB_{n-2}\). If the special variable is at an endpoint, the conditional quotient is \(B_{n-1}\) and the residue is \(b\). For any special interior value except \(r-b\), the residue is nonzero and the quotient is \(B_{n-2}\) or \(1+B_{n-2}\). Both have expected \(G_{n-1}\) equal to zero by reflection and mixing. The exceptional value \(r-b\) gives residue zero and quotient \(1+B_{n-2}\). Consequently the derivative is
\[
q_{r-b} E G_n(1+B_{n-2})<0.
\]
In fact, with \(U=B_{n-2}\), subtracting \(E G_n(B_n)=0\) gives
\(E G_n(1+U)=-E[G_n(U+2)-2G_n(U+1)+G_n(U)]/4<0\)
by strict convexity.

One explicit neighborhood follows. Let \(\gamma>0\) be the magnitude of the displayed derivative, independent of \(b\). Put \(\eta=\min_s P_*(s)>0\), \(C=\log_2(1/\eta)+2/(\eta\ln 2)\), and measure distance \(d\) from this configuration by the sum of absolute differences of all individual probability coordinates. If
\[
d<\min\{\eta/2,\gamma/(4C),4(1-w)\},
\]
then every derivative above is at most \(-\gamma/2\). Indeed, telescoping the convolution, using that convolving a signed vector with a probability law does not increase its sum of absolute entries, gives \(\|P-P_*\|_1\le d\). The same bound holds for each pair of current and reference sum laws with the chosen variable fixed to a common value. Thus the score changes uniformly by at most \(2d/(\eta\ln 2)\) by the mean value theorem. The change in any fixed-value expectation of the reference score is at most \(d\log_2(1/\eta)\). Taking the difference of the two expectations costs at most \(2Cd\).

Transfer every interior mass of the first \(n-1\) laws back to zero. These transfers cannot increase \(d\) by the triangle inequality. Integrating the derivative bound and using the second theorem at the resulting point gives
\[
L-H(S)\ \ge\ \frac{\gamma}{2}\sum_{i=1}^{n-1}\Pr(0<X_i<r).
\]
When the right side vanishes, equality in the original bound still requires a proposed configuration by the second theorem. Distinct permutations are at distance \(4(1-w)\), proving strict local maximality.

### Example, edge case and remaining gap

For \(n=r=3\), \(h_2=1.5\), \(h_3=3-\tfrac34\log_2 3\), and \(w=2^{h_3}/(2^{h_3}+2\cdot2^{1.5})\). The reference probabilities at \(0,3,6,9\) are \(w(1,3,3,1)/8\), and at each of the other two residue classes they are \((1-w)(1,2,1)/8\). For a concrete application of the second proof, let \(A,B\) both be uniform on \(0,1,2,3\). Then \((u,v,t)=(1,4,1)/16\) and the zero-residue carry has generating polynomial \((1+4z+z^2)/6\), with Bernoulli probabilities \((1\pm 1/\sqrt3)/2\). If instead \(A=B=0\) deterministically, the carry uses two zero trials and only residue zero occurs.

For three unrestricted inputs the pointwise conditional bound can fail. Take \(n=3,r=9\). Let the first two inputs be uniform on \(\{1,7\}\) and give the third probabilities \((2,1,2)/5\) at \((1,4,7)\). The sums \(3,12,21\) have probability \(1/10\) each, so \(H(K\mid R=3)=\log_2 3>h_2\). This is no counterexample to the conjecture, since the entire sum has only seven possible values. Likewise the score inequality from the symmetric proof fails for unrestricted inputs, for instance when all inputs are zero and the score is \(G_n(0)=n-h_n>0\). What is missing is an aggregate bound controlling any excess of conditional entropies over their reference values by \(D(\rho\Vert q)\) when neither hypothesis holds.

The accompanying check evaluates the examples, a finite grid of signed sums and the derivative sign for small parameters. It cannot establish the general results or exclude a global counterexample.
