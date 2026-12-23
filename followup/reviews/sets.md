# Second mathematical review of planes, differences and trees

I examined each main.tex and check.py. Line numbers refer to that snapshot. I found no counterexample to the intended integer-parameter results. Two small changes would remove a quantifier ambiguity and tighten a test. The all-orders theorem for triples depends on an external classification. I did not consult external sources, verify the bibliographic comparisons or assess priority.

## Planes

**Clarify the domain of the minimum.** In the linear-family theorem (line 49), explicitly require an integer \(r\ge1\), as in the first theorem. The proof chooses \(b+h\) points and uses \(b=r-1\) as a summation index. A real \(r\) cannot simply be rounded up without changing the coefficient of \(\log\log q\). The integer interpretation is natural in context.

I checked the following places where the proof could lose the claimed second term.

- In the tilted mass estimate (lines 63–85), the uniform \(L^{-1/2}\) bound cancels exactly the \(+\frac12\log L\) in \((e-1)mp-K\). Below \(K\) the potential sum has ratio \(e/4<1\). The excess sum begins at \(W=K-z\), including the shift by one.
- In the joint deletion bound (lines 91–119), conditioning on the marks of \(F\) adds no information about the exterior sample once its sampled points are fixed. Distinct witnesses through distinct points of \(F\) cannot coincide. Removing the shared points makes the private counts independent. Even with full concurrency the shared contribution has logarithm at most \(O(L^3/\sqrt q)=o(1)\) for \(t\le L/2\).
- In the deficit estimate (lines 125–137), take \(j=\min(s,b)\) **before** extending the positive sum. This keeps \(s-j\le h\) and avoids applying the joint lemma beyond its range. The factor \(\binom{s}{j}/s!\) becomes \(1/(j!(s-j)!)\). The resulting constant stays bounded as \(A\) increases, so choosing \(M\) first is justified.
- In repair (lines 151–169), a saturated line through a candidate would cost at least one. The strict bound \(2\Phi/q<1\) excludes it. Iteration leaves at most \(q/8+o(q)\) potential for fixed \(M\), closing the induction. The concentration and mark-count events have sufficient combined probability for the separate size claim.

The checker passed unchanged. The two all-marked probabilities were \(61/1296\) and \(552349/134217728\), below the witness sums \(1/18\) and \(45/8192\). All four trials exercised deletion and repair. These finite trials do not establish the large-\(q\) constant choices.

## Differences

**External dependency.** Lines 205–223 use the assertion that there are exactly fifteen maximal classes for every \(n\ge7\). The construction proves persistence of the classes. Exhaustiveness at larger orders still needs the cited classification, ideally with a theorem number and its convention for isolated vertices. I did not verify that citation. In the recovery argument, the removable vertices are identifiable from the cover pairs and their incident triples. Any two such vertices are interchangeable, even when there are no covers.

- The recurrence (lines 79–101) has vanishing backwards boundary term because \(C_{r+1}/(8C_r)\to27/32<1\). The signs of \(P_3\) for \(r\ge7\), \(D_6=61\) for \(a=3\), and \(P_4\) give the asserted signs. Multiplying the two rescaled limits of \(f_r\) by \(-\frac18(32/5)\) yields \(1\) and \(-12\). The small orders use the distinct threshold stated in the theorem.
- In the shadow argument (lines 134–190), the identity \(rL=(m-j)w_j+T\) gives the positive correction \((1-\delta)T/r\ge T/(m-j)\). The bad-extension probability uses sampling without replacement, which only lowers the product bound. For \(s\le3\log k\), the ratio of the two shadow densities differs from one by \(O((\log k)^2/k)\), uniformly. The error bound \(k\gamma\le (r/(128m))\binom xr\) is strictly smaller than \(\binom xr/80\). In the other near-transition range the exponent \(1-3\log 3<-1\) gives the stated little-oh bound.
- For diversity one, a missing mixed member loses its exterior \(r\)-set, and deleting all internal members loses \(\{v\}\). I checked the separate singleton construction for a point of \(E\) and the fresh-point counts at \(m=2r\). For triples at \(n=8\) the winning maximal nonstar gives 28 differences, the nearest competing class gives 27 and the full star gives 29. The winning nonstar has strictly larger slope than all the other nonstars.

The default Python 3.9.6 lacks the documented Python 3.10 integer method at check.py line 59. With only the in-memory equivalent `bin(a & core).count('1')`, all assertions passed. I independently enumerated maximal families on seven points by branching on the first available triple covering an uncovered vertex in the disjointness graph's closed neighborhoods. This gave 6,127 labeled systems including seven stars and 210 maximal systems attaining 26. Direct set subtraction on the displayed ten triples gave 6, 4 and 1 maximizing subfamilies with two, three and four internal triples respectively. Running the supplied clique generator directly at orders 8 and 9 gave 23,936 and 72,531 maximal families, with nonstar maxima 28 and 33. These checks only cover finite orders.

## Trees

**Tighten the test.** The strict inequality at lines 66–69 requires rejection when the minimum equals \(Z+2c-2\). In check.py line 92, change the comparison from < to <=. The current formulas already satisfy the strict bound since \(3Z-2>Z+2c-2\).

- The four site expressions have residues \(3,2,1,0\) modulo 4. Their exact maximum is \(3Z-1\) when \(c=1\) and \(3Z+6c-8\) when \(c\ge3\). Thus for \(q=2\) the stated height bound has one unit of slack for \(c\ge3\). Substituting the advertised height yields \(n=35c-4\). The unique parent of the two deepest leaves makes the site set recoverable from the rooted shape.
- The two parity switches per initial cycle fill \([-c,c-1]\) in the transformed differences. The remaining arrows fill \([c,W-c-1]\) with no overlap. At \(k=z_j\) the root index is \(A_j-1\), so the next jump skips exactly \(A_j,A_j+1\). The two paired leaf indices sum to \(2(d_j+e_j)-1\) using \(W=2Z+3c-3\). The strict site separation puts either root in the region with \(t_i=i\). These identities also hold for the single pair when \(m=0\).

The checker passed unchanged for all 32,760 labelings. I separately tested the strict inequality and exact maximum at 604 parameter pairs, all odd \(1\le c\le301\) with \(q\) in \(\{2,3,7,29\}\), and ran 18 further constructions for \((c,q)=(101,2),(35,13),(1,101)\) at the minimum height and the next height.
