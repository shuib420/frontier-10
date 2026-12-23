"""Two independent enumerations for small cubes, plus the profile calculation."""
from itertools import product
from math import sqrt
def transpose(s):return (s&9)|((s&2)<<1)|((s&4)>>1)
def allowed(m,s):
    u=v=1
    for i in range(m):
        a=(s>>(2*(i%2)))&1
        b=(s>>(2*(i%2)+1))&1
        u,v=a*u+v,u+b*v
    return u+v
def formula(p,q):
    f=[allowed(q,s) for s in range(16)]
    for i in [1,2,4,8]:
        for s in range(16):
            if s&i:f[s]-=f[s^i]
    assert min(f)>=0 and sum(f)==2**(q+1)
    return sum(f[s]*allowed(p,15^transpose(s)) for s in range(16))
def direct(p,q):
    return sum(all(not(A[j]==A[j+1]==i%2 and B[i]==B[i+1]==j%2)
                   for i in range(p) for j in range(q))
               for A in product(range(2),repeat=q+1)
               for B in product(range(2),repeat=p+1))
def all_graphs(p,q):
    # Enumerate all invariant binary edge sets, including suboptimal ones.
    # Orbit labels derived by scanning vertices, without forcing alternating phases.
    variables={}
    def edge(x,k):
        key=k>=p,(x&((1<<p)-1)).bit_count(),(x>>p).bit_count()
        return 1<<variables.setdefault(key,len(variables))
    weights=[]
    faces=set()
    for x in range(1<<(p+q)):
        for i in range(p+q):
            if x>>i&1:continue
            a=edge(x,i);weights.append(a)
            for j in range(i):
                if x>>j&1:continue
                faces.add(a|edge(x,j)|edge(x^(1<<i),j)|edge(x^(1<<j),i))
    best=-1;count=0
    for s in range(1<<len(variables)):
        if any(s&f==f for f in faces):continue
        k=sum(bool(s&t) for t in weights)
        if k>best:best=k;count=0
        if k==best:count+=1
    return best,count
def spectral(s):
    a,b,c,d=[s>>j&1 for j in range(4)]
    t=2+a*c+b*d
    det=(1-a*b)*(1-c*d)
    return (t+sqrt(t*t-4*det))/2
if __name__=='__main__':
    if not __debug__:raise ValueError('assertions required')
    for p,q in [(2,2),(2,3)]:
        top,num=all_graphs(p,q)
        assert top==(p+q)*2**(p+q-2) and num==formula(p,q)
        print('All invariant graphs',p,q,top,num)
    for p in range(2,8):
        for q in range(2,8):assert direct(p,q)==formula(p,q)
    for p in list(range(2,11))+[20,40,100]:
        value=formula(p,p)
        print(p,value,round(value**(1/p),6))
    rates=[spectral(s)*spectral(15^transpose(s)) for s in range(16)]
    assert abs(max(rates)-3-sqrt(5))<1e-10
    assert [i for i,v in enumerate(rates) if v==max(rates)]==[3,5,10,12]
    print('All 16 profile products:',rates)

    # Compare the refined leading expression to the exact counts, using integers.
    a,b=1,1
    fib=[0,a,b]
    for i in range(3,104):fib.append(fib[-1]+fib[-2])
    for m in [4,10,40,99,100]:
        main=4*((1<<(m//2))+(1<<((m+1)//2)))*fib[m+3]
        print('m, residual / 2^m:',m,(formula(m,m)-main)/(1<<m))
