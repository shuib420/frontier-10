# 000003 · Counting double covers by circuits

[Study index](../../scale/README.md) · G08 · Research target

## What survived the first pass

The formulas for two- and three-edge cuts in A, B and C already appear as Observations 12 and 13 in [the source paper](https://arxiv.org/pdf/2303.10615#page=5). D gives the three-edge version. The unrestricted counting question remains.

## Assigned question

Let G be a finite connected simple undirected graph on n vertices with every vertex of degree three, remaining connected after deletion of any one edge. A circuit is a connected subgraph with every vertex of degree two. Are there at least 2^(n/2−1) distinct multisets of circuits covering every edge exactly twice, counting multiplicities? Compare circuits by their edge sets in G without identifying them under graph symmetries.

[Source](https://arxiv.org/pdf/2303.10615#page=2) · Hušek and Šámal, p. 2, Conjecture 5 and Definitions 6–7, restricted to connected simple graphs.

Searched “2026 proof exponentially many circuit double covers conjecture 2 n/2-1 cubic graphs Lovász bridgeless”. https://arxiv.org/abs/2607.24724 reports this bound for 3-edge-colorable graphs. General existence of a cover leaves the sharp count unresolved in the sources found.

## Frozen responses

Only the section for this question is reproduced from each session. These are raw, fallible model outputs. The original file includes the full packet and timing. No discovery credit follows from a self-assessment.

### A · Direct argument · partial

Write $N(G)$ for the count. In any cover the three incident edge pairs at each vertex occur exactly once each. Indeed if their multiplicities are $a,b,c$, all three pairwise sums equal two. Thus no circuit repeats.

Take disjoint bridgeless cubic graphs $G_1,G_2$, delete one edge in each and match the two pairs of exposed ends by two new edges. Then
$$N(G)=2N(G_1)N(G_2).$$
Every circuit crossing the cut uses both cut edges, so exactly two cross. Cutting both circuits gives on each side two simple paths joining the exposed ends. Closing them with the deleted edge reconstructs a cover. Conversely, cutting open the two circuits through each deleted edge and matching the resulting paths in either bijection gives simple crossing circuits. These two choices give distinct multisets since the two paths on each side differ already at their first edge. This proves the formula, preserving the proposed bound under this composition.

Replacing a vertex by a triangle also doubles the count. The three crossing circuits pair up the three external edges in each possible way once, by the same pair equations. They contract to a cover. Each crossing can route directly or via the third triangle vertex. If $q$ routes are indirect and $b$ copies of the internal triangle occur, internal length gives $3+q+3b=6$. Thus either all direct with the triangle, or all indirect without it, and both work. Starting with $K_4$, whose four triangles and whose three quadrilaterals give two covers, these operations prove the inequality on an infinite class. I recall the exponential cycle double cover conjecture. I lack the bound on cores without these reductions.

[Unedited session](../../scale/raw/w1A.md)

### B · Counterexample search · partial

Write $N(G)$ for the number in the question. From disjoint bridgeless cubic graphs $G_i$ delete one edge $a_ib_i$ each and insert $a_1a_2,b_1b_2$. The resulting simple cubic graph is connected and bridgeless. The new edges lie on a cycle, and old cycles using a deleted edge can be rerouted via the other side. Then
$$N(G)=2N(G_1)N(G_2).$$

At every cubic vertex each pair of incident edges occurs exactly once among the circuits, by solving the three pair-sum equations with right side two. Hence no circuit repeats. Exactly two circuits cross the new cut, since a crossing uses both cut edges. Restricting each to each side gives a simple path that closes with the deleted edge. Together with the internal circuits these recover a cover on each side. Conversely each pair of covers permits exactly two pairings between their paths. Both give covers by simple circuits, and the path pairings are recoverable since the paths differ already at their first edges. This proves the formula without symmetry factors.

On $K_4$ lengths must sum to twelve, so there are either four triangles or three quadrilaterals. Each option uses all circuits of its length and works. Thus repeated joins of $K_4$ attain exactly $2^{n/2-1}$ by induction. Any violation would also propagate under joining with $K_4$.
There is another exact join. Delete a vertex from each graph and match their three neighbors across sides. Each remainder is connected since a cubic cut vertex would force a bridge. Every old cycle through the vertex can again be rerouted through the other remainder, and each new edge lies on a cycle using another matched edge. Crossing circuits use two of the three cut edges. Since each cut edge appears twice, each pair occurs once. Close each restricted path through the deleted vertex on its side. Conversely the pair rule at the deleted vertices forces a unique matching of crossing paths, giving $N(G)=N(G_1)N(G_2)$. The target multiplies exactly since two vertices disappeared. These stress tests leave the exponential cycle double cover conjecture open for graphs without such decompositions.

[Unedited session](../../scale/raw/w1B.md)

### C · Restriction · partial

Write $N(G)$ for the requested count. In the cycle double cover setting there are exact composition laws. Take disjoint connected simple bridgeless cubic graphs $G_1,G_2$. Delete one vertex in each and join the three exposed neighbors across by any matching. Then $N(G)=N(G_1)N(G_2)$. Alternatively delete one edge in each and match the exposed endpoints across. Then $N(G)=2N(G_1)N(G_2)$.

Indeed a circuit crossing either cut uses exactly two distinct cut edges. For the three-edge cut, if $x_{ij}$ counts circuits using pair $i,j$, each sum $x_{ij}+x_{ik}=2$, hence every pair occurs once. Closing each side's paths through its deleted vertex recovers covers, and the inverse splices paths uniquely by pair. For the two-edge cut there are two crossing circuits. Closing on each side by the deleted edge again recovers covers. The two paths on each side are distinct since in a cubic graph the three incident edge pairs at any vertex each occur once by the same equations. Thus both bijections of paths give distinct circuit multisets, recoverable by restriction. Splicing gives simple circuits since the sides are disjoint. The outputs remain connected and bridgeless as the pieces stay connected after deletion (a cubic cut vertex would imply a bridge) and every edge lies on a cycle by rerouting through the opposite piece.

Both formulas preserve the asserted lower bound, by vertex counts. Starting with $K_4$ gives equality throughout: its covers are the four triangles or three quadrangles, since $3a+4b=12$ and no circuit repeats. I lack the general bound for pieces without these decompositions.

[Unedited session](../../scale/raw/w1C.md)

### D · Connection to prior work · partial

For the counting version of the cycle double cover conjecture, there is exact multiplicativity across a three-edge cut whose edges have distinct endpoints on each side and whose shores are connected. Collapse each shore in turn to a single vertex, obtaining $G_1,G_2$. Both remain simple cubic and bridgeless (a bridge would lift to a bridge). Writing $F$ for the count, I get $F(G)=F(G_1)F(G_2)$.

At a vertex every pair of incident edges occurs together exactly once, by solving the three pair-sum equations with right side two. In particular no circuit is repeated. A circuit meets the cut evenly and thus in zero or two edges. The same pair-sum equations on cut edges give exactly one crossing circuit of each pair type. Restrict those circuits to each shore and close their paths through the collapsed vertex, retaining internal circuits. Conversely split circuits at each collapsed vertex and match paths by their unique common cut pair. Each match is a simple circuit since its two paths lie in disjoint shores. The two operations are inverse even with labeled edges and unordered covers.

As $n_1+n_2=n+2$, the proposed bound multiplies exactly. For $K_4$ there are just two covers, the four triangles and the three quadrilaterals. Indeed $3a+4b=12$ for their respective numbers, with no repetitions. Hence equality holds throughout the family formed by successive replacements of a cubic vertex by a triangle with one old incident edge at each new vertex, starting at $K_4$. The opposite shore is connected since a bridgeless cubic graph has no cut vertex (some component would have just one incident edge to it). This does not handle graphs without such cuts.

[Unedited session](../../scale/raw/w1D.md)
