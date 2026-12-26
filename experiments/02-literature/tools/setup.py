from pathlib import Path
import random, json, hashlib, datetime
Q=[
("Maximum entropy of an independent sum","Let n,r be integers at least 3. For independent random variables X_i taking values in {0,…,r}, is the base-2 Shannon entropy of their sum maximized by the following configuration? The first n−1 variables each have probability 1/2 at 0 and r. The last has probability w/2 at each endpoint and (1−w)/(r−1) at each interior integer, where w=1/[1+(r−1)2^(H(B_{n−1})−H(B_n))], B_m~Binomial(m,1/2), and H is Shannon entropy in bits. No identical-distribution requirement."),
("Four-letter insertion","A finite word over {0,1,2,3} contains no consecutive block XX for any nonempty word X. Must it be possible to insert a single letter of that alphabet at some position (including before the first or after the last) and retain this property?"),
("Chamber boundary","For integers d≥3 take a finite arrangement of affine hyperplanes in real d-space in general position (any j≤d meet in dimension d−j and no d+1 meet). Its chambers are the connected components of the complement. Two chambers are adjacent if their closures share a facet. For any subset S of at most half the chambers, with |S|=sum_{i=0}^d binom(k,i) for a real k≥d−1, must at least sum_{i=0}^{d−1} binom(k,i) unordered adjacent pairs have exactly one endpoint in S? Here binom(k,i) is the falling factorial divided by i!."),
("Two colors of disks","Two finite families of closed Euclidean disks of arbitrary positive radii in the plane have the property that every disk in one meets every disk in the other. Must there exist at most four points that together meet every disk in at least one entire family?"),
("Wiggly permutations","For integer n≥1 keep those permutations of 1,…,2n in which, for every j=1,…,n, all entries between 2j−1 and 2j exceed 2j when 2j−1 comes first, and all entries between them are below 2j−1 when 2j comes first. For a kept permutation p let I(p) consist of the value pairs (a,b) with a>b and a before b. Join two kept permutations if their I sets are strictly nested and no kept permutation has an I set strictly between them. Must this undirected graph always have a path visiting each vertex exactly once?"),
("Tree reconstruction","For a finite unlabelled tree T take all its proper vertex colorings c by positive integers (neighbors receive different colors) and form X_T = sum_c product_{v in T} x_{c(v)} in commuting variables. Does X_T = X_U as formal series imply that T and U are isomorphic for every pair of finite trees?"),
("Monochromatic empty quadrilaterals","Does some N exist such that every set of at least N distinct points in the plane with no three collinear, colored with two colors, has four same-color points in strictly convex position whose convex hull contains no other point of the set, of either color?"),
("Inversions of 1324-avoiders","For fixed n≥1 let a_k count permutations p of 1,…,n with exactly k pairs i<j satisfying p_i>p_j and no indices i<j<r<s satisfying p_i<p_r<p_j<p_s. Must a_0,…,a_{n(n−1)/2} be weakly increasing up to some index and then weakly decreasing for every n?"),
("Union-closed families","In any finite family of distinct finite sets with nonempty union, if the union of every pair of members belongs to the family, must some element belong to at least half of the members?"),
("First return under opposite-color reinforcement","A walk starts at 0 with one white ball and no blue balls in an urn. Each step draw uniformly at random, replace the drawn ball and add one extra ball of the opposite color. Move +1 on a white draw and −1 on a blue draw. Is the expected time of the first return to 0 after time 0 finite, counting a nonreturn as infinite?"),
("Log-concavity on trees","Given any finite tree, let a_i be the number of i-element subsets of its vertices containing no two adjacent vertices. Must a_i² ≥ a_{i−1} a_{i+1} hold at every interior index of this sequence for every such tree?"),
("Random signs","Let a_1,…,a_n be any finite list of real numbers whose squares sum to 1. For independent uniformly random signs e_i in {−1,+1}, is the probability that |sum_i a_i e_i| ≤ 1 always at least 1/2?")
]
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
if __name__=='__main__':
 assert not Path('records/freeze.json').exists()
 ids=list('ABCDEFGHJKLM')
 random.Random(231226).shuffle(ids)
 roster=[]
 for n,(i,(short,q)) in enumerate(zip(ids,Q),1):
  d=Path('blind')/i
  d.mkdir(exist_ok=True)
  (d/'question.txt').write_text(q+'\n')
  roster.append({'id':i,'index':n,'label':short,'question':q,'control':n>10})
 Path('records/roster.json').write_text(json.dumps(roster,indent=2,ensure_ascii=False))
 items=[Path('PROTOCOL.md'),Path('tools/setup.py'),Path('records/roster.json'),Path('AUTHOR.md'),*sorted(Path('blind').glob('*/question.txt'))]
 Path('records/freeze.json').write_text(json.dumps({'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'sha256':{str(p):digest(p) for p in items}},indent=2))
 print([(r['id'],r['label']) for r in roster])
