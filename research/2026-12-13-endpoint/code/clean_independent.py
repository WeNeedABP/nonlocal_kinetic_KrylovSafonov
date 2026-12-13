#!/usr/bin/env python3
"""Version 1.0. Direct coefficient proof for clean.tex, blob bbeb810a.
Run with Python 3.9+ and no packages. Use --full to print each coefficient.
All identities use Q[r] or its field of fractions. No sampling or interpolation.
"""
from fractions import Fraction as Q
from math import factorial
import sys

if not __debug__:
    raise RuntimeError("Enable Python assertions for this certificate.")


# Polynomials as ascending coefficients. Zero is the empty tuple.
def trim(a):
    i = len(a)
    while i and a[i-1] == 0:
        i -= 1
    return tuple(a[:i])


def plus(a, b):
    out = [Q(0)] * max(len(a), len(b))
    for p in (a, b):
        for i, v in enumerate(p):
            out[i] += v
    return trim(out)


def times(a, b):
    out = [Q(0)] * (len(a) + len(b))
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] += x*y
    return trim(out)


class Rational:
    def __init__(self, n, d=(1,)):
        self.n = trim([Q(x) for x in n])
        self.d = trim([Q(x) for x in d])
        assert self.d

    def __add__(self, b):
        b = lift(b)
        return Rational(plus(times(self.n, b.d), times(self.d, b.n)), times(self.d, b.d))

    def __neg__(self):
        return Rational(tuple(-x for x in self.n), self.d)

    def __sub__(self, b):
        return self + (-b)

    def __rsub__(self, b):
        return b + (-self)

    def __mul__(self, b):
        b = lift(b)
        return Rational(times(self.n, b.n), times(self.d, b.d))

    def __truediv__(self, b):
        b = lift(b)
        return self * Rational(b.d, b.n)

    def __rtruediv__(self, b):
        return lift(b) / self

    def __pow__(self, j):
        assert j >= 0
        p = lift(1)
        for _ in range(j):
            p *= self
        return p

    def __eq__(self, b):
        return not (self - b).n

    def polynomial(self):
        # Ordinary long division with an exact zero-remainder check.
        a, b = self.n, self.d
        q = [Q(0)] * (len(a) - len(b) + 1)
        while len(a) >= len(b):
            j = len(a) - len(b)
            q[j] = a[-1] / b[-1]
            a = plus(a, (Q(0),)*j + tuple(-q[j]*v for v in b))
        assert not a and times(q, b) == self.n
        return Rational(q)

    __radd__ = __add__
    __rmul__ = __mul__


def lift(x):
    if isinstance(x, Rational):
        return x
    assert isinstance(x, (int, Q))
    return Rational((x,))


def value(p, u):
    return sum(c * u**j for j, c in enumerate(p.polynomial().n))


def check_scalar_inputs():
    # Extra checks for numerical inputs of (8). Each exp partial sum is lower.
    def partial(x):
        return sum(Q(x)**j / factorial(j) for j in range(8))
    assert Q(3, 7) < Q('.158') * partial(1)
    assert partial('.442') > Q(14, 9) and Q('.942')**2 / 6 < Q('.158')
    assert Q('.279') * partial('1.279') > 1
    g, sigma = Q(57, 25), Q(9, 10)
    assert g**2/72 < Q(1, 10)
    for k, bound in [(1, '.0112'), (2, '.0109')]:
        h = 4 // k
        terms = [g**(2*m-2) / (factorial(2*m+1)*(2*m+2)**2)
                 * ((h+2-sigma)/(h*m+2-sigma))**k for m in (1, 2, 3)]
        assert terms[0] == Q(1, 96)
        assert terms[1] < Q('.000687' if k == 1 else '.000445')
        assert terms[2] < Q('.000034' if k == 1 else '.000016')
        assert terms[0] + terms[1] + terms[2]*Q(10, 9) < Q(bound)


