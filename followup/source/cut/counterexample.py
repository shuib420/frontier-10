"""Coordinator's exact replay of A's counterexample. Does not replace A's continuum argument."""
from fractions import Fraction as F
from itertools import permutations
def dist2(x,y):return sum((a-b)**2 for a,b in zip(x,y))
def costs(u,v):
 ends=((u,0),(0,v))
 return tuple(max(dist2(a,b) for a,b in zip(ends,order)) for order in permutations(((5,0),(5,4))))
# L^2=10, p=2A=3. The draft gives z=max(3/10,6/(4+2))=1.
assert 10<4**2<10**2
z=max(F(3,10),F(6,4+2));claim=25+(4-z)**2
assert claim==34 and costs(3,1)==(34,26) and costs(F(3,2),2)==(29,29)
print('Draft maximum squared:',claim)
print('Pairing costs squared at (3,1):',*costs(3,1))
print('Pairing costs squared at (1.5,2):',*costs(F(3,2),2))
# Enumerate exact grid points, both pairings. Grid does not prove the continuous optimum.
allowed=[(F(i,50),F(j,50)) for i in range(1,159) for j in range(1,159)
         if i*j>=7500 and i*i+j*j<=25000]
best=max(min(costs(x,y)) for x,y in allowed)
assert best==29
print('Feasible grid points:',len(allowed),'grid maximum squared:',best)
