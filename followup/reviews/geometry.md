# Odd projections and block-symmetric cube graphs

AI proof review, 23 December 2026 UTC. I found no mathematical blocker under the stated restrictions. The two results concern generic dilations of a fixed lift and graphs invariant under a fixed block partition. Both unrestricted questions remain open in these arguments. I checked the derivations and finite examples. This review supplies neither a priority assessment nor formal or human verification.

## Odd projections

**An exceptional power can destroy line parity.** For the eight-point seed, \(A=\{1\}\) and \(e^s=2\), identify lines parallel to \((0,1,1)\) by the pairs \((kx,k(y-1))\). Each coordinate axis contributes eight pairs with nonzero component in \(\{\pm 1/2,\pm 1,\pm 2,\pm 4\}\). Three further seed images have distinct non-axis slopes and contribute five pairs each. This gives 31 lines. Infinitely many projective normals separate them, so \(H_s\) is infinite. The revised draft includes this example and limits the line-parity conclusion to generic powers. The finite drop at \(4/3\) illustrates a different failure of the generic formula.

**Counting and equality.** Zero's isolated vertex correctly accounts for zero in the symmetric product. An odd number of nonisolated vertices forces a two-edge star. Collinear stars are excluded by finitely many exponential identities, including the case of equal exponents with opposite signs. The monomial factor lemma prevents projective double counting. With three exponents, non-anchor supports have at most one nonzero translation fitting the ambient support. Opposite signs cannot give a second neighbor because barycentric coordinates sum to one. With two exponents the invertible coefficient map handles possible zero values and matched magnitudes. Counting by center counts each triangle three times, which explains the subtraction of \(2T\).

I enumerated the connected normalized exponent pairs for all 1,815 positive integer sets of size one through seven in \([1,11]\). All gave the asserted count and both equality criteria, including \(m=1\). The lower estimate follows from \(24tm^2\), \(t\ge p^2/9\) and \(N\le5mp\). The revised script reproduced the base-two obstruction, the seed coefficient 600 and all five tabulated rows.

## Cube graphs

**Equality and admissibility.** Every coefficient in the Pascal sum is positive, forcing alternation in each nonsingleton fiber at equality, including block size two. Choosing total parity deletes one of the two parallel edges in every face involving a nonsingleton direction. A repeated optimal free cube therefore attains the bound. A mixed square uses independently realizable start indices in both words, which justifies the transpose in the incompatibility test. Möbius inversion counts labeled pairs once. The mismatch inequality has the correct normalization since the expected edge count per face is \(2(p_i+p_j)\), and a three-edge square gives equality.

**Growth.** The four maximizing profiles are rows and columns. A row permits arbitrary transitions at one index parity and forces flips elsewhere. A column forbids one repeated bit, giving \(F_{m+3}\) words for \(F_1=F_2=1\). Distinct maximizing products overlap in \(O(m^2)\) pairs because both intersected records contain at most one cell each. The spectral table bounds all other products together by \(O(2^m)\), with the base-four products diagonalizable. This gives the leading term proposed during review and now included in the revised draft

\[
N(m,m)=4\big(2^{\lfloor m/2\rfloor}+2^{\lceil m/2\rceil}\big)F_{m+3}+O(2^m),
\]

consistent with both parities of the stated growth rate. The estimate for approximate symmetry depends on measured mismatches and offers no unconditional half-density bound.

**Checks.** On Python 3.9.6 I replaced the two unavailable bit-count calls in memory by counts of ones in binary expansions. The cube checks then passed, including the full invariant enumerations, all 36 word-pair comparisons and all 16 spectral products. Separately, I enumerated invariant edge choices by rejecting completed faces for one block of size \(b\) and \(s\) singletons. For \((b,s)=(2,1),(3,1),(4,1),(2,2)\) the maxima were respectively \(8,20,48,20\), attained by \(2,2,2,232\) edge sets.
