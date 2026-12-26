# 000011 · Alternating extreme labels on a deepest branch

[Survey index](../../README.md) · G07 · Research target

## What survived the first pass

Some binary tree families admit explicit labelings. Finite size checks cannot show the required path condition for all trees.

[Paper 07 · Tree labelings](../../../../papers/07-trees/)

## Assigned question

Let T be any finite rooted tree on n vertices in which each vertex has zero or two children. Must there be a bijection f from its vertices to {0,…,n−1} such that all edge differences |f(u)−f(v)| are distinct and some longest path v₀,…,vₕ from the root to a leaf satisfies f(v₂ⱼ)=j and f(v₂ⱼ₊₁)=n−1−j wherever those indices occur?

[Source](https://arxiv.org/abs/2607.12597) · Dumitru and Nacu, abstract, question for full binary trees beginning “For full binary trees”, with the pattern starting at the root.

Searched “Graceful trees alternating extremes pinned spine full binary tree conjecture disproof counterexample 2026” and “site:arxiv.org "full binary trees" "pinned-spine" after:2026-08-01”. The source reports checks through 23 vertices. https://arxiv.org/abs/2611.01340 permits enlargement of the tree. No subsequent resolution located.

## Frozen responses

Only the section for this question is reproduced from each session. These are raw, fallible model outputs. The original file includes the full packet and timing. No discovery credit follows from a self-assessment.

### A · Direct argument · partial

For the full binary tree whose internal vertices form a chain starting at the root, the prescribed path works at every height $h$. Here $n=2h+1$. Give the path its requested labels and give the spare child of each path vertex at depth $i<h$ the label
$$s_{2j}=h-j,\qquad s_{2j+1}=h+1+j.$$
The spare labels exhaust the middle interval $[\lceil(h+1)/2\rceil,2h-\lfloor(h+1)/2\rfloor]$ (for $h=0$ it is empty). The edge to the spare child has difference $h-i$, while the path differences descend from $2h$ through $h+1$.

For a general chosen path of positive length there is a constraint on extending this idea. Write $r=n-h-1$. The remaining labels form a consecutive interval of size $r$, hence difference $r$ must occur at a spare-child attachment. If the spare child at depth $i$ receives label $x$ then necessarily $x=r+i/2$ for even $i$, or $x=h-(i-1)/2$ for odd $i$, to realize this difference. Thus only a prescribed set of positions may initiate a descending construction. An edge internal to a hanging subtree can realize $r-1$ only by taking both endpoints of the middle interval. I do not know how to allocate these labels when several hanging subtrees branch. This is stronger than the ordinary graceful tree conjecture of Ringel and Kotzig.

[Unedited session](../../raw/w1A.md)

### B · Counterexample search · partial

The extreme tree with all internal vertices on the prescribed path always works. Write $n=2h+1$, where $h$ is its height, and $r=\lfloor h/2\rfloor$. The singleton is trivial. Give the spine the required labels. Its differences are $2h,2h-1,\ldots,h+1$. Its unused labels are $r+p$, $1\le p\le h$. For the extra leaf at each even spine index $2j<h$, its difference is $u+p$ with $u=r-j$. At each odd index $2j+1<h$ its difference is $u+(h+1-p)$ with $u=h-r-1-j$.

If $h=2r$, the even group has offsets $1,\dots,r$, the odd group $0,\dots,r-1$. If $h=2r+1$, the groups have offsets $0,\dots,r$ and $1,\dots,r$ respectively. In the group beginning at one set the variable part ($p$ or $h+1-p$) equal to $u$, and in the group beginning at zero set it equal to $u+1$. This takes disjoint initial and terminal blocks of $p$ exhausting all labels. The resulting differences are precisely all evens and all odds in $[1,h]$.

As a separate diagnostic I found witnesses through 29 vertices by recursively forming unordered pairs of full subtrees of each possible size, trying deepest spines and backtracking over unused labels with distinct unused differences. This is computational evidence only. The graceful tree conjecture is related, but would not supply these forced labels. Branching off the spine introduces extra internal edges unhandled here.

[Unedited session](../../raw/w1B.md)

### C · Restriction · partial

I recall the graceful tree conjecture. Here are explicit constructions with the additional path constraint. Write $u_i$ for the child of $v_i$ other than $v_{i+1}$, for $0\le i<h$. Use the requested spine labels, which consume differences $n-1$ through $n-h$.

If every $u_i$ is a leaf, $n=2h+1$. Give $u_{2j}$ label $h-j$ and $u_{2j+1}$ label $h+1+j$. Together they fill the interval from $\lfloor h/2\rfloor+1$ to $2h-\lceil h/2\rceil$, and the differences at $v_i u_i$ are $h-i$. The singleton is immediate.

Also suppose $h\ge2$ and only $u_{h-2}$ is internal among these side children, with two leaves. Then $n=2h+3$. Label $u_0,u_1$ by $h+2,h+1$, respectively. For $j\ge1$ give $u_{2j},u_{2j+1}$ the labels $h+1-j,h+2+j$ whenever present. This fills a contiguous block. The differences are $h+2,h+1$ and then $h+1-i$ for $2\le i<h$, leaving $h,1$.

For $h=2$ the remaining labels $2,5$ work. For $h=3$ replace the side labels by $4,3,2$ in order and use $6,5$ on the two children of $u_1$. The five differences are $4,5,1,3,2$. For $h=2p\ge4$, the side block runs from $p+2$ to $3p+1$ and $u_{h-2}$ has label $p+2$. The two unused labels $p+1,3p+2$ work. For $h=2p+1\ge5$, the block runs from $p+2$ to $3p+2$, with $u_{h-2}$ labeled $3p+2$. Use $p+1,3p+3$. These are longest spines. This does not cover unrestricted side trees.

[Unedited session](../../raw/w1C.md)

### D · Connection to prior work · partial

The forced edges use exactly the top $h$ differences. This reduces the graceful-labeling problem to a smaller assignment with prescribed attachment labels. For trees with just a single chain of internal vertices, $n=2h+1$. Label the extra child of $v_{2j}$ by $h-j$, and that of $v_{2j+1}$ by $h+1+j$, for indices below $h$. These fill the remaining interval once, with differences $h-i$ at parent $v_i$. The singleton is immediate.

I also checked every shape through 21 vertices by the following reproducible recursion. Generate unordered trees of size $n$ by all pairs of generated trees with positive odd sizes summing to $n-1$, using a leaf at size one and discarding mirror duplicates. The numbers passing for odd sizes 1 through 21 were $1,1,1,2,3,6,11,23,46,98,207$, all shapes. For each longest branch, initialize a queue $Q$ with each off-branch subtree and the prescribed label of its parent. Let $U$ be unused labels and $D=\{1,\ldots,n-h-1\}$. Accept if any branch succeeds.

```
solve(Q,U,D):
    if Q empty: return true
    (tree,x),rest = head(Q),tail(Q)
    for y in U:
        d = abs(y-x)
        if d in D and solve(rest + [(child,y) for child in tree.children],
                            U minus {y}, D minus {d}): return true
    return false
```

Each step allocates one vertex and its one incoming edge, so the recursion is exhaustive. The graceful tree conjecture alone would give no branch prescription. A general extension argument remains missing.

[Unedited session](../../raw/w1D.md)
