Let \(N=\binom n2\). Write \(a_{n,k}\) for the count in the question and call the forbidden pattern \(1324\). Define

\[
 D=\lfloor n/5\rfloor,\qquad
 T=\lceil\log_2(4n^2)\rceil,\qquad
 K=\left\lfloor\frac{\lfloor D/T\rfloor^2}{4}\right\rfloor.
\]

I obtain the following partial result.

* For \(n\ge4\), \(a_{n,k}>a_{n,k-1}\) for every \(1\le k\le\max(n-1,K)\). In particular \(K\sim n^2/(400\log_2^2 n)\).
* From the other end, if \(0\le m<N\) and \(4m+2\le n\), then \(a_{n,N-m-1}\ge a_{n,N-m}\), strictly if \(4m+2<n\).

The first claim uses a uniform approximation by ordered pairs of partitions. The key point is that a permutation which fails to split into two halves must lose many inversions on deleting one entry. The resulting error estimate is small enough to control consecutive differences.

### The initial linear range

If the first value is \(x<n\), swap the values \(x,x+1\). Only the comparison of these two entries changes. It becomes an inversion involving the first position, so a new forbidden occurrence would have to use that position in an inversion. This is impossible because the first entry of \(1324\) is its smallest. The map adds one inversion and is injective since its output's first value determines the swap. For inputs with fewer than \(n-1\) inversions, the first value cannot be \(n\).

The map misses every avoider starting with 1. Such an avoider can have any inversion count from 0 to \(\binom{n-1}2\) by following 1 with a permutation avoiding \(213\). Indeed, for length \(b\) prepend either a minimum or a maximum to a shorter \(213\)-avoider, relabeling in order. This adds 0 or \(b-1\) inversions without creating \(213\). The two intervals obtained inductively cover all counts since \(\binom{b-1}2+1\ge b-1\) for \(b\ge2\). A \(213\)-avoider also avoids \(1324\) because its last three pattern entries would form \(213\). For \(n\ge4\), \(\binom{n-1}2\ge n-1\), giving strictness.

### Counting permutations that split

Let \(C(s)\) count ordered pairs of integer partitions of total weight \(s\), including empty partitions. Set \(C(s)=0\) for negative \(s\). Adding a part 1 in the first partition shows that \(C\) is nondecreasing. Define

\[
 B(s)=C(s)-C(s-1).
 \tag{1}
\]

This counts pairs with no 1 in the first partition. Consequently \(B\) is also nondecreasing by adding a part 1 in the second partition.

At length \(b\ge2\), let \(h=\lfloor b/2\rfloor\). Say the permutation splits if the first \(h\) positions contain exactly the smallest \(h\) values. For a split permutation, avoidance is equivalent to the left block avoiding \(132\) and the right block avoiding \(213\). Either forbidden triple extends to \(1324\) with an entry of the other block. Conversely the middle inversion of an occurrence must lie in a single block, forcing one of the triples there.

For a permutation of length \(u\), let \(c_i\) count smaller entries to the right of position \(i\). Any sequence with \(0\le c_i\le u-i\) determines one permutation by taking the \((c_i+1)\)-st smallest unused value at step \(i\). Its inversion count is \(\sum_i c_i\). Avoiding \(132\) is equivalent to \(c_i\) weakly decreasing. At a descent the counts decrease, and at an ascent they increase strictly precisely when a later value lies between the two adjacent values. Any \(132\) contains such a witness, since between the first and second positions of the triple some adjacent step crosses its third value upwards. Reversing positions and complementing values takes \(132\) to \(213\) while preserving inversion count. Thus each block is encoded by a partition fitting the bounds \(c_i\le u-i\).

In particular the number of split avoiders at weight \(s\) is at most \(C(s)\). When both blocks have size at least \(2D\) and \(D\ge1\), the count is at least

\[
 C(s)-4s C(s-D).
 \tag{2}
\]

Indeed each partition with at most \(D\) parts all at most \(D\) fits either block. For one specified partition, the number of pairs exceeding the width bound is at most \(\sum_{j=D+1}^s C(s-j)\) by removing its largest part. Transposing the array of unit squares representing a partition exchanges its height and width, so the same estimate applies to height. Summing the four bounds proves (2).

### Charging failures to split

Suppose an avoider of length \(b\) fails to split. Since the first block does not contain the smallest values, there is an inversion \(i\le h<j\) with entries \(p_i>p_j\). At least one of

\[
 p_j\le p_1,\qquad p_i\ge p_b
\]

holds, since otherwise positions \(1,i,j,b\) give the forbidden pattern. If \(|p_v-v|\le\lfloor b/4\rfloor=d\) for all \(v\), then

\[
 p_j\ge h+1-d\ge1+d\ge p_1,\qquad
 p_i\le h+d\le b-d\le p_b.
\]

Distinctness then gives \(p_j>p_1\) and \(p_i<p_b\), a contradiction. Hence some entry has displacement exceeding \(d\). Its removal loses at least \(d+1\) inversions because the displacement equals the number of smaller entries after it minus the number of larger entries before it. Deletion and relabeling in increasing order preserve avoidance.

