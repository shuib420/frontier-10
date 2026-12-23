"""Small independent boundary-grid check. Run with python3 check.py."""
from itertools import combinations
from math import isclose, sqrt


def bound(w, h, p, b):
    # p = twice the required area of each piece. b = length cap squared.
    candidates = []
    if b >= h*h:
        candidates.append(min(w/2, w/2 - p/(2*h) + sqrt(b - h*h)/2))
    if w > h and b >= w*w:
        candidates.append(sqrt(w*w/4 + (h - p/(2*w))**2))
    if b >= 2*p:
        if w == h:
            z = sqrt(p)
        else:
            z = max(p/w, 2*p/(sqrt(b+2*p) + sqrt(b-2*p)))
        if z <= h:
            candidates.append(sqrt(w*w/4 + (h-z)**2))
    return max(candidates, default=None)


def det(a, b):
    return a[0]*b[1] - a[1]*b[0]


def squared(a, b):
    return (a[0]-b[0])**2 + (a[1]-b[1])**2


def chords(w, h):
    # Walk the boundary once. Close each subpath by its chord and use
    # signed polygon area, without identifying which sides contain the ends.
    ring = ([(x, 0) for x in range(w)] + [(w, y) for y in range(h)]
            + [(w-x, h) for x in range(w)] + [(0, h-y) for y in range(h)])
    sums = [0]
    for a, b in zip(ring, ring[1:]):
        sums.append(sums[-1]+det(a, b))
    targets = [((w/2, 0), (w/2, h))]
    if w == h:
        targets.append(((0, h/2), (w, h/2)))
    for i, j in combinations(range(len(ring)), 2):
        a, b = ring[i], ring[j]
        area2 = sums[j] - sums[i] + det(b, a)
        p = min(area2, 2*w*h-area2)
        if p > 0:
            err2 = min(max(squared(a, u), squared(b, v))
                       for pair in targets for u, v in (pair, pair[::-1]))
            yield p, squared(a, b), err2


count = 0
for w in range(1, 11):
    for h in range(1, w+1):
        for p, b, err2 in chords(w, h):
            limit = bound(w, h, p, b)
            assert limit is not None and err2 <= limit**2 + 1e-9
            if p == w*h:
                assert b >= h*h and (err2 == 0) == (b == h*h)
            count += 1
print(count, "grid chords checked at their own area and length limits")

# Grid-attainable cases. The last column is the squared maximum error.
for w, h, p, b, want in [
    (20, 8, 128, 100, 25), (20, 8, 120, 400, 125),
    (10, 6, 24, 52, 29), (6, 6, 16, 36, 13),
    (6, 6, 36, 72, 9), (6, 6, 36, 36, 0),
    (6, 6, 9, 18, 18), (5, 4, 20, 25, 10.25),
]:
    best = max(d for area, length, d in chords(w, h) if area >= p and length <= b)
    assert best == want and isclose(bound(w, h, p, b)**2, want, abs_tol=1e-9)
    print(f"{w} by {h}, minimum area {p/2:g}, length^2 <= {b}, max error^2 = {best:g}")
assert bound(6, 6, 9, 17) is None
