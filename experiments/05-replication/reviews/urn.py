"""Fresh stdlib verification from the manuscript tables."""
from fractions import Fraction as F
from math import comb
from pathlib import Path
import re

manuscript = Path(__file__).resolve().parents[3] / 'papers/01-urn/main.tex'
rows = [line.rstrip().rstrip(chr(92)).rstrip().split(' & ', 1) for line in
        manuscript.read_text().splitlines() if re.match(r'^[1-9] & ', line)]
coeff = [[], []]
for j, row in rows:
    for side in (0, 1):
        vals = row.split(' & ')[3*side:3*side+3]
        if '--' not in vals:
            coeff[side].append(list(map(int, vals)))
assert list(map(len, coeff)) == [8, 9]
scale = 10**10

def sign_test(table, sign):
    d = len(table)
    D = d+2
    L = 4*D+2
    def sample(s):
        w, q = F(2*s, 1+s*s), F(1-s*s, 1+s*s)
        ans = [F(scale)] + [F(0)]*d
        for j, col in enumerate(table, 1):
            for i, c in enumerate(col):
                k = c*w**(i-2)
                ans[j] -= k*q**(2-i-j)
                for h in range(j+1):
                    a = k*comb(j,h)*w**h
                    if h%2:
                        ans[j-h] += a*w*w
                        ans[j-h+1] -= a*w
                    else:
                        ans[j-h] += a
        return [a*4*sign*(1-s**4)**D for a in ans]
    tab = [sample(s) for s in range(2,L+3)]
    mon = [[F(0)]*(d+1) for _ in range(L+1)]
    base = [F(1)]
    for k in range(L+1):
        for r,v in enumerate(base):
            for j,u in enumerate(tab[0]):
                mon[r][j] += v*u
        tab = [[z-y for z,y in zip(b,a)] for a,b in zip(tab,tab[1:])]
        base = [(a-(k+2)*b)/(k+1) for a,b in zip([F(0)]+base,base+[F(0)])]
    # The only possible pole after clearing (1 +/- s^2) is s^-2.
    # Three further evaluations make the interpolant identity exact, even with that pole.
    for s in [L+3,L+4,L+5]:
        assert [sum(s**r*mon[r][j] for r in range(L+1)) for j in range(d+1)] == sample(s)
    def test(v, level=0):
        if min(v)>=0:
            return level
        assert level<7
        left,right=[],[]
        while v:
            left.append(v[0])
            right.append(v[-1])
            v=[(a+b)/2 for a,b in zip(v,v[1:])]
        return max(test(left,level+1),test(right[::-1],level+1))
    levels=[]
    for b in range(L+1):
        v=[sum(F(comb(b,r),comb(L,r)*256**r)*mon[r][j] for r in range(b+1))/comb(d,j) for j in range(d+1)]
        levels.append(test(v))
    return max(levels)

for table,sign in zip(coeff,[1,-1]):
    print('max subdivision depth', sign_test(table,sign),flush=True)
N, cap, unit = 16384, 1024, 10**32
mass = [0]*(cap+1)
mass[1]=unit
lo=unit
gap=loss=0
for n in range(1,N):
    lo+=sum(mass)
    gap+=loss
    nxt=[0]*(cap+1)
    for x in range(1+(n%2==0),min(n,cap)+1,2):
        v=mass[x]
        dn=v*(n+x)//(2*n+2)
        up=v*(n+2-x)//(2*n+2)
        loss+=v-up-dn
        if x>1:
            nxt[x-1]+=dn
        if x<cap:
            nxt[x+1]+=up
        else:
            loss+=up
    mass=nxt
print('A_N', float(F(lo,unit)), 'lost units',loss)
for side,table in enumerate(coeff):
    def value(x,absolute=False):
        return sum((abs(c) if absolute else c)*F(128)**(2-i)*F(x,128)**j for j,col in enumerate(table,1) for i,c in enumerate(col))/scale
    numerator=lo+sum(m*value(x) for x,m in enumerate(mass) if m)
    correction=loss*value(N,True)
    bound=(numerator+(gap+correction if side else -correction))/unit
    print('endpoint',float(bound))
    assert bound > F(1032025,100000) if not side else bound < F(1032029,100000)