Fix \(D\ge1\) as above. For \(0\le s\le D^2\), repeatedly delete the leftmost entry of displacement greater in absolute value than \(\lfloor b/4\rfloor\) whenever the current permutation fails to split. During the first \(D\) possible deletions, \(b\ge n-D\ge4D\), so each costs at least \(D\) inversions. After \(D\) deletions no positive weight can remain, and the identity splits. The procedure thus ends with a split permutation. A history of \(r\) deletions has at most \(n^{2r}\) choices of the position and current value records. These records and the final permutation reconstruct the input uniquely.

We do not assume the records determine the inversion loss. To allow every possible final weight up to \(s-rD\), put \(F(v)=\sum_{i=0}^v C(i)\) and use

\[
 a_{n,s}\le C(s)+\sum_{r=1}^{\lfloor s/D\rfloor}
 n^{2r} F(s-rD).
 \tag{3}
\]

### Bounding the error

We use a growth bound that avoids any asymptotic estimates for partitions. For \(L\ge1\) and \(u\ge L\),

\[
 u C(u)\ge L^2 C(u-L).
 \tag{4}
\]

From a pair of weight \(u-L\), add a part \(j\) to the first partition and \(L-j\) to the second for any \(1\le j\le L\), omitting a zero part. Each output has at most \(u/L\) possible choices of \(j\), because the required parts for different choices are disjoint within each partition and each choice uses total weight \(L\). For each choice the predecessor is unique.

Fix \(1\le k\le K\) and set \(L=\lceil2\sqrt{k}\rceil\). Then \(LT\le D\), \(k\le D^2\), and (4) gives \(C(u-L)\le C(u)/4\) for \(0\le u\le k\), with negative arguments interpreted as zero. Splitting a sum into successive stretches of length \(L\) yields

\[
 F(v)\le\tfrac43 L C(v)\qquad(0\le v\le k).
 \tag{5}
\]

Indeed the stretch ending at \(v-jL\) contributes at most \(L4^{-j}C(v)\). Also, by monotonicity of \(B\),

\[
 L B(k)\ge C(k)-C(k-L)\ge\tfrac34 C(k).
 \tag{6}
\]

Write \(\rho=4^{-T}\le1/(16n^4)\). Iterating the step bound gives \(C(k-rD)\le\rho^r C(k)\) for every nonnegative integer \(r\). Combining (2) at length \(n\) with (3) and (5) at weight \(k-1\), and using \(n^2\rho\le1/2\), we find

\[
\begin{aligned}
 a_{n,k}-a_{n,k-1}
 &\ge B(k)-\left(4k\rho+\tfrac43 L\sum_{r\ge1}(n^2\rho)^r\right) C(k)\\
 &\ge \left(\frac{3}{4L}-4k\rho-\frac83 L n^2\rho\right)C(k)>0.
\end{aligned}
\]

For the strict inequality, \(k\le n^2\) and \(L\le n\) bound the two error terms together by \(1/(4n^2)+1/(6n)\le5/(12n)\), smaller than \(3/(4L)\).

### The other end

Complementing values changes \(1324\) to \(4231\) and sends weight \(N-m\) to \(m\). Write \(b_m=a_{n,N-m}\). Form a graph on the positions of a \(4231\)-avoider with edges for inversions. Its connected components are intervals. Indeed, any position between the endpoints of an edge is adjacent to at least one endpoint, and the edge intervals along a path cover the interval between its endpoints. All entries of a component are smaller than all entries of a later component. An occurrence of \(4231\) lies entirely in one component because its first and last positions form an inversion.

A component of size \(u\ge2\) has at least \(u-1\) edges and meets at most \(u+1\le3(u-1)\) adjacent position pairs. Thus at least \(n-1-3m\) adjacent pairs consist of two singleton components. Swapping such a pair merges them into one component of size two and adds exactly one inversion. Avoidance persists since the new component is too short to contain the pattern. Each output can be reversed in at most \(m+1\) ways, one per component of size two. Therefore

\[
 (n-1-3m)b_m\le(m+1)b_{m+1}.
\]

All \(b_m\) are positive. For instance the recursive construction avoiding \(213\) above supplies an original avoider at every weight. This proves the terminal claim.

### Examples and limits

For \(n=5\), direct enumeration gives
\((1,2,5,10,16,20,20,15,9,4,1)\). The first injection guarantees strict growth up through 16. The terminal count gives \(4b_0\le b_1\), here equality. For \(n=5{,}000{,}000\) the larger bound gives \(D=1{,}000{,}000\), \(T=47\), and strict growth through \(k=113{,}167{,}044\). This example uses only arithmetic on the bound.

For \(n=1,2,3\) the lists are \((1)\), \((1,1)\), and \((1,2,2,1)\). They show why strict initial growth needs a qualification.

The middle range remains unresolved. In particular the deletion estimate pays for position and value choices at each step. When \(k\) has order \(n^2\), the ratio bound from (4) over a distance \(D\) no longer offsets this cost. The terminal estimate also loses its force once singleton pairs become scarce. Nothing proved here rules out a decrease followed by an increase between the two controlled ranges. The finite checks cannot establish unimodality for all lengths.
