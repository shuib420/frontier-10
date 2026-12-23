"""Exact checks of the two examples. Runs without input or external data."""
from itertools import combinations, product
from math import comb

def det(rows):
    if not rows:
        return 1
    return sum((-1)**j * x * det([r[:j] + r[j+1:] for r in rows[1:]])
               for j, x in enumerate(rows[0]))

def chambers(planes):
    # Last entry is right-hand side. At each triple intersection all
    # eight combinations of the incident signs occur in a small ball.
    assert all(det(list(q)) for q in combinations(planes, 4))
    out = set()
    for inds in combinations(range(len(planes)), 3):
        rows = [planes[i] for i in inds]
        a = [r[:3] for r in rows]
        den = det(a)
        assert den
        nums = [det([r[:j] + (r[3],) + r[j+1:3] for r in rows])
                for j in range(3)]
        signs = [(sum(x*y for x,y in zip(r,nums))-r[3]*den)*den > 0
                 for r in planes]
        for vals in product((False,True), repeat=3):
            for i, v in zip(inds, vals):
                signs[i] = v
            out.add(tuple(signs))
    assert len(out) == sum(comb(len(planes), j) for j in range(4))
    return out

def counts(regions, subset):
    internal, crossing = [], []
    for i in range(len(next(iter(regions)))):
        a = b = 0
        for s in subset:
            t = s[:i] + (not s[i],) + s[i+1:]
            a += t in subset
            b += t in regions - subset
        assert a % 2 == 0
        internal.append(a // 2)
        crossing.append(b)
    return internal, crossing

planes = [(1,0,0,0), (0,1,0,0), (0,0,1,0)]
planes += [(1,t,t*t,t**3) for t in (1,2,3)]
regions = chambers(planes)
subset = {s for s in regions if not any(s[3:])}
a,b = counts(regions, subset)
assert len(subset) == 8 and a[4] == 0 and a[4]+b[4] < 5
assert sum(b) >= 12
print('six planes', len(regions), len(subset), a, b, sum(b))
regions = chambers(planes[:3])
a,b = counts(regions, {s for s in regions if s[0]})
assert sum(b) == 4
print('three planes', len(regions), a, b, sum(b))
