"""Rigorous mean enclosure. Python 3.8+, standard library, run with assertions enabled."""
from math import comb
from fractions import Fraction as Q
from math import factorial
def forward(N=16384,B=1024,scale=10**32):
    live = [0]*(B+2)
    live[1] = scale
    lower,upper = scale,scale
    lost = 0
    for n in range(1,N):
        mass=sum(live)
        lower+=mass
        upper+=mass+lost
        out=[0]*(B+2)
        for x in range(1+(n+1)%2, min(n,B)+1,2):
            p=live[x]
            if p:
                down=(p*((n+x)//2))//(n+1)
                up=(p*(1+(n-x)//2))//(n+1)
                lost+=p-down-up
                if x>1:out[x-1]+=down
                if x<B:out[x+1]+=up
                else:lost+=up
        live=out
    return lower,upper,lost,live

LOWER = [
    [0, 33557567353, -9971451083, 5467705014, -2998961964, 1396135697, -479916090, 103152787, -10146526],
    [0, 52487911957, -33383777461, 23378638150, -14659272092, 7389342211, -2665449200, 590519481, -59288571],
    [0, 49765809122, -48992180055, 43049580110, -31312365491, 17438600572, -6704957949, 1541536800, -157338833],
]

UPPER = [
    [0, 33565235879, -10000100000, 5573967218, -3234316773, 1713925950, -742905231, 233196599, -45358875, 4023771],
    [0, 52528386098, -33565235879, 24044526154, -16128100390, 9369907546, -4304201082, 1401360786, -279116205, 25170986],
    [0, 49819831209, -49294069325, 44481184750, -34969267880, 22792268607, -11340641672, 3887360980, -797569348, 72843394],
]

C=10**10 # denominator of coefficients
def positive(b,depth=0):
    """Bernstein form, subdivide at the midpoint with a common positive scale."""
    if min(b)>=0:
        return depth
    assert min(b[0],b[-1])>=0 and depth<20
    left,right=[],[]
    while b:
        left.append(b[0]<<(len(b)-1))
        right.append(b[-1]<<(len(b)-1))
        b=[x+y for x,y in zip(b,b[1:])]
    return max(positive(left,depth+1),positive(right[::-1],depth+1))

def certify(P,sign):
    """Check sign*(1+expected change of F) >= 0 on n>=16384, x>=1."""
    d=len(P[0])-1
    D=d+len(P)-1
    L=4*D+2
    coef=[[0]*(d+1) for _ in range(L+3)]
    def add(k,a,b,c):
        # Add 4 c y^k w^a q^b (1+s^2)^D (1-s^2)^D, stored with s-degree shifted by 2.
        u,v=D-a-b,D+b
        assert a>=-2 and min(u,v)>=0 and k>=0
        for r in range(u+1):
            for t in range(v+1):
                coef[a+2+2*(r+t)][k]+=c*2**(a+2)*comb(u,r)*comb(v,t)*(-1)**t
    add(0,0,0,C)
    for i,row in enumerate(P):
        assert row[0]==0
        for j,c in enumerate(row[1:],1):
            add(j,i-2,0,c)
            add(j,i-2,2-i-j,-c)
            for h in range(1,j+1):
                if h%2:
                    add(j-h+1,i+h-1,0,-c*comb(j,h))
                    add(j-h,i+h,0,c*comb(j,h))
                else:
                    add(j-h,i+h-2,0,c*comb(j,h))
    assert not any(coef[0]+coef[1])
    # Substitute s=t/256, y=z/(1-z), multiply by (1-z)^d.
    # Convert to Bernstein basis in t,z. Positive factors L! d! 256^L omitted from denominators.
    depth=0
    for b in range(L+1):
        B=[0]*(d+1)
        for a in range(b+1):
            factor=sign*comb(b,a)*factorial(a)*factorial(L-a)*256**(L-a)
            for j,c in enumerate(coef[2+a]):
                B[j]+=factor*c*factorial(j)*factorial(d-j)
        depth=max(depth,positive(B))
    return depth

def tail(P,sign,lost,live):
    # E F(N,X_N), charging all lost mass at the worst absolute value on [0,N].
    return sum(Q(c*sum(p*x**j for x,p in enumerate(live))-sign*abs(c)*lost*16384**j,
                 C*Q(128)**(i+j-2)) for i,row in enumerate(P) for j,c in enumerate(row) if c)

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError("Run without -O to enable certificate checks")
    print("maximum subdivision depths",certify(LOWER,1),certify(UPPER,-1))
    lo,hi,lost,live=forward()
    print("truncated numerators and missing mass numerator",lo,hi,lost)
    L=(lo+tail(LOWER,1,lost,live))/10**32
    U=(hi+tail(UPPER,-1,lost,live))/10**32
    print("full mean bounds in units of 10^(-10)",L*10**10//1,-(-U*10**10//1))
    assert Q(1032025,100000)<L<U<Q(1032029,100000)
