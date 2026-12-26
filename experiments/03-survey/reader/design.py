from pathlib import Path
import random,json
d=Path(__file__).resolve().parent
titles={
'C01':['A quadratic lower bound on three-point lines with no four collinear','Almost every pair can share its line with a third point, with no four in line'],
'C02':['A half-mass bound for intervals of length three quarters in a normalized sign sum','No sliding window of width 0.75 can capture a majority of normalized sign sums'],
'C03':['A difference count comparison at a ground set to set size ratio of three','The full star loses the race for the most distinct set differences'],
'C04':['An exponential upper bound on the count of permutations avoiding three specified patterns','Three forbidden patterns cut factorial growth down to at most exponential'],
'C06':['A local upper bound on five-cycle counts in a triangle-free graph on 5q+2 vertices','No triangle-free graph on 5q+2 vertices can pack every vertex with pentagons beyond this bound']}
source={
'C01':'For each size there is a configuration with three colors, no four collinear and no same-color pair spanning a line containing only points of their color.',
'C02':'The absolute value of a variance-one random sign sum is at least 1/√7 with probability at least 1/2.',
'C03':'For fixed 2<c<4 and sufficiently large k with n=ck there is an intersecting k-uniform family with strictly more than ∑(i=0..k−1) binom(n−1,i) differences.',
'C04':'The exact generating function, including the empty permutation, is (3−x−√(1−6x+x²))/2.',
'C06':'The maximum total count of pentagons is the product of five integers as equal as possible with sum n, for n≥5.'}
C={r['id']:r for r in json.loads((d.parent/'sources/controls.json').read_text())}
def put(name,rows):
    with (d/(name+'.json')).open('x') as f: json.dump(rows,f,ensure_ascii=False,indent=2)
r=random.Random(241226);key={}
sets=[[0,0,1,1],[1,1,0,0],[0,1,0,1],[1,0,1,0],[0,1,1,0]]
r.shuffle(sets)
for j in range(4):
    entries={};reveal={};ids=list(titles);r.shuffle(ids)
    for i in ids:
        t='%08x'%r.getrandbits(32);arm=sets[list(titles).index(i)][j]
        entries[t]=[titles[i][arm],C[i]['weaker']]
        reveal[t]=[C[i]['status_check'],source[i],C[i]['implication']]
        key[t]=[j+1,i,arm]
    put(f'first{j+1}',entries); put(f'reveal{j+1}',reveal)
put('key',key)
