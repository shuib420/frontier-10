"""Run at the root of an extracted folder with python3 -IS tools/index.py."""
from pathlib import Path as P
import json, csv, re, datetime
def timing(text):
    def canonical(t):return datetime.datetime.strptime(t, '%Y-%m-%d %H:%M:%S')
    times=re.findall(r'2026-12-\d\d[ T]\d\d:\d\d:\d\d',text)
    if len(times)==2:
        a,b=[canonical(t.replace('T',' ')) for t in times]
        return (a,b)
    dates=re.findall(r'([A-Z][a-z]{2} [A-Z][a-z]{2} [0-9]+ [0-9:]+ UTC 2026)',text)
    if len(dates)==2:
        return tuple(datetime.datetime.strptime(t, '%a %b %d %H:%M:%S UTC %Y') for t in dates)
    return ()
def make():
    roster=json.loads(P('records/roster.json').read_text())
    roster+=[dict(id='N',label='33 points and a convex heptagon',question=P('blind/N/question.txt').read_text().strip(),index=13)]
    ret=['# Research notes and review trail','','AI-generated manuscripts, same-family model reviews and reproducible checks. No human referee, funding, institutional affiliation or priority certification. The author body is the frozen first attempt and can contain errors. The main report and subsequent reviews take precedence.','','[Source register](SOURCES.md) · [Protocol](PROTOCOL.md) · [Amendment](records/amendment.md) · [Ledger](analysis/ledger.csv) · [Title pairs](readers/title-pairs.tsv) · [Reproduction guide](README.md)','']
    brief=[]
    for r in roster:
        t=r['id']
        folder=P('blind')/t
        parts=[(folder/'body.md','original'),(folder/'meta.md','abstract and recall'),(folder/'check.py','code'),(P('analysis/replay-'+t+'.json'),'replay'),(P('review/P-'+t+'.md'),'proof review'),(P('review/L-'+t+'.md'),'literature review')]
        ret+=['## '+t+' · '+r['label'],'',r['question'],'',' · '.join('['+label+']('+str(p)+')' if p.exists() else label+' pending' for p,label in parts),'']
        if t=='A':ret+=['[Correction](supplement/errata-A.md) · [Separate asymptotic argument](supplement/return.md) · [Numerical enclosure](supplement/enclosure.md)','']
        if t=='D':ret+=['This problem was already answered. It stays in the frozen sample. See the [eligibility amendment](records/amendment.md).','']
        if t=='G':ret+=['[Counting correction](supplement/errata-G.md) · [Uncached replay](supplement/prefix.py) · [Results](analysis/prefix-detailed.txt)','']
        if (folder/'meta.md').exists():
            interval=timing((folder/'meta.md').read_text())
            if interval:
                a,b=interval
                brief.append([t,str(a),str(b),int((b-a).total_seconds())])
    P('INDEX.md').write_text('\n'.join(ret))
    print(brief)
    if len(brief)==13:
        with P('analysis/time.csv').open('w') as out:
            w=csv.writer(out)
            w.writerow(['id','start UTC','end UTC','author seconds'])
            w.writerows(brief)
if __name__=='__main__': make()
