"""Write two-stage, within-reader cards. Historical item data stay unchanged."""
from pathlib import Path
import csv,random,json,sys,re
here=Path(__file__).resolve().parent
base=here.parents[1]
sys.path.insert(0,str(here.parent/'budget'))
from run import schedule
def freeze(path,data):
    with path.open('x') as f:json.dump(data,f,ensure_ascii=False,indent=2)
def items():
    old=base/'03-survey/reader'
    data={}
    for row in csv.DictReader((base/'03-survey/responses.csv').open()):
        i=row['id']
        if i=='C01' or row['stage']!='answers':continue
        v=data.setdefault(i,{})
        r,k=row['reader'],row['key']
        title,v['claim']=json.loads((old/f'first{r}.json').read_text())[k]
        v[row['arm']]=title
        ref,v['statement'],v['bridge']=json.loads((old/f'reveal{r}.json').read_text())[k]
        v['source']=ref.split(',')[0].split('. ',1)[-1]+' '+re.search('[(]([0-9]{4})',ref)[1]
        v['type']='consequence'
    for i,lit,pitch,claim,ref,statement,bridge in [
      ('urn','Mean time to a tie in a two-color urn','Half the walks end on draw two. The average takes more than ten.',
       'Start with one white ball. Replace each uniformly drawn ball and add one of the opposite color. The mean first positive time when white and blue draw counts tie lies strictly between 10.32025 and 10.32029.',
       'Balaji and Mahmoud, 2026, §§4–5','The process returns almost surely. Reported simulation averages ranged between eight and twelve.',
       'Almost sure return concerns probability one. The expectation sums the survival probabilities over all times, including the tail beyond every finite run.'),
      ('walk','An upper bound for increasing subsequences of random walks','See the whole walk. Pick the best rising subsequence. There is still a ceiling.',
       'With independent identically distributed real increments of mean zero and finite positive variance, the expected longest weakly increasing subsequence among the first n positions is O(√n log²(2n)).',
       'Angel, Balka and Peres, arXiv 1407.2860, Theorems 1 and 2','An upper estimate has scale √n times exp(O(√(log n log log n))). A simple walk admits a lower estimate of order √n log n.',
       'For each fixed c>0, exp(c√(log n log log n)) / log² n tends to infinity. A lower estimate restricts the size of a possible upper estimate from below.'),
      ('radii','Occupied radii in bounded Gaussian mean estimation','Count the shells instead of the points and a logarithm appears',
       'In fixed dimension d≥2, observing a mean vector in a radius-R ball with independent standard Gaussian noise, a least favorable prior for squared error must occupy at least order R√log R distinct radii as R grows.',
       'Barletta and Dytso, 2026, Theorem 6 and §V','The vector lower bound on radii is linear in R. In dimension one the lower bound on the number of support points has an additional square root logarithm.',
       'A sphere of positive radius contains only two points in one dimension. In higher dimension a single sphere can contain infinitely many support points.'),
      ('lines','A bound on the size of line intersections in finite planes','Hit every line in the plane and halve the old leading constant',
       'Every finite projective plane of order q has a point set meeting each line in at least one and at most e log q − (log log q)/2 + O(1) points, with natural logarithms.',
       'Erdős, Silverman and Stein, 1983, p. 255','In arbitrary planes of sufficiently large order q one may use c log q as an upper bound, for each fixed c>2e.',
       'For fixed c>2e the difference between c log q and e log q − (log log q)/2 diverges. The order of growth in the two bounds is logarithmic.')]:
        data[i]=dict(type='candidate',literal=lit,striking=pitch,claim=claim,source=ref,statement=statement,bridge=bridge)
    for i,names in dict(C03='Frankl, Kiselev and Kupavskii',C06='Lidický and Pfender',C02='Hollom and Portier',C04='Bloom and Burstein',urn='Balaji and Mahmoud',walk='Angel, Balka and Peres',radii='Barletta and Dytso',lines='Erdős, Silverman and Stein').items():
        data[i]['source']=names
    assert len(data)==8
    return data
def design():
    raw=items()
    gen=random.Random(24122645)
    offsets=[0,1,2,3,4,5,6,7];gen.shuffle(offsets)
    # Balance the four levels of information within each category, rotate title by reader.
    basecode=[0,3,4,7,1,2,5,6]
    k=list(raw);g=k[:4];l=k[4:];gen.shuffle(g);gen.shuffle(l)
    codes=dict(zip(g+l,basecode))
    key={};cards={}
    for r,b in enumerate(offsets,1):
        x={};y={};gen.shuffle(k)
        for i in k:
            d=raw[i];a=codes[i]^b
            label=['literal','striking'][a&1];level=a//2
            uid='%08x'%gen.getrandbits(32)
            x[uid]=dict(title=d[label],claim=d['claim'])
            y[uid]=dict(x[uid])
            for field in ['source','statement','bridge'][:level]:
                y[uid][field]=d[field]
            key[uid]=[r,i,d['type'],label,level]
        cards[r]=(x,y)
    return raw,key,cards
def cal():
    # Four contexts, one per unique combination within topic. Orientations balanced within each reader.
    old=json.loads((base/'04-development/trial/key.json').read_text())
    prompts={i:p.split('user\n')[1].split('<|im_end|>')[0] for i,p,gr,b in schedule() if b is None}
    by={}
    for k,(r,item,headline,truth) in old.items():
        by.setdefault((item,headline,truth),[]).append(k)
    rng=random.Random(24122646);assign={};names=sorted(set(t[0] for t in by));rng.shuffle(names)
    order=[0,1,2,3]*2;rng.shuffle(order)
    for reader in range(4):
        cards={}
        for j,item in enumerate(names):
            h,v=divmod(order[j]^reader,2)
            uid=by[item,h,v][j%2]
            cards[uid]=prompts[uid]
        tmp=list(cards);rng.shuffle(tmp)
        assign[reader+1]={k:cards[k] for k in tmp}
    return assign
if __name__=='__main__':
    raw,key,cards=design()
    freeze(here/'sources.json',raw);freeze(here/'key.json',key)
    for r,(a,b) in cards.items():
        freeze(here/f'first{r}.json',a);freeze(here/f'next{r}.json',b)
    for r,c in cal().items():freeze(here/f'cal{r}.json',c)
