"""Check Section 9 against the typeset source. No inference, network or external data.

These are arithmetic consequences of the construction claimed in paper 07.
This program does not establish the tree theorem, priority or reader behavior.
"""
from pathlib import Path
from math import comb
import re

root = Path(__file__).resolve().parents[1]
study = (root / 'study/main.tex').read_text(encoding='utf-8')
section = study.split(r'\label{sec:press}', 1)[1].split(r'\unit{Conclusions', 1)[0]
tree = (root / 'papers/07-trees/main.tex').read_text(encoding='utf-8')
assert r'at order \(35c-4\) we obtain \(2^c\) trees' in tree
assert re.findall(r'\\fictionfooter\{(\d\d)\}', section) == [f'{i:02}' for i in range(1, 8)]
notes = re.findall(r'\\pressitem\{(\d\d)\}\{([a-z]+)\}', section)
papers = re.findall(r'\\record\{papers/(\d{2})-([a-z]+)/main\.pdf\}', study.split(r'\unit{What counts',1)[0])
assert len(papers) == 10 and len(notes) == 10
assert sorted(int(i) for i, _ in notes) == list(range(1,11))
assert sorted(notes) == sorted(papers)
assert all((root / 'papers' / f'{number}-{slug}' / 'main.tex').exists() for number,slug in notes)

def size(c):
    """Use the displayed height threshold with c extra forks."""
    assert c > 0 and c % 2 == 1
    h = (33*c - 5)//2
    n = 2*(h+c)+1
    assert n == 35*c-4
    return n

def original_count(n):
    """At these selected sizes each fork gives one independent binary choice."""
    c, remainder = divmod(n+4, 35)
    assert remainder == 0 and size(c) == n
    return 2**c

rows = re.findall(
    r'^(Today|Tomorrow), (\d\d:\d\d) & (\d+) & ([0-9,]+) & \{\\small\\ttfamily ([0-9,]+)\}',
    section, re.MULTILINE)
assert [(day,time,int(c)) for day,time,c,_,_ in rows] == [
    ('Today','09:00',41), ('Today','15:00',81), ('Tomorrow','09:00',121)]
counts = []
for day, time, c, vertices, reported in rows:
    n = size(int(c))
    assert vertices == f'{n:,}'
    value = int(reported.replace(',',''))
    assert value == original_count(n)
    counts.append(value)
    print(day, time, 'vertices', n, 'shapes', value)
assert all(b == a*2**40 for a,b in zip(counts,counts[1:]))
assert f'{2**40:,}'.replace(',', '{,}') in section
assert counts[1] - original_count(2831) == 0

# Integer ceiling of log base 4, including boundary tests on either side of powers.
for factor in [2,3,4,5,15,16,17,10**12,4**30-1,4**30,4**30+1]:
    increment = 2*((int(factor-1).bit_length()+1)//2)
    a = original_count(size(41))
    b = original_count(size(41+increment))
    assert factor*a <= b < 4*factor*a
assert f'{comb(20,2)*2**18:,}' in section
print('10 drafts, 7 fictional pages. Fixed-size gain at 2,831 vertices: 0 cases.')
