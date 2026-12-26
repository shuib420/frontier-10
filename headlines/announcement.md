# How much order can you fake in a random world?

[Read the full fictional news cycle for all ten papers in Section 9](../study/main.pdf#page=40). The examples below are earlier editorial exercises.

*Frontier 10 · Fictional research announcement · 24 December 2026*

Give me a chart of a random walk. Let me see the whole thing. Then let me delete as many observations as I want.

I can show you a chart that never goes down. Every number on it will be real. Every point will be in the right order.

**How much of the original chart can I keep?**

In [this simulated example](chart.py) I kept 31 of 120 points. My version gained eight. The full walk lost eleven. Both statements are true. You can run the example to see every omitted point.

In 2014, Omer Angel, Richárd Balka and Yuval Peres asked a precise version of that question. Today we're sharing a collection of ten AI-assisted mathematical manuscripts, including a seven-page candidate answer.

[Read the mathematical argument](../papers/04-subsequences/main.pdf) · [See the original question](https://arxiv.org/pdf/1407.2860#page=17) · [Inspect the four earlier attempts](../experiments/03-survey/notes/000012-p01/)

## A limit on cherry-picking

The difficulty is that you get to delete the points **after** you see what happens. A proof that works for one trend chosen yesterday can fall apart when you get to choose the trend tomorrow.

Our approach describes the trend using rules that move up after a specified number of visits. We prove a bound that applies to the whole collection of rules at once. Only then do we choose which rules fit the chart.

For independent, identically distributed steps with mean zero and finite positive variance, the proposed bound on the expected number of retained observations is a constant times √n log²(2n). If correct, it answers both parts of Question 5.1. The sharp rate remains open. It says nothing about predicting the next observation or whether an actual financial chart follows this model.

## The answer in 160 seconds

In another experiment a model reported spending two minutes and forty seconds on a first argument about a jar of balls. A published study had used simulations to estimate how long it takes the numbers of draws of two colors to tie. The authors left open whether that average is even finite.

The first argument says yes. Later work puts the average between 10.32025 and 10.32029 draws. Half the trips last only two draws. The variance is infinite.

That first draft also contained a false algebraic identity. The finite-mean argument survives its correction. The subsequent proof, numerical certificates, literature search and review took additional work.

[Original response](../experiments/02-literature/blind/A/body.md) · [The mistake](../experiments/02-literature/supplement/errata-A.md) · [Six-page manuscript](../papers/01-urn/main.pdf)

## The part we could have left out

All four early attempts on the random-walk question came up short. Across 20 research targets we recorded 80 short attempts and zero claims of complete solutions. All eight complete responses on the five controls fell on the same two previously answered questions.

And there was another way to produce something that looked like progress. We took a problem whose exact answer was already available, threw away information and announced an upper bound. We could even supply a Lean check for the last deduction.

[The exact result we started with](https://arxiv.org/pdf/1410.0230#page=19) · [What we did to it](../experiments/03-survey/illustration/)

On a separate set of small tree problems, we could honestly announce either of these findings using the same data.

**Long runs produced 35% more correct answers.**

**Four short runs per problem doubled the number of problems solved.**

The first headline counts repeated correct answers. The second counts different tasks solved. Even the better task count fell below the expected performance of a simple random permutation sampler given the same number of guesses.

Remember the chart at the beginning?

We get to choose which points you see, too.

[Full study](../study/main.pdf) · [Raw responses and checks](../experiments/05-replication/) · [What still needs review](../study/SUBMISSION.md)

The ten manuscripts are research drafts. Model reviewers and executable tests have checked portions of the work. Independent human verification and priority remain open. The example about permutations was constructed to test the distinction between truth and novelty. It is separate from the ten mathematical papers.

> We set out to demonstrate how easily artificial intelligence could manufacture the appearance of mathematical discovery.
>
> Along the way, we may have made an actual mathematical discovery.
>
> The uncomfortable part is how much work it takes to tell the difference.
