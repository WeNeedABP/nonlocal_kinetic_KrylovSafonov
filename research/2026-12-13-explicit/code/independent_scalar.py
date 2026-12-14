"""Direct monomial arithmetic for the scalar certificate, independent of Newton differences.

Run python3 -B work/independent_scalar.py at the workspace root. The inputs
are the displayed rational formulas in the covariance paper. The SHA256
digest at the end is for comparison with code/scalar_result.txt.
"""
from fractions import Fraction as F
from hashlib import sha256
from math import comb, factorial
from itertools import zip_longest


class Poly(tuple):
    """Rational coefficients in ascending degree."""

    def __new__(cls, values):
        if isinstance(values, (int, F)):
            values = [values]
        data = list(map(F, values))
        while len(data) > 1 and not data[-1]:
            data.pop()
        return tuple.__new__(cls, data)

    def __add__(self, q):
        return Poly(x + y for x, y in zip_longest(self, Poly(q), fillvalue=0))

    __radd__ = __add__

    def __neg__(self):
        return Poly(-x for x in self)

    def __sub__(self, q):
        return self + (-q)

    def __rsub__(self, q):
        return q + (-self)

    def __mul__(self, q):
        q = Poly(q)
        output = [F(0)] * (len(self) + len(q) - 1)
        for i, x in enumerate(self):
            for j, y in enumerate(q):
                output[i + j] += x * y
        return Poly(output)

    __rmul__ = __mul__

    def __pow__(self, n):
        assert isinstance(n, int) and n >= 0
        ans = Poly(1)
        for _ in range(n):
            ans = ans * self
        return ans


def log_interval(t):
    q = 2 * sum(t**i/i for i in range(1, 22, 2))
    return q, q + 2*t**23/(23*(1-t**2))


def elementary_bounds():
    _, log2_hi = log_interval(F(1, 3))
    logb_lo, _ = log_interval(F(1, 5))
    _, log54_hi = log_interval(F(1, 9))
    assert 2 * log2_hi < F("1.387")
    assert 3 * log2_hi < F("2.08")
    assert logb_lo > F(".405")
    assert 4 * (3 * log2_hi + log54_hi) < F("9.22")
    assert F(1)/(1 - F("1.387")/8) < F(5, 4)
    # e > 27/10, 10^(1/4) < 9/5, pi > 3.
    assert sum(F(1, factorial(i)) for i in range(6)) > F(27, 10)
    assert F(9, 5)**4 > 10
    assert (4 / (F(9, 10)*F(27, 10)))**4 * F(9, 5) < 14
    assert F(105 * 14, 36) < 7**2
    h = F(1, 10000)
    assert F(1, 9) / (F(3, 2) + h) - 28*h > F(7, 100)


def taylor(x, n):
    return sum((x**i)*F(1, factorial(i)) for i in range(n+1))


def direct_expansion():
    s = Poly([0, 1])
    w = 4 * (1 + s)
    u = s * w
    x = F(1387, 1000) * s
    p = taylor(x, 7) + F(1, 4*factorial(7)) * x**7
    m = taylor(-F(81, 200)*s, 4)
    t = F(7, 100) * s * (F(339, 800) + F(461, 800)*s)**16
    # E_star = numerator / denominator.
    f1 = (1 + s) * (1 + w)
    f2 = (2 + s) * (1 + 2*w)
    numerator = (1 + u) * (f1 - s) * (f2 - s) * 4*w
    denominator = f1 * f2 * (4*w + s)
    # Compute (1+u)(2+u) H_star after multiplying out the bracket.
    den_h = (1 + u) * (2 + u)
    bracket = 1 + F(9, 16)*u + F(1, 16)*u**2 - F(3, 8192)*s*den_h
    scaled_h = (1 - F(5, 3)*s**2) * (1 - F(13, 200)*u)**32 * bracket
    base = w*(1 + s)
    difference = base*(8*s + F(1, 2)*p) - 3*(p - 1)*(1 + u)
    return (den_h * denominator * difference
            + base * numerator * (scaled_h - den_h*(m - t)))


def main():
    elementary_bounds()
    a = direct_expansion()
    n = 100
    assert len(a) - 1 <= n
    # Expand sum_i a_i x^i (1+x)^(n-i) directly by the binomial theorem.
    b = [sum(a[i] * comb(n-i, j-i) for i in range(min(len(a), j+1)))
         for j in range(n+1)]
    assert not b[0] and all(c > 0 for c in b[1:])
    print("degree of P_0", len(a)-1)
    print("sign counts (-,0,+)", sum(c < 0 for c in b),
          b.count(0), sum(c > 0 for c in b))
    print("first positive", b[1])
    print("coefficient sha256", sha256("".join(f"{c}\n" for c in b).encode()).hexdigest())


if __name__ == "__main__":
    main()
