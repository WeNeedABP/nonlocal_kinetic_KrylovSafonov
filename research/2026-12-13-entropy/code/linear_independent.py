"""Independent rational check of the scalar inequalities for linear.py.

Run with Python 3.9 or later. Only integer and Fraction arithmetic is used.
Does not import the proposed certificate or use its subdivisions or outputs.
"""
from fractions import Fraction as F
from functools import lru_cache
from math import comb, factorial, lcm

if not __debug__:
    raise RuntimeError("Run without -O")


def prove_power(r, t, c, v):
    # Multiply by u, writing u=x^4. Drop e^(-t u) to T_61, and
    # increase e^(-a u) to T_14. This gives a lower polynomial.
    a = F(17, 20)
    N = 4 * 61
    p = [F(0)] * (N + 1)
    p[4] = c + v
    for j in range(1, 62):
        p[4*j] += (c/t) * (-t)**j / factorial(j)
    for j in range(15):
        p[4+r+4*j] -= (-a)**j / factorial(j)
    # On each [9b/128,9(b+1)/128], write x=(9/128)(b+y/(1+y)).
    # Certify coefficient signs after multiplying by (1+y)^N.
    p = [z * F(9, 128)**i for i, z in enumerate(p)]
    den = lcm(*(z.denominator for z in p))
    assert all(den % z.denominator == 0 for z in p)
    p = [int(z*den) for z in p]
    choose = [[comb(i, j) for j in range(i+1)] for i in range(N+1)]
    for b in range(16):
        bp = [b**i for i in range(N+1)]
        shift = [sum(p[i] * choose[i][j] * bp[i-j] for i in range(j, N+1))
                 for j in range(N+1)]
        vals = [sum(shift[j]*choose[N-j][i-j] for j in range(i+1))
                for i in range(N+1)]
        assert min(vals) >= 0 and vals[-1] > 0, (b, r)
    # Left moment decreases beyond cutoff, while proposed upper
    # bound increases by the monotonicity of (1-e^(-x))/x.
    assert a * F(9, 8)**4 > F(r, 4)
    print("moment", F(r,4), "checked 16 subintervals and monotone tail")


