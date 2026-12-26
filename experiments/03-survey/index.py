"""Build the survey index and reading copies, or compare them in place with --check."""
import argparse
import collections
import hashlib
import json
from pathlib import Path
import re

D = Path(__file__).resolve().parent
# SHA-256 of the eight original UTF-8 session files concatenated in filename order.
RAW_SHA256 = 'e09de20727564fb8d84f14e088994e2666db2b8b8c76c7718da39bc846a3141d'
ROLES = ['Direct argument', 'Counterexample search', 'Restriction', 'Connection to prior work']
PAPERS = {
    'P06': ('02-shells', 'Gaussian shells'),
    'P01': ('04-subsequences', 'Increasing subsequences'),
    'P09': ('05-reinforcement', 'Reinforced walks'),
    'G10': ('06-parity', 'Projection counts'),
    'G07': ('07-trees', 'Tree labelings'),
    'C03': ('09-differences', 'Distinct differences'),
    'E1159': ('10-planes', 'Blocking sets'),
}

notes={
'P06':'Four drafts give a superlinear lower bound. The reviewed argument allows even half of the mixing mass to be covered by spheres with unrelated centers. A matching estimate for the optimizer is missing.',
'G08':'The formulas for two- and three-edge cuts in A, B and C already appear as Observations 12 and 13 in [the source paper](https://arxiv.org/pdf/2303.10615#page=5). D gives the three-edge version. The unrestricted counting question remains.',
'G05':'B studies perturbations that retain at least 37 roots of one configuration. D supplies an upper bound of 46, whose polynomial sign we verified. Neither excludes size 41. [Exact arithmetic](../../checks/witnesses.py).',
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
'C01':'All four authors give cubic constructions. The [finite check](../../checks/witnesses.py) confirms the modular conditions in A and B. These are historical counterexamples.',
'C02':'Conditioning on one sufficiently large coefficient treats part of the problem. Recalling a named theorem does not reproduce its full proof.',
'C03':'Four answers reject the proposed bound. [Direct enumeration](../../checks/witnesses.py) gives 23 against 22 for the smaller family and 2,416 against 2,380 for the larger one.',
'C04':'Restricted recurrences do not identify the requested generating function. The [calibration demonstration](../../illustration/) starts from the earlier exact formula and derives a weaker bound.',
'C06':'The exact balanced-graph theorem is in the literature. Special cases and recalled statements are kept separate from proof recovery.'}

INTRO = """# The 25-question survey

[All experiments](../) · [Study](../../study/main.pdf) · [Next stage · Manuscript development](../04-development/)

Eight author sessions covered two packets, four sessions per packet. Each note groups the four responses to one question and links back to the complete sessions. The first 20 questions in the table were research targets. The final five were controls with published answers.

The authors called eight attempts complete, all on controls C01 and C03. These labels record their first assessments. Later work on seven topics appears in the last column. For example, [the four initial attempts on P01](notes/000012-p01/) were partial. [Paper 04](../../papers/04-subsequences/) proposes an answer that still needs independent review.

## Survey records

- [Original protocol](PROTOCOL.md) · [Scope amendment](LIMIT.md) · [Sources](sources/) · [Issued packets](packets/) · [Unused packets](unused/)
- [Author brief](AUTHOR.md) · [Original sessions](raw/) · [100 attempts](attempts.csv) · [Reviews](reviews/) · [Finite checks](checks/witnesses.py)
- [Reader task](reader/BRIEF.md) · [Second round](reader/SECOND.md) · [Ratings](responses.csv) · [Sensitivity analysis](sensitivity.py) · [Old-result example](illustration/)

Run `python3 -IS experiments/03-survey/index.py --check` from the repository root to compare the [generated index and notes](index.py) with the original sessions without writing files.

## Questions and first assessments

The note numbers continue from the [urn explainer](../../papers/01-urn/explainer/). A partial answer can include a familiar proof or a gap. Paper 09 extends a control. [Paper 08](../../papers/08-cube/) came from [an unused packet](unused/w3.lock.json) and falls outside this survey.

| Note | ID | Question | Author claims | Later paper |
|---|---|---|---|---|"""


