"""Direct monomial arithmetic for the pairing certificate, independent of Newton differences.

Run python3 -B work/independent_pairing.py at the workspace root. The inputs
are the rational bounds for the pairing argument. The SHA256
digest at the end is for comparison with code/pairing_result.txt.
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
    # 4 = 2^2, 5/2 = 2*(5/4), 10^4 = (2^3*(5/4))^4.
    _, log2_hi = log_interval(F(1, 3))
    log54_lo, log54_hi = log_interval(F(1, 9))
    assert 2 * log2_hi < F("1.3863")
    assert log54_lo > F(".2231")
    assert log2_hi + log54_hi < F(".917")
    assert 4 * (3 * log2_hi + log54_hi) < F("9.22")
    assert F(1)/(1 - F("1.3863")/10) < F(6, 5)


def taylor(x, n):
    return sum((x**i)*F(1, factorial(i)) for i in range(n+1))


def direct_expansion():
    s = Poly([0, 1])
    w = 4 + 4*s
    u = 4*s + 4*s**2
    x = F(13863, 10000) * s
    p = taylor(x, 9) + F(1, 5*factorial(9)) * x**9
    m = F(5, 6)*taylor(-F(2231, 10000)*s, 4)
    t = F(7, 100) * (3*s**2 - 2*s**3) * (F(1139, 1600) + F(461, 1600)*s)**32
    # E_star = numerator / denominator. Expand (nw+1)(n+s)-s = n(nw+1+u).
    numerator = (1 + u) * 6*w
    denominator = 6*w + s
    for j in range(1, 5):
        numerator *= j * (j*w + 1 + u)
        denominator *= (j*w + 1) * (j + s)
    # Multiply out the bracket of (1+u)(2+u) H_star.
    den_h = 2 + 3*u + u**2
    bracket = F(19, 15) + F(1498, 3125)*u + F(113, 37500)*u**2
    scaled_h = (1 - F(5, 3)*s**2) * (1 - F(917, 32000)*u)**32 * bracket
    base = 4*(1 + s)**2
    difference = (base * (24*s + (4-s)*F(1, 5)*(3*p - 2))
                  - 3*(4-s)*(p - 1)*(1 + u))
    return (den_h * denominator * difference
            + (4-s) * base * numerator * (scaled_h - den_h*(m - t)))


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
