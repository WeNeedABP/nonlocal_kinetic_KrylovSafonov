"""Independent rational check of the two inequalities in angular.tex (dual).

Use Python 3.8+ without -O. No file imports or approximate evaluation.
The second test uses a half-angle variable and Bernstein subdivision.
"""
from fractions import Fraction as F
from math import comb, factorial

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

NUM = (-90291, 361150, -812593, -991705, 2450065, 3394255, -3467656, -5509710)
B = (F(0),) + tuple(F(n, 100000) for n in NUM)


def differences(values):
    """List the leftmost values of the forward difference table."""
    while values:
        yield values[0]
        values = [v - u for u, v in zip(values, values[1:])]


def cleared(n):
    """Use binomial ratios from the Hermite correlation directly."""
    raw = sum(b * comb(2*n, n-j) for j, b in enumerate(NUM, 1) if j <= n)
    return F(raw * factorial(n+8), comb(2*n, n) * factorial(n))


def hermite():
    assert sum(map(abs, B)) < 171
    initial = max((cleared(n), n) for n in range(1, 20))
    assert initial == (-4233600, 2)
    # The cleared ratio has degree <= 8. Use the Newton basis from 18.
    table = list(differences([cleared(n) for n in range(18, 27)]))
    assert len(table) == 9 and all(a.denominator == 1 and a < 0 for a in table)
    print("maximum through 19", initial[0], "at", initial[1])
    print("differences at 18", *table)


GOAL = F(3007, 10000)
PAD = F(1, 100000)
TERMS = 10
DEG = 18*2 + 2*(2*TERMS - 1)


def atan0(x):
    assert abs(x) <= F(1, 2)
    return sum((-1)**k * x**(2*k+1) / (2*k+1) for k in range(TERMS))


HALF = atan0(F(1, 2))
PI0 = 4*(HALF + atan0(F(1, 3)))


def test_poly(u):
    """Degree <= 74 polynomial on [0,1], with a positive denominator cleared."""
    x = (5*u - 3)/6
    t = 2*(HALF + atan0(x))
    d = 5*(1 + x*x)
    p = (4 + 6*x - 4*x*x)/d
    c = (3 - 8*x - 3*x*x)/d
    assert p*p + c*c == 1 and p >= 0 and c >= 0
    # G = pi^2*(v + sum b_j B_j - GOAL), t and pi replaced by polynomials.
    g = PI0**2*(2*p*p - GOAL) + 2*PI0*((1-2*p*p)*t - p*c)
    g += 2*B[1]*(t + p*c)**2
    # cos(theta_0)=-p, sin(theta_0)=c. Compute both by complex multiplication.
    co, si = -p, c
    for j in range(2, 9):
        co, si = -p*co - c*si, c*co - p*si
        g += 8*B[j]*((p*si/j + c*co)/(j*j-1))**2
    return (g - PAD)*d**18


def bernstein():
    """Recover the exact polynomial from degree+1 samples by Newton's formula."""
    values = [test_poly(F(i, DEG)) for i in range(DEG+1)]
    # basis is binom(DEG*u,k), as an ordinary power series in u.
    coef, basis = [F(0)]*(DEG+1), [F(1)]
    for k, v in enumerate(differences(values)):
        for i, term in enumerate(basis):
            coef[i] += v*term
        basis = [(DEG*b - k*a)/(k+1)
                 for a, b in zip(basis+[F(0)], [F(0)]+basis)]
    # u^k has Bernstein coefficients comb(i,k)/comb(DEG,k) at degree DEG.
    result = [sum(coef[k]*comb(i, k)/comb(DEG, k) for k in range(i+1))
              for i in range(DEG+1)]
    assert result[0] == values[0] and result[-1] == values[-1]
    for v in (F(1, 7), F(1, 2), F(5, 6)):
        assert test_poly(v) == sum(b*comb(DEG, i)*v**i*(1-v)**(DEG-i)
                                   for i, b in enumerate(result))
    return result


def positive_leaves(row, depth=0):
    """Cover both halves exactly using de Casteljau until positivity is visible."""
    if min(row) > 0:
        yield depth, min(row)
        return
    assert depth < 16, "Bernstein positivity test failed"
    left, right = [], []
    while row:
        left.append(row[0])
        right.append(row[-1])
        row = [(a+b)/2 for a, b in zip(row, row[1:])]
    yield from positive_leaves(left, depth+1)
    yield from positive_leaves(right[::-1], depth+1)


def angular():
    assert 1 + B[1]/2 > GOAL > F(3, 10)  # p >= 1
    # |G_pi| <= 22, |G_t| <= 20 on |pi|<=4, |t|<=2, 0<=p,c<=1.
    rem = F(1, (2*TERMS+1)*2**(2*TERMS+1))
    assert (22*8 + 20*4)*rem < PAD
    cover = list(positive_leaves(bernstein()))
    assert sum(F(1, 2**depth) for depth, _ in cover) == 1
    print("degree", DEG, "positive leaves", len(cover),
          "max depth", max(depth for depth, _ in cover))
    print("minimum Bernstein coefficient floor", min(v for _, v in cover)//1)
    print("all p >= 0: strict lower bound", GOAL)


if __name__ == "__main__":
    hermite()
    angular()
