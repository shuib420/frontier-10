from itertools import combinations, product

def orient(a, b, c):
    return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])

blocks = [[(1000*i+t, 1000000*i*i+(-1)**t*(100+t*t))
           for t in range(10)] for i in range(3)]
points = sum(blocks, [])
assert all(orient(*triple) for triple in combinations(points, 3))
for i, u in enumerate(blocks):
    for j, v in enumerate(blocks):
        if i != j:
            assert len({orient(a,b,c)>0 for a,b in combinations(u,2) for c in v}) == 1
assert len({orient(*triple)>0 for triple in product(*blocks)}) == 1

def hull(q):
    def half(seq):
        stack = []
        for x in seq:
            while len(stack)>1 and orient(stack[-2], stack[-1], x)<0:
                stack.pop()
            stack.append(x)
        return stack[:-1]
    return half(q)+half(reversed(q))

for q in combinations(points,4):
    if len({(p[0]+p[0]//1000)%2 for p in q})!=1:
        continue
    h = hull(q)
    if len(h)==4 and not any(all(orient(a,b,p)>0 for a,b in zip(h,h[1:]+h[:1]))
                             for p in points if p not in q):
        print('Empty monochromatic quadrilateral', h)
        break
else:
    raise AssertionError('No witness')
