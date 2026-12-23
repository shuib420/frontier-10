Every family in the question has an element in **more than 0.382** of its members. This is a partial bound. Write
\(t=(\sqrt5-1)/2\), so \(t^2=1-t\), and let \(h\) denote binary entropy in bits, with zero endpoint values.

### An inequality for independent draws

Write \(z_x=(x-t)_+\). For independent identically distributed variables \(X,Y\) on \([0,1]\), put
\[
q=EX,\qquad H=Eh(X),\qquad A=E[Xz_X^2].
\]
I claim
\[
I=Eh(XY)\ \ge\ (q/t+0.1 A)H. \tag{1}
\]

First we need the diagonal inequality
\[
F(x)=h(x^2)-x(1/t+0.1(x-t)^2)h(x)\ge0.
\]
Here is a finite rational certificate for the calculus step. Use natural logs for this step only, scaling \(F\) by \(\ln 2\). With \(a=1+t+0.1t^2,b=-0.2t,c=0.1,u=1-x,v=1+x\), the scaled function equals
\[
(-(2-a)x^2+bx^3+cx^4)\ln x+
(-(2-a-b-c)u+(1-a-2b-3c)u^2+(b+3c)u^3-cu^4)\ln u
+(-2v+v^2)\ln v.
\]
Differentiating five times and using \(.618033<t<.618034\) gives the upper bound
\[
-1.375/x^3+.742/x^2+2.4/x-2.204/u^4+2.837/u^3+1.059/u^2+2.4/u+12/v^4+4/v^3.
\]
For reproducibility, divide into 4096 equal intervals. On each interior interval replace every denominator by its minimum for positive terms and maximum for negative terms. The maximum of the resulting 4094 rational numbers is below \(-1.18\), verified by the loop in check.py. For the first and last intervals respectively multiply by \(x^3\) and \(u^4\). With \(d=1/4096\), the bounds are respectively
\(-1.375+d+3d^2+40d^3\) and
\(-2.204+3d+2d^2+3d^3+30d^4\), both negative.

