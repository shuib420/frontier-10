"""Run with python3 -I -S tools/check.py from the experiment root after reviewing the included short scripts."""
from pathlib import Path
import tempfile, shutil, subprocess, sys, time, json, hashlib, platform, datetime
def verify():
 for file in sorted(Path('records').glob('*.json')):
    record=json.loads(file.read_text())
    if isinstance(record,dict):
        for name,expected in record.get('sha256',{}).items():
            assert hashlib.sha256(Path(name).read_bytes()).hexdigest()==expected, name
def run(p):
    with tempfile.TemporaryDirectory() as folder:
        shutil.copyfile(p, Path(folder)/'check.py')
        start=time.monotonic()
        try:
            o=subprocess.run([sys.executable,'-I','-S','check.py'],cwd=folder,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True,timeout=12)
            return dict(file=str(p),code=o.returncode,stdout=o.stdout,stderr=o.stderr,time=time.monotonic()-start)
        except subprocess.TimeoutExpired:
            return dict(file=str(p),code='timeout',time=time.monotonic()-start)
if __name__=='__main__':
 verify()
 items=sys.argv[1:] or list('ABCDEFGHJKLMN')+['supplement']
 for tag in items:
    path=Path('blind')/tag/'check.py' if len(tag)==1 else Path('supplement/finite.py')
    r=run(path)
    print(tag,r['code'],round(r['time'],3),r.get('stdout','')[:220],r.get('stderr','')[:220])
    r.update(utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),python=sys.version,system=platform.platform(),command='python3 -I -S check.py')
    dest=Path('analysis')/('replay-'+tag+'.json')
    if not dest.exists():dest.write_text(json.dumps(r,indent=2))
