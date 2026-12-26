from pathlib import Path
import hashlib, json, datetime,sys
for tag in sys.argv[1:]:
    assert tag in list('ABCDEFGHJKLMN')
    paths=[Path('blind')/tag/f for f in ('body.md','question.txt','check.py','meta.md')]
    payload={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
    log=Path('records')/('attempt-'+tag+'.json')
    if log.exists():
        assert json.loads(log.read_text())['sha256']==payload
    else:
        with log.open('x') as out:
            json.dump({'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'sha256':payload},out,indent=2)
    print('locked',tag)