Now \(F(0)=F'(0)=F(t)=F'(t)=F(1)=0\) by substitution and limits, using \(h'(t)=\log_2 t\). For an interior point \(s\ne t\), subtract from \(F\) a multiple of \(x^2(x-t)^2(x-1)\) making the difference vanish at \(s\). Five applications of Rolle's theorem counting the double roots give the multiplier \(F^{(5)}(\xi)/120<0\). Only the right first derivative is needed at zero. This proves the diagonal inequality.

Let \(g(x)=h(x)/x\) for positive \(x\), a decreasing function. For \(x\ge y>0\), expansion of the logarithm gives
\[
2g(xy)-g(x^2)-g(y^2)=
T=\frac1{\ln 2}\sum_{j\ge1}\frac{(x^j-y^j)^2}{j(j+1)}.
\]
Thus \(T\ln 2\ge (x-y)^2/[2(1-y^2)]\) for \(y<1\), by factoring each difference of powers. The diagonal estimates supply the terms \(0.1[(x-t)^2g(x)+(y-t)^2g(y)]\). We need to replace the bracket by
\(z_x^2g(y)+z_y^2g(x)\), using \(T\) to cover the difference.

* If \(x\le t\) this is immediate. If \(y\le .1\), then \(t-y>1-t\), so the second diagonal term suffices.
* If \(.1\le y\le t\le x\), then \(g(y)\ln 2\le g(.1)\ln 2<5\), and \(x-y\ge z_x\), so \(T\) alone suffices.
* If \(t\le y<x\), the extra cost is \(.1(z_x^2-z_y^2)(g(y)-g(x))\). Since \(-g'(r)\ln 2=-\ln(1-r)/r^2\), averaging over \([y,x]\) bounds \((g(y)-g(x))\ln 2/(x-y)\) by \((1-\ln(1-y))/y^2\). Here we enlarged the averaging interval for the increasing numerator to \([y,1]\). The cost is covered because
\[
.2(1-t)<\frac{y^2}{2(1-y^2)(1-\ln(1-y))}.
\]
Indeed the right side increases, since \(y^2/(1+y)\) increases and \((1-y)(1-\ln(1-y))\) decreases. At \(t\) it exceeds .103 using \(-\ln(1-t)<2\).

Equality of the arguments requires no exchange. Multiplying back by \(xy\) gives
\[
2h(xy)\ge (1/t+.1z_x^2)xh(y)+(1/t+.1z_y^2)yh(x).
\]
Zero arguments follow by continuity. Taking expectations proves (1).

### A second pairing

For two bits whose respective zero probabilities are \(x,y\), their joint zero probability can be any number in
\([\max(0,x+y-1),\min(x,y)]\), by filling in the four probabilities. Choose the point nearest \(1/2\). Call its entropy \(G(x,y)\). Now let \(X,Y\) have the same marginal law as before with arbitrary dependence, and put \(P=EG(X,Y)\). Then
\[
P-H\ge E L(X),\qquad
L(x)=\begin{cases}
h(x)-1&x<.5,\\
1-h(x)&.5\le x\le .75,\\
h(2x-1)-h(x)&x>.75.
\end{cases}
\]
Indeed \(1-G(x,y)\le d(x)+d(y)\), where \(2d(x)=1-h(x)-L(x)\). For an upper endpoint below half the smaller argument pays the full deficit. For a lower endpoint above half use concavity of entropy on the two numbers \(\max(.5,2x-1),\max(.5,2y-1)\), whose average is at least that endpoint.

For either \((D,K)=(.018,13)\) or \((0,9)\) we have
\[
L(x)\ge D+(1+D)(x-t)/t-Kxz_x^2. \tag{2}
\]
Below half use \(h(x)\ge2x\). From half to .75 use \(1-h(x)\ge2.88(x-.5)^2\) by the second derivative. For \(x<t\) this quadratic minus the proposed bound decreases up to \(t\) and stays positive. For \(x\ge t\) the difference is at least
\(.0401-D-.972z_x+(2.88+.618K)z_x^2\), positive by completing the square. From .75 to .85 integration of \(-h'(r)\ge5.76(r-.5)\) gives
\(L(x)\ge2.88[(x-.5)^2-(2x-1.5)^2]\ge.18\).
The proposed bound is at most \(.018+1.65z_x-6.75z_x^2<.18\). Above .85 use \(L\ge0\) and \(9(.85)(.85-t)>1.65+.018/(.85-t)\).

### Combining the estimates

If \(q\ge .618\) and \(H>0\), then
\[
.9968 I+.0032 P> H. \tag{3}
\]
Indeed \(q/t>1-.000056\). For \(q\ge.621\) or \(A\ge.033\), (1) alone multiplied by .9968 suffices. Otherwise
\[
H\ge4E[X(1-X)]\ge4(q(1-t)-\sqrt{qA}),
\]
by Cauchy–Schwarz. The first inequality follows by expanding \(1-h((1+s)/2)\) as a series in even powers starting at degree two with nonnegative coefficients summing to one, by integrating the logarithm series for its derivative. Thus \(H>.36\), and \(H>.62\) if \(A\le.01\).

Divide the excess in (3) by \(H\). For \(A\le.01\), (2) with the first pair gives a lower bound
\[
-.000056+.09968 A+.0032(.01794-13 A/.62)>0,
\]
using \(H\le1\) for the positive term. For larger \(A\), the second pair gives
\[
-.000056+.09968 A-.0032(.000056+9A)/.36>0.
\]

Take uniform random members of the family, encoded by membership bits in a fixed order. For each position let \(X\) be the conditional probability of a zero given a uniform member's preceding bits. Its mean is the absence frequency. The sum of the corresponding \(H\)'s is \(\log_2 m\) for family size \(m\), by the entropy chain rule.

Generate two members independently in one experiment. In another, generate their bits successively by the second pairing using their respective conditional zero probabilities given their own prefixes. This preserves each uniform marginal by induction. In either experiment the union has entropy at most \(\log_2 m\) by closure. The chain rule applied to the union gives a lower bound by the sum of the respective \(I\)'s or \(P\)'s, since conditioning on both prefixes supplies at least as much information as the union prefix. If every absence frequency were at least .618, (3) would contradict these two upper bounds whenever \(m>1\). Positions with \(H=0\) contribute nonnegatively. For \(m=1\), nonempty union gives frequency one directly.

### Example and gap

For the empty set, all three pairs on three points, and the full set, each point occurs three times in five. Independent ordered draws yield union counts \(1,3,3,3,15\) in that order and entropy about 1.729 bits, below \(\log_2 5\). For the first bit the zero probabilities are both .4, so the independent joint zero probability .16 becomes .4 under the second pairing.

The method does not prove half. For instance let the conditional zero probability equal \(t\) with probability \(.51/t\) and zero otherwise. Then \(q=.51\), \(I/H=.51/t\) and even \(P\le1\) cannot make (3) hold. Whether the problematic conditional laws can coexist across all positions in a closed family is left unresolved. The script checks the derivative certificate and example only. It does not certify all proof steps or test the conjecture in general.
