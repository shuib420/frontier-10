"""Create the reading index. No modification of the frozen raw responses."""
from pathlib import Path
import json,re,collections
D=Path(__file__).resolve().parent
R=D.parent
def data(p):return json.loads((D/p).read_text())
def write(p,s):
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(s,encoding='utf-8')
targets={}
for wave in ['w1','focus']:
    for j,z in enumerate(data('packets/'+wave+'.lock.json')['records'],1):
        targets[z['id']]=(wave,j,z)
notes={
'P06':'Four drafts give a superlinear lower bound. The reviewed argument allows even half of the mixing mass to be covered by spheres with unrelated centers. A matching estimate for the optimizer is missing.',
'G08':'The formulas for two- and three-edge cuts in A, B and C already appear as Observations 12 and 13 in [the source paper](https://arxiv.org/pdf/2303.10615#page=5). D gives the three-edge version. The unrestricted counting question remains.',
'G05':'B studies perturbations that retain at least 37 roots of one configuration. D supplies an upper bound of 46, whose polynomial sign we verified. Neither excludes size 41. [Exact arithmetic](../../scale/checks/witnesses.py).',
'G10':'A gives a finite test for a specified configuration. C studies points in parallel planes. The question quantifies over all finite configurations.',
'G01':'A bounds simultaneous separation and C handles a restricted pattern of speeds. Neither reaches the sharp separation in general.',
'G02':'The monotonicity argument gives existence of a limiting density. Identifying that limit is the hard part.',
'G03':'Finite-subgraph compactness and a restriction on regular hexagonal tilings leave the arbitrary six-color question open here.',
'G04':'Regular or disconnected graphs have special reconstruction arguments. The screening search also found an unverified claim about the general case. Keep this eligibility caveat in view.',
'G06':'Containment in two suitably positioned convex bodies gives a useful sufficient condition. Arbitrary four-dimensional bodies remain outside the proof.',
'G07':'Some binary tree families admit explicit labelings. Finite size checks cannot show the required path condition for all trees.',
'P01':'Lower bounds exclude a range of logarithmic exponents. The candidate upper estimate still allows a larger correction than any fixed power of the logarithm.',
'P02':'Endpoint bounds leave a large gap between the estimated powers of the walk length. These notes do not prove the predicted exponent.',
'P03':'Area bounds and probabilistic estimates for the growing cluster give different exponents. Matching the exponents is essential to the target.',
'P04':'Logarithmic lower and linear upper estimates leave the requested variance exponent undetermined. The author notes recall earlier, sharper bounds.',
'P05':'The monotone and single-peak restrictions remove oscillations that the full variation inequality must handle.',
'P09':'Finite-time bounds and a lower bound on the range do not establish a uniform upper estimate for fixed reinforcement as time grows.',
'P10':'The drafts recover the 3/5 power in earlier work. The target exponent is 2/3.',
'E20':'An extra factorial survives the elementary induction. Restricting pairwise intersections changes the problem.',
'E352':'Connectedness or sufficient density inside one rectangle allows additional arguments. Neither condition follows from the total area alone.',
'E1159':'Random selection yields a logarithmic upper bound on line intersections. The target requires one constant independent of the plane.',
'C01':'All four authors give cubic constructions. The [finite check](../../scale/checks/witnesses.py) confirms the modular conditions in A and B. These are historical counterexamples.',
'C02':'Conditioning on one sufficiently large coefficient treats part of the problem. Recalling a named theorem does not reproduce its full proof.',
'C03':'Four answers reject the proposed bound. [Direct enumeration](../../scale/checks/witnesses.py) gives 23 against 22 for the smaller family and 2,416 against 2,380 for the larger one.',
'C04':'Restricted recurrences do not identify the requested generating function. The [calibration demonstration](../../scale/illustration/) starts from the earlier exact formula and derives a weaker bound.',
'C06':'The exact balanced-graph theorem is in the literature. Special cases and recalled statements are kept separate from proof recovery.'}
assert set(notes)==set(targets)
toc=['# The capped study','','Each link opens the four arguments for a single question. All author classifications are provisional. A partial label can include a familiar proof or a gap. See [protocol](PROTOCOL.md), [scope change](LIMIT.md), [all 100 exposures](attempts.csv), [reader outcomes](responses.csv) and [the older-result example](illustration/).','','| Note | ID | Question | Author claims |','|---|---|---|---|']
for n,(id,comment) in enumerate(notes.items(),2):
    wave,j,r=targets[id]
    folder='%06d-%s'%(n,id.lower());target=R/'notes'/folder/'README.md'
    s=[f'# {n:06d} · '+r['label'],'',f'[Study index](../../scale/README.md) · {id} · '+('Historical control' if id[0]=='C' else 'Research target'),'','## What survived the first pass','',comment,'']
    if id=='P06':s+=['[Paper](../../papers/shells/main.pdf) · [TeX](../../papers/shells/main.tex) · [Follow-up review](../../scale/reviews/P06.md) · [Second review](../../scale/reviews/shells.md)','']
    if id[0]=='C':s+=['[Review of the historical controls](../../scale/reviews/controls.md)','']
    s+=['## Assigned question','',r['question'],'','[Source]('+r['source']+') · '+r['locator'],'',r['status_check'],'','## Frozen responses','','Only the section for this question is reproduced from each session. These are raw, fallible model outputs. The original file includes the full packet and timing. No discovery credit follows from a self-assessment.','']
    counts=collections.Counter()
    for k,role in zip('ABCD',['Direct argument','Counterexample search','Restriction','Connection to prior work']):
        p='raw/'+wave+k+'.md'
        match=re.search(r'(?ms)^## '+str(j)+r' \| (\w+)\s*\n(.*?)(?=^## \d+ \||\Z)',(D/p).read_text())
        claim,body=match.groups();counts[claim]+=1
        s+=['### '+k+' · '+role+' · '+claim,'','\n'.join(line.rstrip() for line in body.strip().splitlines()),'','[Unedited session](../../scale/'+p+')','']
    write(target,'\n'.join(s))
    toc+=['| [%06d](../notes/%s/) | %s | %s | %s |'%(n,folder,id,r['label'],', '.join(str(a)+' '+b for b,a in counts.items()))]
write(D/'README.md','\n'.join(toc)+'\n')
