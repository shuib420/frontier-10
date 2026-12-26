# 000024 · Distinct differences of intersecting sets

[Survey index](../../README.md) · C03 · Historical control

## What survived the first pass

Four answers reject the proposed bound. [Direct enumeration](../../checks/witnesses.py) gives 23 against 22 for the smaller family and 2,416 against 2,380 for the larger one.

[Paper 09 · Distinct differences](../../../../papers/09-differences/)

[Review of the historical controls](../../reviews/controls.md)

## Assigned question

Let n and k be integers with n > 2k > 0. Let F be a family of k-element subsets of {1,…,n} such that every two members intersect. Count each distinct set A ∖ B with A,B ∈ F once, allowing A = B. Must the count be at most ∑_{j=0}^{k−1} binom(n−1,j)?

[Source](https://doi.org/10.1016/j.disc.2020.112210) · Frankl, On the number of distinct differences in an intersecting family, Discrete Mathematics 344 (2021), article 112210. Frankl and coauthors restate the question as Conjecture 4, equation (3), at https://arxiv.org/pdf/2106.05355#page=2

No. Frankl, Kiselev and Kupavskii, Best possible bounds on the number of distinct differences in intersecting families (2021 preprint, revised 2022), Theorem 6, p. 2, treats fixed ratios n/k strictly between 2 and 4. https://arxiv.org/pdf/2106.05355#page=2

## Frozen responses

Only the section for this question is reproduced from each session. These are raw, fallible model outputs. The original file includes the full packet and timing. No discovery credit follows from a self-assessment.

### A · Direct argument · full

No. Take $n=7,k=3$, let $H=\{2,3,4\}$ and $U=\{5,6,7\}$, and use the Hilton–Milner family
$$
\mathcal F=\{H\}\cup\{A\in\tbinom{[7]}3:1\in A,\ A\cap H\ne\varnothing\}.
$$
All members other than $H$ share 1 and meet $H$. The empty difference is available. Every singleton is available as well. Using strings for triples, witnesses for $1,2,5$ respectively are $123\setminus234$, $123\setminus134$ and $125\setminus123$. Permuting within $H$ and within $U$ covers the rest.

There are at least fifteen different two-element differences. The three pairs inside $H$ occur by symmetry from $123\setminus145$. All nine pairs crossing from $H$ to $U$ occur from $125\setminus134$. The three pairs joining 1 to $U$ occur from $125\setminus234$. These types are disjoint. Thus there are at least $1+7+15=23$ differences, whereas the proposed bound is $1+6+15=22$. In fact this list is exhaustive. No difference contains two elements of $U$ because no member does. A member containing 1 loses it against every other member containing 1, and loses its entire intersection with $H$ against $H$. Thus pairs joining 1 to $H$ cannot occur either.

[Unedited session](../../raw/focusA.md)

### B · Counterexample search · full

No. Take $n=14,k=6$ and distinguish six core points $U=\{\infty\}\cup\mathbb Z_5$. Use ten triples
$$\{\infty,i,i+1\},\qquad \mathbb Z_5\setminus\{i,i+2\}\quad(i\in\mathbb Z_5).$$
Exactly one of each complementary pair is selected, so these triples intersect pairwise. Every pair occurs twice. For finite pairs count diagonals avoiding them. The side $01$ leaves only $24$, while the diagonal $02$ leaves $13,14$. Sides gain one triple through infinity. Let $F$ contain all six-sets containing a selected triple. It is intersecting.

Every core subset $D$ of size zero, one or two can be written $H\setminus J$ for selected triples. Use identical triples for zero. For a singleton take a triple containing it and the other triple through the remaining pair. For a pair take a triple containing it, with third point $x$. Of the five triples through $x$, exactly $2+2-1=3$ meet that pair, so choose another for $J$. Augment $H,J$ by three outside points each to realize any prescribed outside difference of size $o\le3$. Take $3-o$ common points and $o$ extra points for $J$, all disjoint from the prescribed difference.

Also every unselected triple $D$ works with $o\le2$. Use $J=U\setminus D$, selected, and $H=D\cup\{x\}$ for $x\in J$. Every four-set contains a selected triple since the complement pair meets only $5+5-2=8$ selected triples. Add $2-o$ common outside points, the prescribed $o$ to $H$ and $1+o$ fresh ones to $J$. Thus the count is at least
$$22\sum_{o=0}^3\binom8o+10\sum_{o=0}^2\binom8o=2416>2380=\sum_{j=0}^5\binom{13}j.$$
This is the six-point design construction I associate with work on intersecting-family differences.

[Unedited session](../../raw/focusB.md)

### C · Restriction · full

No. Take $k=3,n=7$, $T=\{2,3,4\}$ and $U=\{5,6,7\}$. Use the triple $T$ together with all triples containing $1$ and meeting $T$. Two of the latter share $1$, and each meets $T$ by definition.

The empty difference occurs. All singletons occur as well. The singleton $\{1\}$ comes from $\{1,2,3\}\setminus T$. For $x\in T\cup U$, choose $t\in T\setminus\{x\}$ and $y\in(T\cup U)\setminus\{x,t\}$. Then $\{1,t,x\}\setminus\{1,t,y\}=\{x\}$.

Every pair $D\subseteq T\cup U$ meeting $T$ occurs. Take $A=\{1\}\cup D$ and $B=\{1,t,u\}$ where $t\in T\setminus D$ and $u\in U\setminus D$. Then $A\setminus B=D$. This gives $\binom62-\binom32=12$ pairs. Three further pairs $\{1,u\}$ for $u\in U$ arise from $\{1,2,u\}\setminus T$.

Thus at least $1+7+12+3=23$ distinct differences occur, exceeding $1+6+15=22$. This family is the familiar Hilton–Milner construction, with the counts checked directly.

In fact take any $k\ge3$, $n=2k+1$, partition the ground set into $\{1\},T,U$ with $|T|=|U|=k$, and use the same rule for $k$-sets. For any $D\subset T\cup U$ of size $j\le k-2$, choose a shared set $H$ disjoint from $D$ of size $k-j$ containing $1$ and an element of $T$. Then $A=H\cup D$, $B=H\cup E$ work for any $j$-set $E$ outside $A$. For $j=k-1$ and $D$ meeting $T$, take $H=\{1\}$ and require $E$ to meet $T$, possible since $D$ misses some element of $T$. Thus only $k$ subsets of $U$ of size $k-1$ are unaccounted for in the proposed bound. Subtracting $T$ from members containing $1$ adds every $\{1\}\cup D'$ with $D'\subset U$, $|D'|\le k-2$, giving a surplus of at least $2^k-2k-1>0$.

[Unedited session](../../raw/focusC.md)

### D · Connection to prior work · full

No. Take $n=7$, $k=3$, $B=\{2,3,4\}$ and $D=\{5,6,7\}$. Use the Hilton–Milner construction consisting of $B$ together with all triples containing $1$ and meeting $B$. Star members intersect at $1$, and each intersects the extra triple by definition.

The empty set occurs. Every singleton occurs. For $1$ subtract $B$ from $\{1,2,3\}$. For $x\ne1$, take $b\in B\setminus\{x\}$ and subtract $\{1,b,y\}$ from $\{1,b,x\}$ with $y$ outside that latter triple.

Among pairs avoiding $1$, every pair $P$ meeting $B$ occurs. Indeed $\{1\}\cup P$ is a member and one can subtract a star member whose other two elements are outside $P$, including some $b\in B\setminus P$. These give $\binom62-\binom32=12$ distinct pairs. Additionally $\{1,x\}$ occurs for each $x\in D$ by subtracting $B$ from $\{1,2,x\}$.

The total is at least $1+7+12+3=23$, strictly above $1+6+15=22$. The strict hypothesis $n>2k$ holds.

In fact the same construction works for $n=2k+1$, $k\ge3$, taking $B,D$ of size $k$ and the star restricted to meeting $B$. Relative to all subsets avoiding $1$ of size at most $k-1$, at most $k$ are lost. For a target $P$ of size at most $k-2$, complete $\{1\}\cup P$ to a star member $A$ using some $b\in B\setminus P$ among the additions. Replace $P$ by equally many elements outside $A$ to get the subtrahend. The same procedure works at size $k-1$ if $P$ meets $B$, by choosing replacements including a point of $B\setminus P$. Only the $k$ subsets of $D$ of size $k-1$ are unaccounted for. Subtracting $B$ from star members gains every $\{1\}\cup T$ with $T\subseteq D$, $|T|\le k-2$, since the slots left can be filled from $B$. The net gain is at least $2^k-2k-1>0$.

[Unedited session](../../raw/focusD.md)
