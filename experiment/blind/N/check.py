"""Finite recurrence and a geometric 32-point example. Python 3.9."""
from math import comb
from itertools import combinations

m = 6
D = {}
for c in range(1, m + 1):
    for h in range(1, m + 1):
        v = comb(c+h-2, c-1)
        if c+h > m+1:
            v = sum(comb(m-1, i) for i in range(m-h, c))
        D[c,h] = v
        splits = [D[a,h]+D[c,b] for a in range(1,c)
                  for b in range(1,h) if a+b <= m]
        assert v == max([1]+splits)
        if c+h <= 8:
            assert v == comb(c+h-2,c-1)
    print([D[c,h] for h in range(1,m+1)])

def orient(p,q,r):
    return (q[0]-p[0])*(r[1]-p[1])-(r[0]-p[0])*(q[1]-p[1])

def build(c,h):
    if min(c,h)==1:
        return [(0,0)]
    a = c-1
    b = min(h-1,m-a)
    L = build(a,h)
    R = build(c,b)
    offset = 1+(len(L)+len(R)+1)*max(y for x,y in L+R)
    R = [(x+len(L), y+offset) for x,y in R]
    assert all(orient(p,q,r)>0 for p,q in combinations(L,2) for r in R)
    assert all(orient(p,q,r)<0 for q,r in combinations(R,2) for p in L)
    return L+R

P = build(6,6)
assert len(P)==32
# A convex polygon with extreme indices i,j has two opposite chains.
# For each i, track chain length by the last two indices k,j.
largest = 0
for i in range(len(P)-1):
    ends = []
    for sign in (1,-1):
        lengths = {}
        best = {}
        for j in range(i+1,len(P)):
            lengths[i,j] = best[j] = 2
            for k in range(i+1,j):
                lengths[k,j] = 1 + max(
                    (lengths[t,k] for t in range(i,k)
                     if (t,k) in lengths and
                     sign*orient(P[t],P[k],P[j])>0), default=-1)
                if not lengths[k,j]:
                    del lengths[k,j]
                else:
                    best[j] = max(best[j],lengths[k,j])
        ends.append(best)
    largest=max(largest,max(ends[0][j]+ends[1][j]-2 for j in ends[0]))
print("Maximum convex size in example:",largest)
assert largest==6
