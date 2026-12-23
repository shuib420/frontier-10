# 000008 · Six colors at a forbidden distance

[Study index](../../scale/README.md) · G03 · Research target

## What survived the first pass

Finite-subgraph compactness and a restriction on regular hexagonal tilings leave the arbitrary six-color question open here.

## Assigned question

Is there a function c from the whole Euclidean plane to {1,2,3,4,5,6} such that c(x) ≠ c(y) whenever the Euclidean distance between x and y is 1? No regularity is imposed on c.

[Source](https://arxiv.org/pdf/1804.02385#page=1) · De Grey, §1, p. 1, opening question on the minimum number of colors. Here the decision threshold is six.

Searched “2026 hadwiger nelson problem chromatic number plane 7 lower bound proof six-colorable December”. https://teorth.github.io/optimizationproblems/constants/27a.html records seven colors as sufficient and a formalized, unrefereed lower bound of six. https://www.sciencedirect.com/science/article/abs/pii/S0012365X26003456 imposes map restrictions for its seven-color lower bounds. No unrestricted decision located.

## Frozen responses

Only the section for this question is reproduced from each session. These are raw, fallible model outputs. The original file includes the full packet and timing. No discovery credit follows from a self-assessment.

### A · Direct argument · partial

An unrestricted coloring with six colors exists exactly when every finite subset admits one. Give the six colors the discrete topology. The product over the plane is compact by Tychonoff, and the requirement on each pair is clopen. Finite colorability gives the finite intersection property on these requirements, proving sufficiency. This is the de Bruijn–Erdős compactness argument and requires no measurability.

For comparison one can color with seven directly. Tile by regular hexagons of circumradius $r$ where $1/(\sqrt{21}-2)<r<1/2$. Assign boundary ties to any incident cell. Write centers as $iu+jv$ in a triangular lattice basis of length $\sqrt3r$ and angle $60^\circ$. Use color $i+3j$ modulo seven. For a nonzero same-color displacement of indices $(a,b)$, the positive integer $a^2+ab+b^2$ vanishes modulo seven by $a\equiv-3b$. Hence the center separation is at least $\sqrt{21}r$, and even the closest possible points in distinct such cells are more than one unit apart. The within-cell diameter is below one.

In fact these hexagons cannot be colored individually with just six colors. A center and its six neighbors are pairwise separated by distances $D\in[\sqrt3r,2\sqrt3r]$. The open incircles of any two cells realize unit distance since $D-\sqrt3r<1<D+\sqrt3r$. Thus these seven cells need distinct colors.

I recall de Grey's finite five-chromatic lower bound. The compactness criterion still requires either a finite witness against six or a uniform finite coloring argument. The seven-color lattice construction gives neither.

[Unedited session](../../scale/raw/w1A.md)

### B · Counterexample search · partial

The standard seven-color hexagon construction for Hadwiger–Nelson uses a triangular lattice of centers with basis vectors of length $d$ meeting at $60^\circ$, where $1/(\sqrt7-2/\sqrt3)<d<\sqrt3/2$. Assign every point to a nearest center, breaking ties arbitrarily. The perpendicular bisectors to the six neighboring centers bound a hexagon of circumradius $d/\sqrt3$. Color center $(i,j)$ in lattice coordinates by $i+3j\pmod7$. For equal colors the difference $(a,b)$ satisfies $a^2+ab+b^2\equiv0\pmod7$ by substitution. Distinct such centers are at least $d\sqrt7$ apart. Thus same-cell distances are below one, and same-color distances across cells exceed one.

There is a precise six-color obstruction for this construction if one insists that the closed radius-$d/\sqrt3$ disks around like-colored centers have mutual gap greater than one. A center and its six neighbors have pairwise center distances at most $2d$, and $2d-2d/\sqrt3<1$. All seven must therefore differ under that rule. This does not exclude exploiting the actual shapes or other partitions. I recall de Grey's lower bound of five, without reproducing it. Neither that result nor this calculation rules out unrestricted six-colorings or supplies one.

[Unedited session](../../scale/raw/w1B.md)

### C · Restriction · partial

For the Hadwiger–Nelson problem I get a restriction on regular hexagon schemes. Take a regular hexagon tiling of side $s<1/2$ with a single color on each open tile. If $s>1/(2\sqrt3)$, seven colors are necessary. Indeed the central tile and its six neighbors have pairwise center distances $d\in\{\sqrt3s,3s,2\sqrt3s\}$. Each contains an open disk of radius $\sqrt3s/2$. For all these distances $|d-1|<\sqrt3s$, using $\sqrt3s>1/2$ and $\sqrt3s<1$. Thus points on the center line in the two disks can be chosen at distance one. Boundary conventions cannot help.

Seven suffice for $1/(\sqrt{21}-2)<s<1/2$. Index centers on a triangular lattice with basis angle $60^\circ$ and length $\sqrt3s$. Color $(a,b)$ by $a+3b\pmod7$. Equal colors give differences $(p,q)$ satisfying $p^2+pq+q^2\equiv0\pmod7$, hence distinct same-color centers are at least $\sqrt{21}s$ apart. Tile diameters are below one and distinct same-color tiles are separated by at least $(\sqrt{21}-2)s>1$. Assign boundary points to any incident tile. This obstruction leaves arbitrary six-colorings undecided, even general tilings.

[Unedited session](../../scale/raw/w1C.md)

### D · Connection to prior work · partial

The de Bruijn–Erdős compactness criterion makes a negative answer equivalent to a finite unit-distance graph requiring seven colors. Indeed take the compact product $\{1,\ldots,6\}^{\mathbb R^2}$ of finite discrete spaces. Each edge constraint is closed, and finite collections can be satisfied whenever the finite induced graphs are colorable. The finite intersection property then gives a coloring without measurability assumptions.

One can even restrict a search for a negative certificate to real algebraic coordinates. For a fixed finite graph, realization by distinct points with prescribed edges of squared length one is an existential formula over the rationals using squared distances and strict inequalities. By quantifier elimination for real closed fields it has the same truth value over the real algebraic numbers and the reals. Extra edges cannot destroy an obstruction.

For comparison the standard seven-color construction follows by taking the triangular lattice with basis $u,v$ of length $4/5$ at angle $60^\circ$. Assign each point to a nearest lattice point, breaking ties arbitrarily, and color $iu+jv$ by $i+3j\pmod 7$. A cell lies within radius $4/(5\sqrt3)$ by equilateral triangulation. Same-color distinct centers have $i^2+ij+j^2$ for their index difference divisible by seven, hence distance at least $4\sqrt7/5$. Cell diameter is below one and the intercell gap exceeds one. I recall de Grey's five-color lower bound. Neither that result nor the algebraic reduction decides six.

[Unedited session](../../scale/raw/w1D.md)
