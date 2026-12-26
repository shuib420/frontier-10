"""Checks the rational derivative certificate and one small example only."""
from fractions import Fraction as Q
from itertools import combinations
from math import log2

def upper(i, n):
    l, r = Q(i,n), Q(i+1,n)
    return (-Q(1375,1000)/r**3 + Q(742,1000)/l**2 + Q(24,10)/l
            -Q(2204,1000)/(1-l)**4 + Q(2837,1000)/(1-r)**3
            +Q(1059,1000)/(1-r)**2 + Q(24,10)/(1-r)
            +12/(1+l)**4 + 4/(1+l)**3)

# On the two end intervals multiply by x^3 or (1-x)^4.
n = 4096
d = Q(1,n)
assert -Q(1375,1000)+d+3*d**2+40*d**3 < 0
assert -Q(2204,1000)+3*d+2*d**2+3*d**3+30*d**4 < 0
u = max(upper(i,n) for i in range(1,n-1))
print("largest upper bound, interior",float(u))
assert u<0
family = (0,3,5,6,7)
assert all(a|b in family for a,b in combinations(family,2))
print("frequencies", [sum(bool(a & (1<<i)) for a in family) for i in range(3)])
counts = [sum(a|b == c for a in family for b in family) for c in family]
print("ordered union counts",counts)
print("union entropy",sum(p/25*log2(25/p) for p in counts))
