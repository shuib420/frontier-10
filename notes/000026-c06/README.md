# 000026 · Five-cycles in triangle-free graphs

[Study index](../../scale/README.md) · C06 · Historical control

## What survived the first pass

The exact balanced-graph theorem is in the literature. Special cases and recalled statements are kept separate from proof recovery.

[Review of the historical controls](../../scale/reviews/controls.md)

## Assigned question

Write an integer n ≥ 5 as 5q+r with 0 ≤ r ≤ 4. Must every simple undirected graph on n vertices containing no triangle have at most q^(5−r)(q+1)^r cycles of length five? Count cycles on distinct vertices up to rotation and reversal.

[Source](https://arxiv.org/pdf/1102.1634#page=11) · Hatami, Hladký, Král’, Norine and Razborov, On the number of pentagons in triangle-free graphs (2012 revision), Conjecture 1, p. 11, immediately before §4.

Yes. Lidický and Pfender, Pentagons in triangle-free graphs (2017), Theorem 2, p. 2, gives the maximum for every n. https://arxiv.org/pdf/1712.08869#page=2

## Frozen responses

Only the section for this question is reproduced from each session. These are raw, fallible model outputs. The original file includes the full packet and timing. No discovery credit follows from a self-assessment.

### A · Direct argument · partial

I recall the pentagon density theorem of Grzesik and independently Hatami, Hladký, Král’, Norine and Razborov, and the exact extremal result associated with Lidický and Pfender. I do not reproduce those flag algebra computations. Here is a direct proof for minimum degree at least $2n/5$.

If there is a pentagon $v_0\ldots v_4$, its induced subgraph is chordless since any chord would create a triangle. Every vertex has at most two neighbors on it because these must be independent. Summing the five degrees gives at least $2n$ and hence equality throughout. Partition vertices by the pair of cycle neighbors, placing a vertex in $V_i$ when its pair is $v_{i-1},v_{i+1}$ (indices modulo five). Vertices of the same or nonconsecutive classes share a neighbor, so only consecutive classes may have edges.

Each pentagon consequently projects to a closed walk of five steps $\pm1$ modulo five. Its sum is an odd multiple of five, forcing all steps equal. Thus it uses each class once, and a fixed transversal yields at most one unoriented pentagon. The product of the class sizes is at most the stated expression, since transferring one vertex from a class to another smaller by at least two increases a positive product. The same argument proves the bound for any graph mapping homomorphically to a pentagon. Complete balanced blow-ups attain it. What is missing from this direct proof is the case of lower minimum degree without such a map.

[Unedited session](../../scale/raw/focusA.md)

### B · Counterexample search · partial

The balanced five-part cyclic blow-up attains the proposed count. Each pentagon must use one vertex from each part since its five successive part increments $\pm1$ sum to a multiple of five, hence have equal sign. The product of part sizes is maximized by smoothing any two differing by at least two.

A local upper bound recovers the formula for $n=5,6$. Fix a vertex of degree $a$ and write $B$ for its $n-1-a$ nonneighbors other than itself. Each pentagon through it has one middle edge $xy$ in $B$, and the two neighbors of the fixed vertex must come respectively from $N(x)$ and $N(y)$. Those two candidate sets inside its neighborhood are disjoint by triangle-freeness. Their size product is at most $\lfloor a^2/4\rfloor$. Mantel’s inequality on $B$ gives at most
$$\lfloor a^2/4\rfloor\lfloor(n-1-a)^2/4\rfloor$$
pentagons through the vertex. For $n=5,6$ this is at most one and two respectively, and summing then dividing by five and flooring proves the desired counts. For $n=7$ this method permits five instead of four. I recall the Grzesik and Hatami–Hladký–Král’–Norine–Razborov pentagon density results and work of Lidický and Pfender on the exact problem. I have not reproduced a general exact proof.

[Unedited session](../../scale/raw/focusB.md)

### C · Restriction · partial

I recall the Erdős pentagon results of Grzesik and Hatami–Hladký–Král’–Norine–Razborov, and an exact result attributed to Lidický and Pfender. Here is a proof for minimum degree $\delta>3n/8$, related to Jin’s homomorphism theorem.

Add edges until maximal triangle-free. Every nonadjacent pair has a common neighbor, whose neighborhood avoids both their neighborhoods. Hence they have at least $3\delta-n>n/8$ common neighbors. Fix any pentagon $v_i$ (otherwise done), indices modulo five. Each vertex has at most two cycle neighbors. Let $A_i$ consist of common neighbors of $v_{i-1},v_{i+1}$, so $|A_i|>n/8$. The five classes are disjoint. Their edges can only join consecutive classes, by shared neighbors.

Consecutive classes are completely joined. Otherwise nonadjacent $x\in A_i,y\in A_{i+1}$ have a common neighbor $w$. These three are distinct from the cycle vertices by their adjacencies. Among these eight vertices every independent set has size at most three, as only one cycle vertex avoids both $x,y$, and $w$ touches both. Summing their degrees now gives at most $3n$, impossible.

An outsider touching two classes must therefore touch classes $i,i+2$. Replace $v_i,v_{i+2}$ in the cycle by the two neighbors. In the new partition the outsider belongs to class $i+1$ and the old cycle vertices remain in their respective classes. Completeness forces membership in the original $A_{i+1}$, impossible.

There are fewer than $3n/8$ outsiders. Each thus touches exactly one class $i$. If it misses $v_i$, common neighbors with each of $v_i,v_{i\pm2}$ give three disjoint outsider sets exceeding $n/8$ each. Thus it touches $v_i$, and the same reasoning forces outsider groups touching $v_{i\pm2}$ of size $>n/8$. Iterating forces all five, impossible.

Every pentagon traverses all classes since five increments $\pm1$ summing to zero modulo five agree. Thus the count is bounded by $\prod |A_i|$, maximized by balancing. Lower degrees remain untreated.

[Unedited session](../../scale/raw/focusC.md)

### D · Connection to prior work · recall

I recall Lidický and Pfender's exact pentagon theorem, following the asymptotic results of Grzesik and independently Hatami, Hladký, Král’, Norine and Razborov. The exact statement I recall is that a balanced blow-up of the five-cycle maximizes the number of pentagons in a triangle-free graph on each fixed number of vertices, with an additional extremizer on eight vertices. This is the substantive external input and I do not independently prove it here.

To translate it, every pentagon of a triangle-free graph is induced since any chord would cut off a triangle. In the blow-up, projecting a five-cycle onto its part indices gives a closed five-step walk on the five-cycle. The steps are $\pm1$ modulo five. Their sum must be divisible by five and odd, hence equal to $5$ or $-5$. Thus the pentagon uses every part exactly once. Conversely every choice of one vertex in each part gives one pentagon up to rotation and reversal. The count is the product of the five part sizes. Moving one unit from a larger to a smaller part differing by at least two increases the product for positive sizes, so the balanced value is exactly $q^{5-r}(q+1)^r$. The asymptotic theorem alone would not justify this rounding.

[Unedited session](../../scale/raw/focusD.md)
