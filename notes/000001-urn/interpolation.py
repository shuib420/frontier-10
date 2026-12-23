"""Independent arithmetic check of the urn enclosure. Python 3.9+, stdlib only.

Place beside enclosure.py and run python3 -IS interpolation.py. This file
reads only the barrier coefficient tables and their denominator. It uses a
different scaling of the state, integer interpolation of transition values,
fixed subdivisions in two charts, and a separate forward recursion.

For a table P let F(n,x) = sum P[i][j] n^((2-i-j)/2) x^j / C.
The signs tested are those of 1 + E[F(n+1,x+step)] - F(n,x) while
alive. The analytic argument for the vanishing terminal expectation is
required in addition to the arithmetic checks here.
"""
import ast
from fractions import Fraction as Q
from math import comb, factorial, prod
from pathlib import Path

N = 16384
ROOT_N = 128
SCALE = 10**38
CUTOFF = 1280
SUBDIVISIONS = 64
C = 10**10


def check(test, label):
    if not test:
        raise ArithmeticError(label)


def read_tables():
    source = Path(__file__).with_name("enclosure.py").read_text(encoding="utf-8")
    tables = {}
    for node in ast.parse(source).body:
        if isinstance(node, ast.Assign) and len(node.targets) == 1:
            name = getattr(node.targets[0], "id", None)
            if name in ("LOWER", "UPPER"):
                tables[name] = ast.literal_eval(node.value)
            if name == "C":
                check(ast.dump(node.value) in (ast.dump(ast.parse("10**10", mode="eval").body),
                                               ast.dump(ast.Constant(C))), "different denominator")
                tables["C"] = C
    check(set(tables) == {"C", "LOWER", "UPPER"}, "coefficient table names")
    return tables["LOWER"], tables["UPPER"]


def transition(table, t, y):
    """Evaluate a positively scaled drift numerator by the two possible moves.

    On the physical domain t = 256/(sqrt(n+1)+sqrt(n)) lies in (0,1).
    Write a = 256^2-t^2, b = 512t, c = 256^2+t^2, so sqrt(n) = a/b,
    sqrt(n+1) = c/b. Use y=x/sqrt(n). The step e has probability
    (c^2 + e*b*(b-a*y))/(2*c^2). Multiply the drift by 2*C*b^2*(a*c)^D.
    The result is a polynomial of degrees at most 4D+4 in t and d+1 in y.
    Integer evaluation outside the physical domain serves only to interpolate.
    """
    a, b, c = 256**2 - t*t, 512*t, 256**2 + t*t
    d = len(table[0]) - 1
    D = d + len(table) - 1
    value = 2 * C * b*b * (a*c)**D
    for i, row in enumerate(table):
        for j, p in enumerate(row):
            if p:
                value -= 2*p*b**i * a**(D+2-i) * c**D * y**j
                for e in (-1, 1):
                    value += (p*b**i * (a*y+e*b)**j * a**D * c**(D-i-j)
                              * (c*c+e*b*(b-a*y)))
    return value


def interpolation_matrix(degree, bernstein):
    """Lagrange interpolation from values at consecutive integers 0..degree.

    Power coefficients in y are ordinary. For t use the coefficients of
    (1+z)^degree P(z/(1+z)), equal to the Bernstein coefficients multiplied
    by positive binomial coefficients. Multiply both by degree! for integrality.
    """
    nodes = range(degree+1)
    columns = []
    for s in nodes:
        p = [1]
        for k in nodes:
            if k != s:
                slope = 1-k if bernstein else 1
                p = [slope*x-k*y for x, y in zip([0]+p, p+[0])]
        denominator = prod(s-k for k in nodes if k != s)
        columns.append([x * (factorial(degree)//denominator) for x in p])
    return list(zip(*columns))


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def positive_on_unit_interval(coef):
    """Check every Bernstein coefficient on equal closed subintervals."""
    d = len(coef)-1
    m = SUBDIVISIONS
    for k in range(m):
        # Coefficients of m^d P((k+u)/m) in powers of u.
        shift = [sum(coef[j]*comb(j, i)*k**(j-i)*m**(d-j) for j in range(i, d+1))
                 for i in range(d+1)]
        for b in range(d+1):
            value = sum(shift[i]*comb(b, i)*factorial(i)*factorial(d-i)
                        for i in range(b+1))
            check(value > 0, ("nonpositive Bernstein coefficient", k, b))


def certify(table, sign):
    d = len(table[0])-1
    check(len(table) == 3 and d in (8, 9), "table dimensions")
    for row in table:
        check(len(row) == d+1 and row[0] == 0 and
              all(type(p) is int for p in row), "table entries and absorption")
    L = 4*(d+len(table)-1)+4
    grid = [[sign*transition(table, t, y) for y in range(d+2)] for t in range(L+1)]
    state_matrix = interpolation_matrix(d+1, False)
    for idx, row in enumerate(interpolation_matrix(L, True)):
        by_state = [dot(row, col) for col in zip(*grid)]
        polynomial = [dot(r, by_state) for r in state_matrix]
        check(polynomial[-1] == 0, "highest power of y did not cancel")
        if idx < 2:
            check(not any(polynomial), "expected a double zero at t=0")
        else:
            # Check P(y) for 0<=y<=1, then z^d P(1/z) for 0<=z<=1.
            positive_on_unit_interval(polynomial[:-1])
            positive_on_unit_interval(polynomial[-2::-1])
    print("Sign verified", sign, "degree bounds before cancellation", L, d+1)


def propagate():
    """Floor each incoming total once. Separately bound absorbed mass below.

    The retained live distribution and the cumulative absorbed numerator are
    both lower bounds by positivity of transitions. Their difference from total
    mass bounds the full error, including all paths beyond the spatial cutoff.
    """
    live = [0]*(CUTOFF+2)
    live[1] = SCALE
    lo = hi = SCALE  # survival at time zero
    absorbed = 0
    for n in range(2, N+1):
        lo += sum(live)
        hi += SCALE-absorbed
        absorbed += live[1]//2
        nxt = [0]*(CUTOFF+2)
        for x in range(2-n%2, min(n, CUTOFF)+1, 2):
            nxt[x] = (live[x-1]*(n+2-x)+live[x+1]*(n+x))//(2*n)
        live = nxt
    missing = SCALE-absorbed-sum(live)
    check(0 <= lo <= hi and missing >= 0, "forward mass bounds")
    return lo, hi, missing, live


def potential(table, x, absolute=False):
    return sum((abs(p) if absolute else p)*Q(x, ROOT_N)**j * Q(ROOT_N)**(2-i)
               for i, row in enumerate(table) for j, p in enumerate(row) if p)/C


def bound(table, sign, truncated, missing, live):
    visible = sum(m*potential(table, x) for x, m in enumerate(live) if m)
    penalty = missing*potential(table, N, absolute=True)
    return (truncated + visible - sign*penalty)/SCALE


if __name__ == "__main__":
    lower, upper = read_tables()
    certify(lower, 1)
    certify(upper, -1)
    lo, hi, missing, live = propagate()
    L = bound(lower, 1, lo, missing, live)
    U = bound(upper, -1, hi, missing, live)
    check(Q(1032025, 100000) < L < U < Q(1032029, 100000), "claimed enclosure")
    print("Missing probability at most", missing, "/", SCALE)
    print("Outward bounds in units of 10^(-12)", L*10**12//1, -(-U*10**12//1))
