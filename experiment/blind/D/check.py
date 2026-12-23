"""Finite tests only. The proof for unbounded n is in body.md."""
from itertools import combinations, permutations


# (i,) denotes C_i.  (i,j) denotes D_ij.
def template(k):
    if k == 1:
        return [(0,), (0, 0)]
    if k == 2:
        return [(0,), (1,), (1, 1), (0, 1), (0, 0)]
    r = k - 2
    path = template(r)
    strip = ([(i, r) for i in reversed(range(r))]
             + [(i, r+1) for i in range(r+1)])
    if k % 2:
        return path + strip + [(r, r), (r,), (r+1,), (r+1, r+1)]
    cycle = strip + [(r+1, r+1), (r+1,), (r,), (r, r)]
    a, b = (0, r-1), (1, r-1)
    i, j = sorted([path.index(a), path.index(b)])
    assert j == i + 1
    t = cycle.index((0, r))
    detour = cycle[t:] + cycle[:t]
    assert detour[-1] == (1, r)
    if path[i] == b:
        detour.reverse()
    return path[:j] + detour + path[j:]


def visit(n):
    if not n:
        yield ()
        return
    a, b = 2*n-1, 2*n
    right = descending = False
    for p in visit(n-1):
        slots = [i for i in range(len(p)+1)
                 if not any(x % 2 == 0 and x-1 in p[i:] for x in p[:i])]
        path = template(len(slots))
        if descending:
            path.reverse()
        if right ^ (descending and len(slots) % 2 == 1):
            slots.reverse()
        for v in path:
            i, j = sorted((slots[v[0]], slots[v[-1]]))
            if len(v) == 1:
                yield p[:i] + (a, b) + p[i:]
            else:
                yield p[:i] + (b,) + p[i:j] + (a,) + p[j:]
        descending = not descending
        right ^= bool(len(slots) % 2)


def kept(p):
    for a in range(1, len(p), 2):
        i, j = p.index(a), p.index(a+1)
        if any(x <= a+1 for x in p[i+1:j]) or any(x >= a for x in p[j+1:i]):
            return False
    return True


def inversions(p):
    return frozenset((a, b) for a, b in combinations(p, 2) if a > b)


for n in range(1, 5):
    path = list(visit(n))
    full = {p for p in permutations(range(1, 2*n+1)) if kept(p)}
    assert len(path) == len(full) and set(path) == full
    inv = list(map(inversions, path))
    by_size = {}
    for s in inv:
        by_size.setdefault(len(s), []).append(s)
    for x, y in zip(inv, inv[1:]):
        lo, hi = sorted((x, y), key=len)
        assert lo < hi
        assert not any(lo < z < hi for j in range(len(lo)+1, len(hi))
                       for z in by_size.get(j, ()))
    print(n, len(path), "vertices, all steps verified")
    if n == 2:
        print(" ".join("".join(map(str, p)) for p in path))
