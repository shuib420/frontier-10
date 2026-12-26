# What would count as a rediscovery?

A proof can be correct and the surrounding historical claim false. It can also establish a new implication about familiar objects. These possibilities need different tests.

## The motivating example

The comparison uses the [public statement of note 18](https://github.com/anthropics/crypto-notes/blob/a9d52cd52f439085d5bcb306a8c318cd258878e9/notes/000018-pke-from-three-xors/README.md) and its [own related-work discussion](https://github.com/anthropics/crypto-notes/blob/a9d52cd52f439085d5bcb306a8c318cd258878e9/notes/000018-pke-from-three-xors/tex/related.tex). That repository describes its releases as working notes. The third-party phrase "until yesterday" came from [a social post](https://x.com/lukOlejnik/status/2135636536414634054) in the project brief. It is not a quotation from the theorem.

| Comparison | Finding |
|---|---|
| [Applebaum, Barak and Wigderson (2010), Theorem 2.2](https://www.boazbarak.org/Papers/ncpkcFull2.pdf) | A prior public-key construction from a noisy parity assumption. This is a genuine historical objection to a sweeping claim that no related constructions existed. The paper also describes a trapdoor in the construction. |
| [Applebaum survey, report 2015/027](https://eccc.weizmann.ac.il/report/2015/027/) | Note 18 identifies Question 6.5 as asking about a broader class beyond the previously handled case. A question is not a stronger prior theorem. The survey identification here relies on the note's own citation. |
| Note 18 | Claims a conditional implication for a particular candidate and a further conditional result. It reports Lean formalization. The premise itself is not proved by an implication. This study did not replay its proof or establish priority. |
| [Urn draft](../papers/01-urn/main.pdf) | An elementary proof for a specified initial condition. The clock representation makes the conclusion accessible from older first-passage results. Partial Lean coverage only. |
| [Bloom and Burstein example](../experiments/03-survey/illustration/) | The older exact generating function entails the entire advertised numerical bound. That is an actual example of previous work subsuming the conclusion. |

There is a distinction between a new theorem, a new proof, a better construction, a more general statement and a better headline. To establish that an older theorem subsumes a later one, give a mapping of assumptions, inputs and outputs that really implies the later conclusion. An older title on the same subject is insufficient. In particular there is no support here for labeling note 18 a weaker version of a 2015 theorem.

## The missing denominator

We know the number of assigned problems, prompt exposures and claimed complete answers for this project. We do not know the number of discarded drafts, concurrent workers, search budget, researcher-hours or comparable costs behind note 18. Public release counts alone cannot identify any of these. Selecting the best draft after many trials is a legitimate search procedure. Measuring success per trial requires recording those trials.

If independent trials had per-trial success probability p, the chance of at least one success in m trials would be 1 − (1 − p)^m. Correlated approaches can behave very differently. This experiment supplies no estimate of p for another lab. It cannot show whether one lab requires more or less effort.
