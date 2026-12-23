"""Direct small examples, no network, Python 3.9+. These are finite checks."""
from itertools import combinations as choose
from math import comb
from fractions import Fraction as F
def masks(n,k):
    return [sum(1<<i for i in b) for b in choose(range(n), k)]
def differences(n,k,keep,lo):
    family=[b for b in masks(n,k) if keep(b)]
    assert all(x&y for x,y in choose(family,2))
    dif={x&~y for x in family for y in family}
    old=sum(comb(n-1,j) for j in range(k))
    print('C03 (n,k), family size, number of differences, ceiling:',(n,k),len(family),len(dif),old)
    assert len(dif)>=lo>old
def lines(n):
    # Both cubic parametrizations reduced to modular conditions on the third index.
    for mode in [0,1]:
        color=lambda j: (3*j+1)//n if mode==0 else j%3
        for i,j in choose(range(n),2):
            if color(i)!=color(j):continue
            k=((-1 if mode==0 else 1)-i-j)%n
            assert color(k)!=color(i) and k not in [i,j]
def polynomial():
    # G05 Bernstein inequalities. Capture only polynomial arithmetic.
    f=[995,4545,9438,13077,10679,5910,0,0,0,1535,154]
    best=None
    for j in range(-8,4):
        x=lambda p:[(j*p[i]+(p[i-1] if i else 0))/8 for i in range(11)]
        p=[[F(1)]+[F(0)]*10];p.append(x(p[0]))
        for k in range(1,10):
            p.append([((2*k+3)*v-k*w)/(k+3) for v,w in zip(x(p[-1]),p[-2])])
        a=[sum(v*c for v,c in zip(row,f)) for row in zip(*p)]
        for h in range(11):
            b=sum(a[i]*comb(h,i)/comb(10,i) for i in range(h+1))
            best=max(best,b) if best is not None else b
    print('G05 maximum coefficient and implied integral cap:',best,sum(f)//f[0])
    assert best<0 and sum(f)//f[0]==46
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Assertions needed')
    for n in range(3,121,3):lines(n)
    print('C01 modular checks passed for 40 sizes in each construction.')
    differences(7,3,lambda a:a==14 or (a&1 and a&14),23)
    triples=[32|(1<<i)|(1<<((i+1)%5)) for i in range(5)]+[31^(1<<i)^(1<<((i+2)%5)) for i in range(5)]
    differences(14,6,lambda a:any(a&t==t for t in triples),2416)
    polynomial()
