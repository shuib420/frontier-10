"""Finite examples and arithmetic only, not a proof for arbitrary coefficients."""
from fractions import Fraction as F
from itertools import product


def evaluate(weights):
    norm2 = sum(x*x for x in weights)
    sums = [sum(a*s for a, s in zip(weights, signs))
            for signs in product([-1, 1], repeat=len(weights))]
    return F(sum(x*x <= norm2 for x in sums), len(sums))


weights = [3, 2, 2, 2, 1, 1, 1, 1]
assert sum(x*x for x in weights) == 25
assert evaluate([1, 1]) == F(1, 2)
v = F(3, 4)
bound = F(79, 100)*(v-v**3/6-v/384)-F(8**4, 2*250**2)
assert bound > F(1, 2)
assert evaluate(weights) == F(97, 128)
print(evaluate(weights), bound)
