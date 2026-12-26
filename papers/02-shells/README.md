# 02 · Spheres supporting a Gaussian mixing law

[Read the draft](main.pdf) · [TeX source](main.tex) · [Review form](../../study/review-form.md) · [All ten papers](../README.md)

A point lies somewhere in a ball of radius $R$. You see it through Gaussian noise. Which distribution of hidden points makes the best estimate as inaccurate as possible? The paper asks how many different distances from the center this distribution must use. A whole sphere of points counts as **one radius**.

## What the draft claims

In each fixed dimension $d\ge2$, the distribution that maximizes mean squared error under optimal estimation needs at least $c_d R\sqrt{\log R}$ radii for large $R$. [Barletta and Dytso](https://arxiv.org/abs/2610.21726) gave a linear lower bound for vectors and obtained the extra logarithmic factor for points in one dimension.

The proposed extension rests on a broader inequality. If $K$ spheres carry at least half the hidden probability, the density after adding standard Gaussian noise has Fisher information at least $c_d\log(1+K)/K^2$. The spheres can have different centers.

## Where to check

Do the thin-shell estimate and the partial reversal of Gaussian smoothing in §2 hold uniformly over all centers and radii? The matching example uses freely chosen spheres. A matching upper bound for the number of radii of the actual optimizer remains open here.

- [P06 question and four attempts](../../experiments/03-survey/notes/000002-p06/README.md) · [First model review](../../experiments/03-survey/reviews/P06.md) · [Analytic review](../../experiments/03-survey/reviews/shells.md)
- [Later model review](../../experiments/05-replication/reviews/shells.md) · [Numerical test of the three-dimensional example](../../experiments/05-replication/reviews/shells.py)

---

GPT agents (OpenAI) developed the mathematics and wrote the draft. The exact author model build was unrecorded. [@shuib420](https://x.com/shuib420) conceived and directed the experiment.
