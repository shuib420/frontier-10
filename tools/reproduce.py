"""Read-only audit. Isolate the archive and all regenerated outputs in a temporary directory."""
from pathlib import Path
import subprocess, tempfile, hashlib, json, sys, shutil, os, re
root = Path(__file__).resolve().parents[1]
exp = root / 'experiment'
urn = root / 'notes/000001-urn'
def check(ok, reason):
    if not ok: raise ValueError(reason)
def run(cwd, *cmd):
    p = subprocess.run([str(x) for x in cmd], cwd=cwd, capture_output=True, text=True, timeout=150,
                       env={**os.environ,'LC_ALL':'C','PYTHONUTF8':'1'})
    if p.returncode:
        raise RuntimeError(str(cmd)+'\n'+p.stdout[-900:]+p.stderr[-900:])
    return p.stdout
def py(cwd, *cmd):return run(cwd,sys.executable,'-IS',*cmd)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def verify():
    locked=json.loads((exp/'MANIFEST.json').read_text())['sha256']
    check(len(locked)==181,'manifest length')
    for k,d in locked.items():check(sha(exp/k)==d,k)
    print('Pilot: 181 unchanged files.')
    with tempfile.TemporaryDirectory() as td:
        tmp=Path(td); work=tmp/'archive'
        shutil.copytree(exp,work)
        result=py(work,root/'tools/audit_study.py')
        print('\n'.join(l for l in result.splitlines() if l.startswith(('initial ABC','adjusted AB','First ->','all ABC'))))
        check('ADF' in result,'pilot join')
        for rec in (work/'records').glob('*.json'):
            obj=json.loads(rec.read_text())
            if isinstance(obj,dict):
                for name,want in obj.get('sha256',{}).items():check(sha(work/name)==want,name)
        for report in sorted((work/'analysis').glob('replay-*.json')):
            r=json.loads(report.read_text())
            target=tmp/report.stem;target.mkdir()
            shutil.copyfile(work/r['file'],target/'check.py')
            out=py(target,'check.py')
            # Python/libm versions can differ in the last decimal of float examples.
            check(out==r['stdout'] or re.sub(r'(\.\d{10})\d+',r'\1',out)==re.sub(r'(\.\d{10})\d+',r'\1',r['stdout']),report.name)
        print('13 original demonstrations and the urn identities replayed.')
        for file,expected in [('prefix','prefix-detailed'),('mean','mean')]:
            check(py(work,'supplement/'+file+'.py')==(work/'analysis'/(expected+'.txt')).read_text(),file)
        for cmd in ['index.py','reader.py summarize','pairs.py','context_results.py','ledger.py','report_metrics.py']:
            py(work,*('tools/'+cmd).split())
        for name in ['INDEX.md']+['analysis/'+f for f in ['time.csv','readers.csv','pairs.csv','context-comparison.csv','ledger.csv','metrics.json','title-results.json']]:
            if name.endswith('.json'):
                check(json.loads((work/name).read_text())==json.loads((exp/name).read_text()),name)
            else:check((work/name).read_bytes()==(exp/name).read_bytes(),name)
        print('Two supplements and eight regenerated files match.')
        for file,pair in [('enclosure','103202514123 103202864627'),('interpolation','10320251471103 10320283442941')]:
            out=py(urn,file+'.py')
            check(pair in out,file)
            print(file, out.splitlines()[-1])
    print(py(urn,'clocks.py').strip())
    print(py(root,'scale/checks/witnesses.py').strip())
    print('Permutation counts and upper bounds:')
    print(py(root,'scale/illustration/counts.py').strip())
    if shutil.which('lean'):
        out=run(urn/'lean','lean','Cutoff.lean')
        check('sorryAx' not in out and 'uniformBound' in out, 'formal lemmas')
        print(out.strip())
        out=run(root/'scale/illustration','lean','Six.lean')
        check('sorryAx' not in out and 'sixBound' in out, 'formal permutation bound')
        print(out.strip())
    elif '--require-lean' in sys.argv: raise RuntimeError('Install Lean v4.24.0')
    else:print('Lean unavailable. Formal lemmas skipped.')
    print(py(root,'scale/audit.py').strip())
    print(py(root,'scale/sensitivity.py').strip())
if __name__=='__main__':verify()
