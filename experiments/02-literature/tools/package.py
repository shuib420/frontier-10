"""Create a fully self-contained archive. No online operations."""
import json, hashlib, zipfile, re, os
from pathlib import Path as P
from datetime import datetime,timezone
def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
for j in P('records').glob('*.json'):
    rec=json.loads(j.read_text())
    if not isinstance(rec,dict): continue
    for file,sha in rec.get('sha256',{}).items():assert digest(P(file))==sha, file
for i in 'ABCDEFGHJKLMN':
    for f in ['question.txt','body.md','check.py','meta.md']:
        assert (P('blind')/i/f).is_file(),i
    for k in ['P','L']:
        assert P(f'review/{k}-{i}.md').is_file(),(i,k)
    assert json.loads(P('analysis/replay-'+i+'.json').read_text())['code']==0
for md in P('.').rglob('*.md'):
    for s in re.findall(r'\]\(([^\s()]+)\)',md.read_text()):
        if s.startswith(('https://','http://','#')):continue
        assert (md.parent/s.split('#')[0]).is_file(), (md,s)
def keep(p):return p.is_file() and not any(n.startswith('.') or n=='__pycache__' for n in p.parts) and p.name!='MANIFEST.json' and p.suffix!='.zip'
files=sorted([p for p in P('.').rglob('*') if keep(p)])
meta={'utc':datetime.now(timezone.utc).isoformat(),'sha256':{str(p):digest(p) for p in files}}
P('MANIFEST.json').write_text(json.dumps(meta,indent=2))
dest='Frontier-10-evidence.zip'
with zipfile.ZipFile(dest,'w',zipfile.ZIP_DEFLATED) as z:
    for p in files+[P('MANIFEST.json')]:z.write(p,str(P('Frontier-10')/p))
with zipfile.ZipFile(dest) as z:
    assert z.testzip()==None
    for p,h in meta['sha256'].items():
        assert hashlib.sha256(z.read(str(P('Frontier-10')/p))).hexdigest()==h
    print('verified archive entries',len(z.namelist()),P(dest).stat().st_size)
