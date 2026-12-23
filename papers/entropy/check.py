"""Finite diagnostics. Signed grids, reflection with displaced centers, and local stability."""
from itertools import product,combinations_with_replacement
from math import comb,log2,fsum
def entropy(p):return -fsum(x*log2(x) for x in p if x>0)
def binom(m):return [comb(m,j)/2**m for j in range(m+1)]
def conv(x,y):
    z=[0.]*(len(x)+len(y)-1)
    for i,p in enumerate(x):
        for j,q in enumerate(y):z[i+j]+=p*q
    return z
def fold(inputs):
    p=[1.]
    for x in inputs:p=conv(p,x)
    return p
def test(inputs):
    n=len(inputs);r=len(inputs[0])-1
    h=entropy(binom(n));g=entropy(binom(n-1))
    z=2**h+(r-1)*2**g
    ref=[(2**(g if j%r else h)/z)*binom(n-int(j%r!=0))[j//r] for j in range(n*r+1)]
    p=fold(inputs)
    D=fsum(x*log2(x/y) for x,y in zip(p,ref) if x)
    mass=fsum(p[::r])
    allend=1.
    for x in inputs:allend*=x[0]+x[-1]
    loss=log2(z)-entropy(p)
    assert loss+1e-11>=D+(h-g)*(mass-allend)
    return loss
def signs(n):
    h=entropy(binom(n));g=entropy(binom(n-1))
    vectors=list(product([-1,1],repeat=n))
    count=0
    for c in combinations_with_replacement(range(5),n):
        total=0
        for eps in vectors:
            k,a=divmod(4*n+sum(x*y for x,y in zip(eps,c)),8)
            total+=-log2(binom(n-int(a!=0))[k])-(g if a else h)
            if not a and c[0]<4: total+=h-g
        assert total<=1e-10
        count+=1
    return count
def coin(r,a,b):
    return [(int(i==a)+int(i==b))/2 for i in range(r+1)]
if __name__=='__main__':
    if not __debug__:raise ValueError('Run without optimization')
    print('Signed multiset grids:',sum(signs(n) for n in range(3,9)))
    cases=0
    for r in range(3,9):
        pairs=[(a,b) for a in range(r+1) for b in range(a,r+1)]
        for a,b in pairs:
            for u,v in pairs:
                if a+b+u+v!=2*r:continue
                for j in range(r+1):
                    test([coin(r,a,b),coin(r,u,v),[.6*(i==j)+.4*(i==0) for i in range(r+1)]])
                    cases+=1
    print('Centered and shifted families:',cases)
    for r in [3,6,10]:
        n=4
        h=entropy(binom(n));g=entropy(binom(n-1));z=2**h+(r-1)*2**g
        w=2**h/z; v=2**g/z
        ratios=[]
        for j in [6,8,10,12]:
            t=2**-j
            d=test([coin(r,0,r)]*(n-1)+[[w/2-t]+[v]*(r-1)+[w/2+t]])
            ratios.append(d/t**2)
        assert abs(ratios[-2]/ratios[-1]-1)<1e-4
        print('r, loss/t^2:',r,ratios)
