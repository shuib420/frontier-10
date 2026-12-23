"""Finite checks for the free-shell construction. Only Python's standard library is used."""
from math import ceil, exp, floor, fsum, log, pi, sqrt

def fisher(k, step):
    # Radius s in R^3 gives output radial density
    # q(r) = r/s * [phi(r-s)-phi(r+s)]. The score has length |q'/q-2/r|.
    h = 1 / sqrt(log(k))
    weights = [min(i, k+1-i)**2 for i in range(1, k+1)]
    total = sum(weights)
    mixture = [((k+i)*h, p / (total * sqrt(2*pi))) for i,p in enumerate(weights, 1)]
    cutoff = 11
    lo, hi = max(0, (k+1)*h - cutoff), 2*k*h + cutoff
    def integrands(r):
        first = max(0, ceil((r-cutoff)/h)-k-1)
        last = min(k, floor((r+cutoff)/h)-k)
        g = gp = w = wp = 0.0
        for s,p in mixture[first:last]:
            u, v = r-s, r+s
            a,b = p*exp(-0.5*u*u), p*exp(-0.5*v*v)
            g += a
            gp -= u*a
            w += (a-b)/s
            wp += (v*b-u*a)/s
        return g, gp*gp/g, r*w, (r*wp-w)**2/(r*w)
    def scalar(x):
        a = [(x-s,p*exp(-0.5*(x-s)**2)) for s,p in mixture if s-x <= cutoff]
        g = fsum(v for u,v in a)
        return g, fsum(u*v for u,v in a)**2/g if g else 0.0
    n = ceil((hi-lo)/step)
    dr = (hi-lo)/n
    values = [dr*fsum(col) for col in zip(*(integrands(lo+(j+0.5)*dr) for j in range(n)))]
    if lo == 0:
        neg = [dr*fsum(col) for col in zip(*(scalar(-(j+0.5)*dr) for j in range(ceil(cutoff/dr))))]
        values[0] += neg[0]
        values[1] += neg[1]
    assert max(abs(values[j]-1) for j in [0,2]) < 1e-9
    return [values[j]*(k*h)**2 for j in [1,3]]

if __name__ == "__main__":
    print("K   scaled I(g)   scaled I(3D)   maximum mesh change")
    for k in (3, 8, 32, 128, 512, 2048):
        coarse, fine = (fisher(k, step) for step in (1/16,1/32))
        print(k, *(f"{x:.8f}" for x in fine), f"{max(abs(x-y) for x,y in zip(coarse,fine)):.3g}")
