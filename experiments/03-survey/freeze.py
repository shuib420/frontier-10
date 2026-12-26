"""Freeze an anonymous packet before the first author reads it."""
from pathlib import Path
import hashlib,random,json,sys,datetime
S=Path(__file__).resolve().parent
def hashfile(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,item):
    with p.open('x') as f: json.dump(item,f,indent=2,ensure_ascii=False)
if __name__=='__main__':
    group,*ids=sys.argv[1:]
    meta={r['id']:r for p in sorted((S/'sources').glob('*.json')) for r in json.loads(p.read_text())}
    used={t['id'] for p in (S/'packets').glob('*.lock.json') for t in json.loads(p.read_text())['records']}
    assert len(ids)==len(set(ids)) and not (used&set(ids))
    random.Random('frontier-24-'+group).shuffle(ids)
    path=S/'packets'/(group+'.json')
    dump(path,{str(j):meta[i]['question'] for j,i in enumerate(ids,1)})
    dump(path.with_suffix('.lock.json'),dict(utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),packet=hashfile(path),protocol=hashfile(S/'PROTOCOL.md'),brief=hashfile(S/'AUTHOR.md'),records=[meta[i] for i in ids]))
