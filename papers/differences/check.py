"""Integer checks for the Hilton--Milner transition and the triple census.

Python 3.10+, no third-party modules. The asymptotic proof uses no
computational result. The census enumerates triples directly.
"""
from collections import Counter
from itertools import combinations, permutations
from math import comb


def sets(n, k):
    return [sum(1 << i for i in x) for x in combinations(range(n), k)]


def differences(f):
    return len({a & ~b for a in f for b in f})


def hm(n, k):
    special = (1 << (k+1))-2
    return tuple(a for a in sets(n, k) if a == special or (a & 1 and a & special))


def gap(m, r):
    return comb(m, r)-sum(comb(m, i) for i in range(r))


def check_transition():
    for k in range(3, 101):
        r = k-1
        n0 = 4*k-(5 if k >= 7 else 4)
        assert gap(n0-k-2, r) < 0 < gap(n0-k-1, r)
        for a in (3, 4):
            m = 3*r-a
            correction = gap(m+3, r+1)-8*gap(m, r)
            denom = (r+1)*(m-r+1)*(m-r+2)
            num = -5*r*r+37*r-18 if a == 3 else 60*(r-1)
            assert correction*denom == num*comb(m, r)
    for k, n in [(3, 7), (3, 8), (4, 10), (4, 11), (4, 12), (5, 12)]:
        star = sum(comb(n-1, i) for i in range(k))
        assert differences(hm(n, k)) == star-gap(n-k-1, k-1)
    print("Transition recurrence and signs verified for k = 3 through 100")


def check_ties():
    for k in (3, 4, 5):
        n = 3*k-1  # m = 2r
        full = hm(n, k)
        top = differences(full)
        internal = tuple(a for a in full if a & 1 and a < 1 << (k+1))
        required = tuple(a for a in full if a not in internal)
        assert len(internal) == k
        for i in range(k+1):
            for chosen in combinations(internal, i):
                assert (differences(required+chosen) == top) == (i > 0)
        # One representative for every mixed type, by permutation symmetry.
        core = (1 << (k+1))-2
        for i in range(1, k-1):
            mixed = next(a for a in required if a & 1 and (a & core).bit_count() == i)
            assert differences(tuple(a for a in full if a != mixed)) < top
    print("All internal choices and mixed deletion types verified at m=2r for k=3,4,5")


def maximal_families(n):
    """Bron--Kerbosch search in the intersection graph."""
    triples = sets(n, 3)
    adj = [sum(1 << j for j, b in enumerate(triples) if a != b and a & b)
           for a in triples]

    def visit(p, x, chosen):
        if not p:
            if not x:
                yield tuple(sorted(chosen))
            return
        pivot = ((p | x) & -(p | x)).bit_length()-1
        todo = p & ~adj[pivot]
        while todo:
            v = todo & -todo
            i = v.bit_length()-1
            yield from visit(p & adj[i], x & adj[i], chosen+(triples[i],))
            p ^= v
            x |= v
            todo ^= v

    yield from visit((1 << len(triples))-1, 0, ())


def pair_covers(f, n):
    return [a for a in sets(n, 2) if all(a & b for b in f)]


def grow(f, n):
    covers = pair_covers(f, 7)
    return tuple(f)+tuple(a | (1 << j) for a in covers for j in range(7, n))


def orbit(f):
    masks = {a: [i for i in range(7) if a >> i & 1] for a in f}
    for p in permutations(1 << i for i in range(7)):
        yield tuple(sorted(sum(p[i] for i in masks[a]) for a in f))


def show(f):
    return " ".join("".join(str(i+1) for i in range(7) if a >> i & 1) for a in f)


def census():
    families = set(maximal_families(7))
    assert len(families) == 6127
    print("size, differences, covers, slope, orbit size")
    counts = Counter()
    while families:
        f = min(families)
        images = set(orbit(f))
        assert images <= families
        families -= images
        if len(f) == 15:
            assert differences(f) == 22 and len(images) == 7
            continue
        covers = pair_covers(f, 7)
        slope = 1+len({x for a in covers for x in range(7) if a >> x & 1}) if covers else 0
        d = differences(f)
        for n in range(8, 13):
            g = grow(f, n)
            assert set(g) == {a for a in sets(n, 3) if all(a & b for b in g)}
            assert pair_covers(g, n) == covers
            assert differences(g) == d+slope*(n-7)
        print(len(f), d, len(covers), slope, len(images))
        counts[(d, slope)] += 1
        if d == 26:
            print("Maximal representative", show(f))
            core = tuple(a for a in f if a < 16)
            other = tuple(a for a in f if a >= 16)
            assert len(core) == 4 and len(other) == 6
            for i in range(11):
                for subset in combinations(f, i):
                    assert (differences(subset) == 26) == (
                        set(other) <= set(subset) and i >= 8)
            print("All 1024 subfamilies verified")
        if slope == 5:
            assert tuple(sorted(hm(7, 3))) in images
    print(sorted(counts.items()))
    assert counts == {(16, 0): 1, (20, 4): 1, (21, 0): 1, (21, 3): 1,
                      (22, 0): 5, (22, 4): 1, (23, 3): 1, (23, 5): 1,
                      (24, 3): 1, (26, 0): 1}
    assert sum(counts.values()) == 14
    assert sum(c for (d, s), c in counts.items() if d == 26) == 1
    assert sum(c for (d, s), c in counts.items() if d+s == 28) == 1
    assert all(d+s <= 28 and s <= 5 for (d, s) in counts)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("This checker requires Python assertions")
    check_transition()
    check_ties()
    census()
