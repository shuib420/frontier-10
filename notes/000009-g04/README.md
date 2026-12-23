# 000009 · Reconstruction from single-vertex deletions

[Study index](../../scale/README.md) · G04 · Research target

## What survived the first pass

Regular or disconnected graphs have special reconstruction arguments. The screening search also found an unverified claim about the general case. Keep this eligibility caveat in view.

## Assigned question

For a finite simple undirected graph G, form a multiset by deleting each vertex in turn along with its incident edges and recording the isomorphism class of the remaining graph once per deletion. If two such graphs on the same n ≥ 3 vertices have equal multisets, must they be isomorphic?

[Source](https://arxiv.org/pdf/2601.00620#page=2) · Aravind and Monikandan, §1, p. 2, definition of reconstruction and statement of RC immediately before the paragraph beginning with 1988.

Searched “graph reconstruction conjecture proof counterexample 2026 solved Kelly Ulam December general result”. https://arxiv.org/abs/2611.13728 addresses decks with two card types. https://mathdb.com/p/y033dcb44212/the-reconstruction-conjecture-for-finite-simple-graphs flags an unverified general proof claim. No accepted resolution located.

## Frozen responses

Only the section for this question is reproduced from each session. These are raw, fallible model outputs. The original file includes the full packet and timing. No discovery credit follows from a self-assessment.

### A · Direct argument · partial

The deck determines the edge count $m$ by summing card edge counts and dividing by $n-2$. Thus each card $H$ records the degree $m-e(H)$ of its missing vertex. More generally every induced count of a fixed $s$-vertex graph for $s<n$ is determined by summing its counts in cards and dividing by $n-s$. This is the induced version of Kelly's counting lemma.

A connected graph has at least two connected cards by deleting either of two leaves of a spanning tree. A disconnected graph has at most one, since connectivity after a deletion requires exactly two original components and removal of a singleton component. In the disconnected case recover multiplicities of connected components by descending order of size. From the induced count of each connected type subtract all contributions from already recovered larger components. The remainder counts components of that exact type since a connected copy cannot span components.

There is also direct reconstruction when the degree spread is at most one. Write the minimum degree as $d$, so all degrees are $d$ or $d+1$. If there is a vertex of degree $d$ whose neighbors all have degree $d$, its deletion gives exactly $d$ vertices of degree $d-1$. Conversely that observable card condition with missing degree $d$ forces precisely those neighbors, allowing unique reinsertion. This includes every regular graph. The mixed case without such a vertex lacks this identification, and I have no general solution to the Kelly–Ulam reconstruction conjecture.

[Unedited session](../../scale/raw/w1A.md)

### B · Counterexample search · partial

For the Kelly–Ulam reconstruction problem, disconnected graphs and graphs with disconnected complement cannot supply counterexamples. A connected graph has at least two connected cards, by removing leaves of a spanning tree. A disconnected graph has at most one connected card when $n\ge3$, since the deleted vertex must be an isolated component and all remaining vertices must form a single component. Thus the deck detects disconnectedness.

For every graph type $H$ on $h<n$ vertices the number $N(H)$ of induced copies is the sum of the respective counts in all cards divided by $n-h$, since each vertex subset inducing $H$ survives exactly that many deletions. For a disconnected graph, work downwards in size over connected $H$. Each copy lies wholly in a component. Subtract from $N(H)$ the total contributed by already recovered larger components, using each component's multiplicity. The remainder counts components isomorphic to $H$, because equal-sized connected components contribute only themselves and smaller ones cannot contribute. No component of order $n$ must be recovered. This proves reconstruction, including arbitrary repeated components.

Complementing every card gives the complement deck, proving the second assertion. This leaves graphs connected on both sides. In that case the single unknown component is too large for the counting identity, and I lack a way to recover it.

[Unedited session](../../scale/raw/w1B.md)

### C · Restriction · partial

For the graph reconstruction conjecture I recover all disconnected or regular graphs and a class with distinguishable degree groups. The deck determines $e(G)$ by summing card edge counts and dividing by $n-2$, hence determines each deleted degree by subtraction. It also determines the induced count of every graph $F$ of order $s<n$, by summing counts over cards and dividing by $n-s$.

Connected graphs have at least two connected cards, by deleting leaves of a spanning tree. Disconnected graphs have at most one, since only a singleton component can disappear and $n\ge3$. In the disconnected case recover multiplicities of connected component types descending in size. For each connected $F$ subtract from its induced count all occurrences within larger components already recovered. Each remaining occurrence is exactly one component. In the regular case reinsert the missing vertex adjacent precisely to vertices whose degrees dropped.

More generally suppose there is a degree $d$ such that after removing one occurrence of $d$ from the original degree multiset, no two distinct remaining degree values are consecutive. Select a card with deleted degree $d$. Each vertex of current degree $b$ had degree $b$ or $b+1$, and exactly one belongs to the remaining degree set. Join the reinserted vertex precisely to those of original degree $b+1$. This also handles arbitrary irregular degree sets with gaps of at least two. When consecutive degrees persist in every card's original population, this inference can be ambiguous. I have no general resolution.

[Unedited session](../../scale/raw/w1C.md)

### D · Connection to prior work · partial

For the Kelly–Ulam reconstruction problem a unique induced subgraph can serve as a common coordinate system. Here is a sufficient condition. Suppose $G$ contains an induced $H$ of order $h\le n-3$ occurring on just one vertex set. For each outside vertex $v$ take the orbit of $N(v)\cap H$ under $\operatorname{Aut}(H)$. Assume all these orbits are distinct, and that one can choose representatives of them in just one way up to a simultaneous automorphism. This last assumption holds in particular for asymmetric $H$.

By Kelly's counting lemma, multiplicities of any proper induced type on $j$ vertices are the sum of its counts across cards divided by $n-j$, since every occurrence survives precisely that many deletions. Thus uniqueness of $H$ transfers to any graph sharing the deck. In the counts for size $h+1$, keep types containing $H$. Each contains it uniquely, so the remaining vertex specifies an orbit intrinsically. The resulting list recovers all outside vertices and, by the simultaneous assumption, their attachments up to isomorphism. For size $h+2$, each retained type likewise specifies a pair of distinct orbit names together with the adjacency bit of those two vertices. Every pair occurs exactly once. This reconstructs all edges.

The assumption about simultaneous representatives matters because independently aligning different copies can change the incidences. This argument leaves graphs without a suitable unique subgraph or distinguishable outside vertices untreated.

[Unedited session](../../scale/raw/w1D.md)