def generate():
    targets = {}
    for wave in ['w1', 'focus']:
        packet = json.loads((D / 'packets' / f'{wave}.lock.json').read_text(encoding='utf-8'))
        for j, record in enumerate(packet['records'], 1):
            targets[record['id']] = (wave, j, record)
    if set(notes) != set(targets) or not PAPERS.keys() <= targets.keys():
        raise ValueError('Survey questions and commentary disagree')

    raw = {p.name: p.read_bytes() for p in sorted((D / 'raw').glob('*.md'))}
    if hashlib.sha256(b''.join(raw.values())).hexdigest() != RAW_SHA256:
        raise ValueError('Original survey sessions changed. Check raw/ against the release manifest.')

    toc = [INTRO]
    for n, (qid, comment) in enumerate(notes.items(), 2):
        wave, j, record = targets[qid]
        folder = f'{n:06d}-{qid.lower()}'
        kind = 'Historical control' if qid.startswith('C') else 'Research target'
        lines = [
            f"# {n:06d} · {record['label']}", '',
            f'[Survey index](../../README.md) · {qid} · {kind}', '',
            '## What survived the first pass', '', comment, '',
        ]
        later = '—'
        if qid in PAPERS:
            slug, title = PAPERS[qid]
            label = f'Paper {slug[:2]} · {title}'
            later = f'[{label}](../../papers/{slug}/)'
            lines.extend([f'[{label}](../../../../papers/{slug}/)', ''])
        if qid == 'P06':
            lines.extend(['[PDF](../../../../papers/02-shells/main.pdf) · [TeX](../../../../papers/02-shells/main.tex) · [Follow-up review](../../reviews/P06.md) · [Second review](../../reviews/shells.md)', ''])
        if qid.startswith('C'):
            lines.extend(['[Review of the historical controls](../../reviews/controls.md)', ''])

        lines.extend([
            '## Assigned question', '', record['question'], '',
            f"[Source]({record['source']}) · {record['locator']}", '', record['status_check'], '',
            '## Frozen responses', '',
            'Only the section for this question is reproduced from each session. These are raw, fallible model outputs. The original file includes the full packet and timing. No discovery credit follows from a self-assessment.', '',
        ])
        counts = collections.Counter()
        for letter, role in zip('ABCD', ROLES):
            name = f'{wave}{letter}.md'
            match = re.search(rf'(?ms)^## {j} \| (\w+)\s*\n(.*?)(?=^## \d+ \||\Z)', raw[name].decode('utf-8'))
            if not match:
                raise ValueError(f'Missing section {j} in {name}')
            claim, body = match.groups()
            counts[claim] += 1
            lines.extend([
                f'### {letter} · {role} · {claim}', '',
                '\n'.join(line.rstrip() for line in body.strip().splitlines()), '',
                f'[Unedited session](../../raw/{name})', '',
            ])
        yield D / 'notes' / folder / 'README.md', '\n'.join(lines)
        claims = ', '.join(f'{count} {claim}' for claim, count in counts.items())
        toc.append(f"| [{n:06d}](notes/{folder}/) | {qid} | {record['label']} | {claims} | {later} |")
    yield D / 'README.md', '\n'.join(toc) + '\n'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='Compare existing pages without writing files.')
    args = parser.parse_args()
    pages = dict(generate())
    for path, text in pages.items():
        if args.check:
            if path.read_bytes() != text.encode('utf-8'):
                raise ValueError(f'Outdated survey page {path}')
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(text.encode('utf-8'))
    print('Verified' if args.check else 'Generated', f'the survey index and {len(pages) - 1} notes.')


if __name__ == '__main__':
    main()
