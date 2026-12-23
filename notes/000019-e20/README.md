# 000019 · Uniform petals

[Study index](../../scale/README.md) · E20 · Research target

## What survived the first pass

An extra factorial survives the elementary induction. Restricting pairwise intersections changes the problem.

## Assigned question

For every integer k≥3 is there a constant C depending only on k such that any family of more than Cⁿ distinct n-element sets, n≥1, contains k members whose pairwise intersections are all the same set?

[Source](https://www.erdosproblems.com/20) · https://github.com/google-deepmind/formal-conjectures/blob/74ceaac195f51a0d17396ba0882964613a3050aa/FormalConjectures/ErdosProblems/20.lean#L53

https://github.com/teorth/erdosproblems/blob/8c7e3d57f3bfb070a10549d06c633df082e38017/data/problems.yaml — record 20 lists open, no formal proof or forum proof-claim count recorded. Formal Conjectures also marks the target as open. Sources may share information. No item-level independent survey at selection.

## Frozen responses

Only the section for this question is reproduced from each session. These are raw, fallible model outputs. The original file includes the full packet and timing. No discovery credit follows from a self-assessment.

### A · Direct argument · partial

The classical Erdős–Rado sunflower induction proves the explicit threshold $(k-1)^n n!$. For $n=1$, $k$ distinct singletons suffice. For larger $n$, take a maximal disjoint subfamily. If it contains at least $k$ sets they have common empty core. Otherwise its union has at most $n(k-1)$ elements and meets every set. Some element belongs to more than $(k-1)^{n-1}(n-1)!$ members. Deleting it from just these members preserves distinctness, and induction gives a sunflower that lifts on adding the element back to every petal set.

A related restriction yields the desired exponential estimate. If each nonempty residual family $\{A\setminus B:A\in\mathcal F,\ B\subseteq A\}$ for $|B|<n$ has a hitting set of size at most a fixed $D$, repeated branching on these transversals yields $|\mathcal F|\le D^n$. Indeed at depth $i$ each branch fixes an $i$-subset and its children still cover all members containing that subset. Each terminal leaf represents one member. Sunflower avoidance alone only supplies a transversal of size $(n-i)(k-1)$ by the elementary argument. I recall much stronger logarithmic-base results following Alweiss–Lovett–Wu–Zhang, but have no constant-base proof.

[Unedited session](../../scale/raw/focusA.md)

### B · Counterexample search · partial

The standard Erdős–Rado induction gives $n!(k-1)^n$. For a family avoiding the requested sunflower, a maximal pairwise disjoint subfamily has at most $k-1$ members. Their union meets every member. Some point belongs to at least a $1/(n(k-1))$ fraction, and deleting it from those members preserves distinctness and sunflower avoidance, since a common core would just regain that point. Induct from at most one empty set.

A lower obstruction can be amplified from any fixed uniformity. Given a sunflower-free family of $M$ sets of size $r$, take independent copies on $m$ disjoint grounds and all unions choosing one set per copy. In a sunflower of $k$ such unions, each coordinate must consist of identical sets or $k$ distinct sets forming a sunflower. Indeed a repeated set equals the local common intersection and all other sets contain it, forcing equality by uniformity. Thus every coordinate is constant, contradicting distinctness. This forces $C\ge M^{1/r}$, in particular $C\ge k-1$ from singletons. For $k=3$, five edges of a pentagon avoid three disjoint edges and three concurrent edges, yielding $C\ge\sqrt5$. I recall the stronger logarithmic-base bounds of Alweiss, Lovett, Wu and Zhang and subsequent improvements. None of these arguments supplies a constant base.

[Unedited session](../../scale/raw/focusB.md)

### C · Restriction · partial

Under the restriction that distinct members have intersections of size at most $t<n$, a sunflower-free family satisfies
$$
|\mathcal F|\le(k-1)^{t+1}\frac{n!}{(n-t)!}.
$$
This yields a constant to the $n$th power even when $t$ grows as $A n/\log n$ with fixed $A$ and $n\ge2$, since the factorial quotient is at most $n^t$.

For $t=0$ the members are disjoint, so at most $k-1$ occur. Otherwise take a maximal disjoint subfamily. It has fewer than $k$ members, and its union of size at most $(k-1)n$ hits every member. Some point occurs in at least $|\mathcal F|/((k-1)n)$ members for a nonempty family. Removing it from just these members preserves distinctness, reduces the intersection bound to $t-1$, and cannot produce a sunflower, since restoring that point would enlarge the common core. Induction proves the formula.

This is the classical Erdős–Rado argument with early termination. Taking $t=n-1$ brings back the factorial loss. I remember the stronger general logarithmic-base bound of Alweiss, Lovett, Wu and Zhang and subsequent refinements. The argument here does not give a constant base for unrestricted intersections.

[Unedited session](../../scale/raw/focusC.md)

### D · Connection to prior work · partial

A fragment argument in the spirit of the modern sunflower bounds (Alweiss–Lovett–Wu–Zhang and Rao) gives $(O(k\log(2n)))^n$. Here are details. Put $L=1+\lfloor\log_2 n\rfloor$, $p=1/(2kL)$ and $\kappa=1024/p$. Given more than $\kappa^n$ sets, choose a largest core $C$ contained in more than $\kappa^{n-|C|}$ members. Its size is below $n$. A uniform random remainder $S$ of a member containing it satisfies
$\Pr(F\subseteq S)\le\kappa^{-|F|}$ for nonempty $F$ by maximality.

For any current distribution on sets of size at most $r$ satisfying that inclusion bound with factor two, expose a fresh Bernoulli-$p$ subset $W$ of the ground set. For each current $S$ choose a smallest $F\subseteq S$ such that $W\cup F$ contains a support set. The probability over $S,W$ that $|F|>r/2$ is at most
$$2\cdot2^r(p\kappa)^{-r/2}\le2\cdot16^{-r}.$$
Indeed encode by $U=W\cup F$ and $F$. Minimality makes $F$ disjoint from $W$ and contained in every support set inside $U$, giving at most $2^r$ choices. Recover $W=U\setminus F$, whose probability is at most $p^{-|F|}$ times that of $U$, and charge originals containing $F$ by the inclusion bound.

Repeat with $r=n,\lfloor n/2\rfloor,\ldots,1$, discarding bad originals and replacing survivors by their fragments. Stop on losing half the original mass. Until then the normalized inclusion bound holds since fragments shrink. Expected total loss is at most $\sum_{r\ge1}2\cdot16^{-r}=2/15$, so by Markov success has probability at least $11/15$. On success an empty fragment certifies the union of exposures contains an original remainder by backward substitution.

This union has Bernoulli density at most $1/(2k)$. Independently color each element uniformly with one of $2k$ colors. By monotonicity each color class contains a remainder with probability at least $11/15$. The expected number of successful colors exceeds $k$, giving $k$ disjoint nonempty remainders. Restoring $C$ gives the sunflower. Removing the logarithm remains unresolved here.

[Unedited session](../../scale/raw/focusD.md)
