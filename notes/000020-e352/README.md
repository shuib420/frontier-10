# 000020 · Prescribed area

[Study index](../../scale/README.md) · E352 · Research target

## What survived the first pass

Connectedness or sufficient density inside one rectangle allows additional arguments. Neither condition follows from the total area alone.

## Assigned question

Does some finite c>0 guarantee that every Lebesgue measurable subset of the Euclidean plane of area at least c contains the three vertices of a triangle of area one?

[Source](https://www.erdosproblems.com/352) · https://github.com/google-deepmind/formal-conjectures/blob/74ceaac195f51a0d17396ba0882964613a3050aa/FormalConjectures/ErdosProblems/352.lean#L37

https://github.com/teorth/erdosproblems/blob/8c7e3d57f3bfb070a10549d06c633df082e38017/data/problems.yaml — record 352 lists open, no formal proof or forum proof-claim count recorded. Formal Conjectures also marks the target as open. Sources may share information. No item-level independent survey at selection.

## Frozen responses

Only the section for this question is reproduced from each session. These are raw, fallible model outputs. The original file includes the full packet and timing. No discovery credit follows from a self-assessment.

### A · Direct argument · partial

One sufficient extra hypothesis is connectedness, and a weaker one is that the orthogonal projection onto the normal of some near-diameter chord contains the interval between the extreme projected values, possibly omitting endpoints. For bounded $A$ of diameter $D>0$, choose $x,y\in A$ at distance $L>D/2$. If the normal projection is an interval, and area one is absent, every point has distance at most $2/L$ from the line $xy$. Otherwise the intermediate projected value at distance $2/L$ would give area one. The width along the line is at most $D$, so $|A|\le4D/L<8$. If $A$ is connected one may take $L\uparrow D$, giving $|A|\le4$. If $A$ is unbounded and connected, choose any two distinct points as base. The same argument traps the set in a strip. Positive area gives three noncollinear points, hence two nonparallel strips, whose bounded intersection contradicts unboundedness.

In general an exact necessary condition for avoidance is that, for every direction and every fiber at normal coordinate $s$ with longitudinal coordinates $B_s$, the positive differences $(B_s-B_s)\cap(0,\infty)$ avoid every $2/|t-s|$ with $t\ne s$ an occupied normal coordinate. This follows by taking the base on that fiber. Large area alone does not give interval projections by the argument above, so the disconnected case remains open here.

[Unedited session](../../scale/raw/focusA.md)

### B · Counterexample search · partial

Area strictly greater than four suffices for any connected measurable set. Given a base $x,y$ in the set, the signed area as the third vertex varies is a continuous real function attaining zero. Connectedness would force its range inside $(-1,1)$ if unit area were avoided. Consequently the set lies in a strip of width $4/|x-y|$. A positive-area set supplies two nonparallel bases, so their bounded strip intersection ensures finite diameter $D$. Its projection along any base has length at most $D$, giving area at most $4D/|x-y|$. Taking bases tending to diameter proves the claim. The same argument only needs interval projections in the normals of determined directions.

Conversely the open disk of area $4\pi/(3\sqrt3)$ avoids unit area, since the maximum inscribed triangle in its closure is equilateral and has area exactly one. To see this, a maximizing triangle in the closed disk has vertices on the circle by linearity in each vertex. The circumradius formula gives area $2r^2\sin A\sin B\sin C$, maximized at equal angles by log concavity. A global maximizing triangle cannot have an interior vertex since moving it normally to the opposite side increases area. Thus the open disk strictly avoids the maximum. The general measurable case lacks the interval step.

[Unedited session](../../scale/raw/focusB.md)

### C · Restriction · partial

Suppose a rectangle of side lengths $W,H$ contains a fraction $p>1/2$ of its area in the set, with $pWH>4/(2p-1)$. Then the required triangle exists. Work inside this rectangle in aligned coordinates. Choose $1/2<q<p$ sufficiently close to $p$ that $qWH>4/(2q-1)$.

By Fubini some measurable horizontal section $A$ at height $y$ has length $>qW$. The set of heights with measurable positive-length sections has measure at least $pH$ since section lengths are at most $W$. Hence some such height $z$ satisfies $|z-y|>qH/2$. Let $h=2/|z-y|$. If no two points of $A$ differ by $h$, the translates $A,A+h$ are disjoint inside an interval of length $W+h$. Then
$$
2qW<2|A|\le W+h<W+4/(qH),
$$
contrary to our choice. Two points separated by $h$ and any point of the section at $z$ give area one.

In particular this treats sets with arbitrarily fragmented sections at uniformly high density in a sufficiently large rectangle. Lebesgue differentiation supplies high density only at possibly tiny scales. The argument gives no universal bound for sets spread thinly over large regions.

[Unedited session](../../scale/raw/focusC.md)

### D · Connection to prior work · partial

A sufficient geometric condition is area strictly greater than four and an interval as the projection in at least one direction. In particular connectivity suffices with any fixed threshold greater than four. This uses only slicing.

Rotate so the vertical projection is an interval $I$. If its length $W$ is finite and positive, Fubini gives some horizontal slice of length strictly greater than $4/W$. Its diameter is at least its length, so there are two points in it with separation $s>4/W$. From the common height $h$ at least one end of $I$ is at distance at least $W/2$. In that direction the height at distance $2/s$ from $h$ lies strictly inside $I$. By the definition of projection a point of the set exists at this height. These three points form a triangle of area $s(2/s)/2=1$. For unbounded $I$ any positive-length slice works by moving toward an unbounded end. A zero-length projection cannot have positive area.

The same argument gives an upper bound $4m$ on the area of a triangle-avoiding set whose projection in some direction consists of at most $m$ intervals, by intersecting the set with each associated strip. This does not control arbitrary measurable sets. In particular positive measure of a projection alone does not ensure that the required displaced height belongs to it.

[Unedited session](../../scale/raw/focusD.md)
