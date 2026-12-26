"""Deterministic crossed assignment, locked before the readers. No generation of reader responses."""
from pathlib import Path
import json,random
here=Path(__file__).resolve().parent
def design():
    data=json.loads((here/'items.json').read_text())
    rng=random.Random(24122611)
    codes=[0,1,2,3]*2
    rng.shuffle(codes)
    blocks=[0,1,2,3]*2
    rng.shuffle(blocks)
    keys={};packets={}
    for i,off in enumerate(blocks,1):
        order=list(range(8));rng.shuffle(order)
        cards={}
        for j in order:
            idx,lit,act,claim,yes,no,reason=data[j]
            b=codes[j]^off
            token='%012x'%rng.getrandbits(48)
            keys[token]=[i,idx,b&1,b//2]
            cards[token]=dict(title=[lit,act][b&1],claim=claim,prior=[no,yes][b//2])
        packets[i]=cards
    assert len(keys)==64
    return keys,packets
if __name__=='__main__':
    keys,packets=design()
    for filename,data in [('key.json',keys)]+[('card%d.json'%i,d) for i,d in packets.items()]:
        with (here/filename).open('x',encoding='utf8') as f:json.dump(data,f,indent=2,ensure_ascii=False)