# Dyadic closed intervals, denominator H. Division encloses all corner
# quotients directly. exp and ln use monotonicity at each endpoint.
H = 1 << 96
def ceildiv(n, d):
    return -((-n)//d)


class Box:
    __slots__ = "lo","hi"

    def __init__(self, lo, hi):
        assert type(lo) == type(hi) == int and lo <= hi
        self.lo, self.hi = lo, hi

    def __neg__(self):
        return Box(-self.hi, -self.lo)

    def __add__(self, o):
        b = box(o)
        return Box(self.lo+b.lo, self.hi+b.hi)
    __radd__ = __add__

    def __sub__(self, o):
        return self + (-box(o))

    def __rsub__(self, o):
        return box(o) + (-self)

    def __mul__(self, o):
        b = box(o)
        p = (self.lo*b.lo, self.lo*b.hi, self.hi*b.lo, self.hi*b.hi)
        return Box(min(p)//H, ceildiv(max(p), H))
    __rmul__ = __mul__

    def __truediv__(self, o):
        b = box(o)
        assert b.lo > 0
        return Box(self.lo*H // (b.hi if self.lo >= 0 else b.lo),
                   ceildiv(self.hi*H, b.lo if self.hi >= 0 else b.hi))

    def __rtruediv__(self, o):
        return box(o) / self

    def __pow__(self, o):
        return ex(log(self)*o)


def box(x, d=1):
    if isinstance(x, Box):
        assert d == 1
        return x
    return Box(x*H//d, ceildiv(x*H, d))


def ex(x):
    # N = 2^40. (1+x/N)^N <= exp(x) <= (1-x/N)^(-N).
    x = box(x)
    N = 1 << 40
    assert -N*H < x.lo <= x.hi < N*H
    l = H + x.lo//N
    r = ceildiv(N*H*H, N*H-x.hi)
    for _ in range(40):
        l, r = l*l//H, ceildiv(r*r,H)
    return Box(l,r)


def log_base(n,d):
    # log(n/d) = sum q^j/j, q=(n-d)/n in [0,1/2].
    # After 64 terms, sum of tails <= 2^-64 by geometric series.
    assert d <= n <= 2*d
    l = r = H
    lo = hi = 0
    for j in range(1,65):
        l = l*(n-d)//n
        r = ceildiv(r*(n-d), n)
        lo += l//j
        hi += ceildiv(r,j)
    return Box(lo, hi+(H>>64))


LOG2 = log_base(2,1)


@lru_cache(None)
def log_scalar(z):
    assert z > 0
    k = z.bit_length()-1
    return (k-96)*LOG2 + log_base(z, 1<<k)


def log(x):
    x = box(x)
    return Box(log_scalar(x.lo).lo, log_scalar(x.hi).hi)


def residual(u):
    return 7*u/(3-10*u)


def tilted(k, t, c, v):
    return v + c*(1 - (1 - (1+t)**(-k))/(k*t))


def gap(s, region):
    k = 1/(4*(1+s))
    h = 1-s
    # Use the reciprocal form of each finite Euler factor.
    den = 1 + s*k/18
    for n in range(1,17):
        den = den*(1 + k*s/(n*(n+s+k)))
    E = (1+s/k)/den
    z = ex(LOG2*s)
    A = (4-z*z)/2
    u = box(1,10 if region==0 else 5)
    quadratic = s*z
    remainder = 2*z*(z-1)/(1+s) - quadratic
    projected = 2*(z*z-1)/(1+s) - u*quadratic + residual(u)*remainder
    assert projected.lo>0
    if region == 0:
        a = s/(s+k)
        t = (A*a)/(h*projected)
        cost = E * ((1+s/k)**k) * (t**(-s)) * (A/h) * ex(-s)
    else:
        a, j, t = box(17,20), box(3,5), box(17,10)
        gamma = ex(h*(423-h*(322+67*h))/1000)
        quarter3 = tilted(k, box(10), box(483,1000), box(82,10000))
        first = tilted(k, box(26,5), box(5316,10000), 0)
        assert min(quarter3.lo,first.lo)>0
        slope = t*projected - a*A/(1-a*j)
        assert slope.lo > 0
        if region == 1:
            weighted = slope*((3-4*s)*box(47,100) + (4*s-2)*quarter3)
        elif region == 2:
            weighted = slope*(4*h*quarter3 + (4*s-3)*first)
        else:
            other, delta = box(297,1000), box(1,40)
            weight = t*s*(delta**h)
            # Collect coefficient of actual D before substituting.
            coeff = (4*s-3)*slope - 2*(other-u)*weight
            assert coeff.lo > 0
            correction = 3*(other-u)/(2-s) + (residual(other)-residual(u))*delta*22/(15*(3-s))
            weighted = 4*h*quarter3*slope + coeff*first + weight*delta*h*correction
        assert weighted.lo > 0
        cost = E * ((1-a)**(-k)) * (t**(-s)) * (A*ex(-a*j)/(1-a*j) + k*E*gamma*weighted)
    target = (1+5*s)/(1+s)
    return (target*target-cost).lo


def partition(i, n, region):
    # Refine until each *closed* interval verifies its printed bound.
    value = gap(Box((H*i)//n, ceildiv(H*(i+1),n)),region)
    if value*100000 > H*(20095,5859,2483,2052)[region]:
        return (1,n,value)
    assert n < 128000
    left = partition(2*i, 2*n, region)
    right = partition(2*i+1, 2*n, region)
    return (left[0]+right[0], max(left[1],right[1]), min(left[2],right[2]))


if __name__ == "__main__":
    prove_power(3,F(10),F(483,1000),F(82,10000))
    prove_power(4,F(26,5),F(5316,10000),F(0))
    en = sum(F(1,factorial(i)) for i in range(9))
    a = F(17,20)
    assert 1/(2*a*en) < F(47,100)**2
    assert (2/(a*en))**2 < F(3,4) and (3/(a*en))**3 < F(11,5)
    assert (sum(box(1,j) for j in range(1,101))-log(100)-box(1,200)-box(577,1000)).lo>0
    for r, v in ((2,644),(3,201)):
        assert sum(F(1,j**r) for j in range(2,101))+F(1,(r-1)*101**(r-1))>F(v,1000)
    assert 9-(1+F(1200,601))**2 < F(1,50)
    grid = (250,500,750,765,1000)
    for region,(a0,a1) in enumerate(zip(grid,grid[1:])):
        results = [partition(i,1000,region) for i in range(a0,a1)]
        nleaf, maxden, margins = zip(*results)
        print("region",region,"leaves",sum(nleaf),"max denominator",max(maxden),
              "squared gap at least",min(margins)*10**12//H,"/ 10^12",flush=True)