def from_nine(r):
    sigma, ell, g = 2/(1+r), Q(1, 2)+r, Q(57, 25)
    # Divide mu and b_0^2 by 1-delta before extracting both coefficients.
    mu = (1+3*r)/(10*(1+3*r/4))
    b2 = 2*g/(5*(1+r/2))
    prefactor = (1+1/ell)*g**3/b2
    entropy = (1+ell)*Q('.158')/(4*mu)
    taylor = sigma*prefactor*Q('.0112')/(6-sigma)
    large = sigma*Q('.558')/(sigma*b2)
    A = entropy + taylor + large
    B = sigma*prefactor*Q('.0109')/(4-sigma)**2
    # Compare with clean.tex only after extraction.
    assert entropy == Q('.395')*(1+ell)*(1+3*r/4)/(1+3*r)
    assert taylor == Q('.0727776')*(1+1/ell)*(1+r/2)/(1+3*r/2)
    assert large == Q('.558')/Q('.912')*(1+r/2)
    assert B == Q('.0708282')*(1+1/ell)*(1+r/2)*(1+r)/(1+2*r)**2
    return A, B


def polys(r):
    A, B = from_nine(r)
    a = (1+2*r)**2*(1+3*r)*(2+3*r)
    n = (a*A).polynomial()
    # Scale the constant, linear and quadratic coefficients in the margin.
    delta = 2 - 2/(1+r)
    scale = 12*r*a
    W = (scale*A/4).polynomial()
    X = (scale*(1/delta - A*(1+r)/(3*r))).polynomial()
    Y = (scale**2*B).polynomial()
    assert X == (6*a-4*n)*(1+r) and W == 3*r*n
    assert [len(p.n)-1 for p in (a, n, X, W, Y)] == [4, 5, 6, 6, 10]
    assert all(v > 0 for v in n.n) and all(v > 0 for v in Y.n[2:])
    return X, W, Y


def transformed(p, u, v):
    # Direct homogeneous substitution in the power basis, t is indeterminate.
    t = Rational((0, 1))
    coeff = p.polynomial().n
    assert len(coeff) <= 13
    out = sum(c*(u+v*t)**j*(1+t)**(12-j) for j, c in enumerate(coeff))
    b = out.polynomial().n
    assert len(b) == 13 and b[0] == value(p, u) and b[12] == value(p, v)
    return b


def all_orders(x):
    # First let x be the variable r. Both sides are affine in dimension d.
    p = Q(5, 6) + 2*(1+x)/3
    assert p == Q(3, 2) + 2*x/3
    assert 12*x*(p-Q(3, 4)) == 8*x**2+9*x
    assert -12*x*(1+x)/(3*x) == -4*(1+x)
    # Parameterize the intersection by the positive r = x. At the crossing
    # 16*d*r+9*d-4 is positive for d >= 1 and is the positive square root.
    d = 4*(1+x)/(8*x**2+9*x)
    b = 9*d - 4
    root = 16*d*x + b
    assert p == Q(3, 4) + (1+x)/(3*d*x)
    assert root**2 == b**2 + 128*d
    assert p == Q(3, 2) + 16/(3*(b+root))
    # Now use x as formal d and check the simpler all-order bound.
    d = x
    b = 9*d - 4
    r0 = 4/(9*d)
    assert 8*d*r0**2+b*r0-4 == -16/(81*d)
    assert 2*r0/3 == 8/(27*d)


def main():
    check_scalar_inputs()
    r = Rational((0, 1))
    X, W, Y = polys(r)
    mid, end = Q(2, 5), Q(1, 2)
    for name, p, u, v, skip, lower in [
            ('XW-Y', X*W-Y, Q(0), mid, 1, 2),
            ('W-X', W-X, mid, end, 0, 8),
            ('(X+W)^2-4Y', (X+W)**2-4*Y, mid, end, 0, 106)]:
        c = transformed(p, u, v)
        assert all(i == 0 for i in c[:skip]) and min(c[skip:]) > lower
        print(name, 'degree', len(p.polynomial().n)-1,
              'c0', c[0], 'c12', c[12], 'min over j >=', skip,
              '=', min(c[skip:]), 'at j =', c.index(min(c[skip:])))
        if '--full' in sys.argv:
            print(' '.join(map(str, c)))
    assert value(X+W, mid) > 0
    print('X+W at 2/5 =', value(X+W, mid))
    all_orders(r)
    print('All rational checks passed.')


if __name__ == '__main__':
    main()
