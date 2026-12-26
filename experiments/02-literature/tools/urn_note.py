from pathlib import Path as P
import re
intro=r'''# How long does it take the urn walk to come home?

**A proposed answer to the first-return question of Balaji and Mahmoud**  
AI-generated research note · 23 December 2026 UTC · No human peer review or claim of priority

[Balaji and Mahmoud, *Urn-driven random walks*, §§4–5, pp. 7–10](https://dmtcs.episciences.org/articles/18015/download#page=10) reported simulations and conjectured a finite mean. The experiment below addresses that exact expectation for their initial condition. A walk can return almost surely and still have an infinite mean waiting time, so recurrence alone would leave the question open.

Start at zero with a single white ball. Draw uniformly, replace the drawn ball, and add a ball of the opposite color. A white draw moves the walk one step to the right, a blue draw one step to the left. Repeat. Count time from the start until the first positive return to zero, assigning infinite time to a path that never returns.

## 1. The proof submitted in the blind run, with one correction

The only algebraic correction below is the factorization in the third-moment estimate. The first version omitted the final +1 inside a factor. This estimate is used for the lower tail bound. The calculation of the mean's finiteness comes earlier.

'''
def render(text):
    return text.replace(r'\[','$$').replace(r'\]','$$').replace(r'\(','$').replace(r'\)','$')
t=P('blind/A/body.md').read_text()
assert t.count('x(2x-1)(x-1)')==1
a=render(t.replace('x(2x-1)(x-1)','(x-1)(2x^2-x+1)'))
a=a.replace('The proof gives bounds, leaving the exact mean and any leading constant of the tail undetermined.', 'This first argument gives bounds. Sections 2 and 3 go further.')
b=P('supplement/enclosure.md').read_text().split('\n',1)[1].replace('[calculation](mean.py)','calculation in `supplement/mean.py`').replace('[integer bounds](../analysis/mean.txt)','integer bounds')
t=P('supplement/return.md').read_text()
c=t[t.index('Set Y_'):].replace('Set Y_{n+1}=S_n−1.', 'Write $f_k=\\Pr(T=k)$, $h(n)=\\Pr(T>n)$ and $\\mu=M$. Set $Y_{n+1}=S_n-1$.').replace('The accompanying check','The check in `supplement/finite.py`')
for z in ['q_k(m)','Y_{n+1}','f_{n+1}','f_k','n^(3/2)','n^(−1/2)','N^(−1/2)','N^(−1)','C_b','h(n)']:
    pieces=c.split('$$')
    for j in range(0,len(pieces),2):
        chunks=pieces[j].split('$')
        for u in range(0,len(chunks),2):chunks[u]=chunks[u].replace(z,'$'+z.replace('^(3/2)','^{3/2}').replace('^(−1/2)','^{-1/2}').replace('^(−1)','^{-1}')+'$')
        pieces[j]='$'.join(chunks)
    c='$$'.join(pieces)
P('Friedman-urn.md').write_text(intro+a+'\n## 2. A tighter numerical enclosure\n'+b+'\n## 3. A proposed leading constant\n\nThis literature-assisted supplement by the coordinator is separate from the blind result. The claim is\n\n$$\\Pr(T>n)\\sim \\sqrt{6/\\pi}\\, E[T]\\,n^{-3/2}.$$\n\n'+c+'\nThe power law also implies that positive moments of order below 3/2 are finite and those at or above 3/2 are infinite, by the tail-sum formula. In particular the waiting time has a finite mean and infinite variance. Neither claim classifies a time-homogeneous Markov chain on positions alone.\n')
f=P('Friedman-urn.md')
text=f.read_text().replace('is (n+1−$Y_{n+1}$)/(2n+2).',r'is $(n+1-Y_{n+1})/(2n+2)$.').replace('Here a_j = j−1.',r'Here $a_j=j-1$.').replace('√(6/π) k m^(−3/2)',r'$\sqrt{6/\pi}\, k m^{-3/2}$').replace('we also have $q_k(m)$ ≤ C/√m by conditioning on the first step and applying the symmetric comparison on either side.',r'we also have $q_k(m)\le C/\sqrt{m}$. After the first step from zero the absolute position starts at one and, until returning, has probability at most $1/2$ of increasing. Coupling with the same uniform draws at each step bounds it by a simple symmetric walk started at one, up to killing. By reflection the latter survives $m-1$ steps with probability $2^{1-m}\binom{m-1}{\lfloor(m-1)/2\rfloor}$.').replace('Write $f_k$=P(T=k), zero at odd indices.','Odd return times are impossible.').replace('2$f_k$','$2f_k$').replace('2 $f_k$','$2f_k$').replace('constant times k $f_k$','constant times $k f_k$').replace('√(6/π) μ',r'$\sqrt{6/\pi}\,\mu$').replace('0<a<b','$0<a<b$').replace('$C_b$ √N times $f_k$',r'$C_b\sqrt N\,f_k$').replace('O(√N h(floor(aN/2))) = O($N^{-1}$)',r'$O(\sqrt N\,h(\lfloor aN/2\rfloor))=O(N^{-1})$').replace('The moment statement follows by summing tail probabilities against (n+1)^q−n^q.',r'For $q>0$, weight the survival probabilities by $(n+1)^q-n^q$ to compute the moment of order $q$.')
f.write_text(text)
text=f.read_text().replace('The experiment below addresses','The proof below addresses')
text=text.replace('## 1. The proof submitted','**Relation to earlier work.** The published conjecture concerns a shifted return. Bertoin’s Theorem 4.1 already provides enough information to derive the finite mean with an extra argument. At a zero at time $k$ in the shifted process described in §3, the next excursion has expected length $O(\\sqrt{k})$ by summing the two bounds there, splitting at $k$. Consequently the expected clock of the $j$-th zero is $O((j+1)^2)$ by Jensen’s inequality and induction. Excursion signs are independent fair choices conditional on the successive lengths by reflection. The number of positive excursions before the first negative one thus has geometric tails, so the expected total length of those positive excursions is finite. Section 1 gives a direct elementary route without that theorem. This connection limits any claim about novelty.\n\n## 1. The proof submitted')
f.write_text(text)
