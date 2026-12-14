"""Exact rational enclosure for the scalar inequality in scalar_opt.md."""
from fractions import Fraction as Q
from math import isqrt

SCALE = 10**11
lo = Q(69314718055, SCALE)
hi = lo + Q(1, SCALE)
log_series = sum(Q(2, (2*j+1)*3**(2*j+1)) for j in range(15))
assert lo < log_series < log_series + Q(9,4*31*3**31) < hi

def down(x):
    return Q(int(x*SCALE), SCALE)

def root(x):
    return Q(isqrt(int(x*SCALE**2)), SCALE)

def power(x):
    """Upper and lower bounds for 2**(-x), 0 <= x <= 2."""
    assert 0 <= x <= 2
    def taylor(y, n):
        v = Q(1)
        for j in range(n, 0, -1):
            v = 1-y*v/j
        return v
    return down(taylor(hi*x, 19)), down(taylor(lo*x, 18))+Q(1, SCALE)

def gap(l, r):
    # k ranges from a to b, s+k is increasing in s.
    a, b = 1/(4+4*r), 1/(4+4*l)
    y, z = l+b, r+a
    e = Q(1, SCALE)
    # Lower bound on the baseline after removal of the common pole.
    c = 6*a/(root(Q(27)) + root(15+12*r) + 2*e)
    v = 1/z-1 if z <= 1 else -Q(5,3)*(z-1)
    c += ((root(Q(27))-1)*a if v >= 0 else (root(Q(27))+e-1)*b)*v/2
    # Upper bound on the small-t finite part.
    rho = 5*(1+a)/6
    d = -root(3*a*(1+a))/(2*(2-l)*(1/rho+(2-l)/(3-l)))+b*(1+b)/(4*(2-r))
    # The two positive integrals on [1,2] decrease with s.
    pl, pu = power(l)
    p0 = (1-pl)/l if l else hi
    p1 = (2*pu-1)/(1-l)
    m = 3*(root(b/11)+e)
    ka = power(a)[1]
    assert m-1+ka > 0 and m/2-a/4 > 0
    d += ((m-1+ka)*p0 + (m/2-a/4)*(p1-p0))/2
    # Far tail using the smallest s and the smallest s+k.
    yl,yu = power(y)
    d += ((pu-pl**11)/l if l else 10*hi)/8
    d += ka**2*(yu-yl**11)/(8*y)+yu**11/y
    return c-d

if __name__ == '__main__':
    n = 2048
    lower, i = min((gap(Q(i,n), Q(i+1,n)), i) for i in range(n))
    print("Intervals", n)
    print("Minimum lower bound at index", i, "rounded down", down(lower))
    assert lower > Q(1,200)
