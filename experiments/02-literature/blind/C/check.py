"""Small exact checks only. These cannot settle unimodality at arbitrary n."""
from itertools import combinations, permutations
from math import isqrt


def distribution(n):
    four = tuple(combinations(range(n), 4))
    two = tuple(combinations(range(n), 2))
    a = [0] * (len(two) + 1)
    for p in permutations(range(n)):
        if any(p[i] < p[r] < p[j] < p[s] for i, j, r, s in four):
            continue
        a[sum(p[i] > p[j] for i, j in two)] += 1
    return a


def bipartitions(limit):
    c = [1] + [0] * limit
    for j in range(1, limit+1):
        for color in range(2):
            for k in range(j, limit+1):
                c[k] += c[k-j]
    return c


c = bipartitions(300)
for k in range(1, len(c)):
    length = 1 + isqrt(4*k - 1)
    assert 4*length*(c[k] - c[k-1]) >= 3*c[k]
    assert 4*length*c[k] >= 3*sum(c[:k+1])
    for width in range(1, k+1):
        assert k*c[k] >= width**2*c[k-width]

for n in range(1, 9):
    a = distribution(n)
    peak = a.index(max(a))
    assert a[:peak+1] == sorted(a[:peak+1])
    assert a[peak:] == sorted(a[peak:], reverse=True)
    for k in range(1, n):
        assert a[k] >= a[k-1] + int(n >= 4)
    for m in range(len(a)-1):
        assert (n-1-3*m)*a[-1-m] <= (m+1)*a[-2-m]
    print(n, a)

n = 5_000_000
d = n // 5
t = (4*n*n - 1).bit_length()
k = (d // t)**2 // 4
assert t*(1 + isqrt(4*k-1)) <= d
length = 1 + isqrt(4*k-1)
assert 4**t >= 16*n**4
assert 9*4**t > 48*length*k + 32*length**2*n*n
print("Arithmetic of the large example only:", n, d, t, k)
