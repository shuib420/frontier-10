"""Check two weights directly from all spanning forests of one tree."""
from collections import Counter
from fractions import Fraction
from math import comb

# Marks 0,1,2 have counts 2,4,6. The center is 3. Subdivision is 4.
edges = [(0, 4), (4, 3), (1, 3), (2, 3)]
for vertex, count in enumerate((2, 4, 6)):
    for _ in range(count):
        edges.append((vertex, len(edges) + 1))
n = len(edges) + 1
forests = Counter()
for mask in range(1 << len(edges)):
    parent = list(range(n))
    def root(x):
        while parent[x] != x:
            x = parent[x]
        return x
    for i, (a, b) in enumerate(edges):
        if mask & (1 << i):
            parent[root(a)] = root(b)
    parts = Counter(root(x) for x in range(n))
    forests[tuple(sorted(parts.values()))] += 1
assert sum(forests.values()) == 65536
L = forests[1, n - 1]
m = n - L
assert (L, m) == (12, 5)

# Expand each u factor by choosing a deficit from its maximum z index.
poly = Counter()
def expand(parts, deficit, mono, coef):
    if not parts:
        if deficit == 0:
            poly[tuple(sorted(mono))] += coef
        return
    top = parts[0] - 1
    for d in range(min(deficit, top) + 1):
        j = top - d
        expand(parts[1:], deficit - d, mono + ([j] if j else []),
               coef * (-1)**d * comb(top, d))

for parts, mult in forests.items():
    for weight in (L, L + 1):
        expand(parts, n - len(parts) - weight, [], mult)

groups = [(2, 4, 6), (6, 6), (4, 8), (2, 10)]
C, B, R = [], [], []
for g in groups:
    raised = {tuple(sorted(g[:i] + (val+1,) + g[i+1:]))
              for i, val in enumerate(g)}
    C.append(poly[g])
    B.append(sum(poly[t] for t in raised))
    R.append(Fraction(-B[-1], C[-1]) - (m - len(g)))
assert C == [2, -1, -1, -1] and B == [-7, 3, 3, 4]
dist = [1 + R[0] - x for x in R[1:]]
assert dist == [Fraction(k, 2) for k in (5, 5, 3)]
print('C', C, 'B', B, 'distances', *dist)
