"""Directed integer rounding. All thrown-away probability remains in a single
error account. The final interval uses the proved bound in item A.
"""
N = 128**2
B = 1024
scale = 10**32
live = [0]*(B+2)
live[1] = scale
lower,upper = scale,scale # h(0)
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
# U(N) <= mu <= U(N)*exp(8/128) <= U(N)/(1-1/16).
print("time cutoff",N,"space cutoff",B)
print("denominator",scale,"U lower numerator",lower,"upper numerator",upper)
print("outward rounded U", lower*10000//scale,"to",-(-upper*10000//scale),"in units of .0001")
print("outward rounded mean",lower*100//scale,"to",-(-upper*16*100//(15*scale)),"in units of .01")
assert 10000*(upper-lower)<scale
