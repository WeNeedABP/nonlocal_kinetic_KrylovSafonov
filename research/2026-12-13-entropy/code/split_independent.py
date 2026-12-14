"""Independent exact verification of angular.tex (finite), and [U] (3).

Input formulas: research/2026-12-13-entropy/proof/angular.tex,
blob 6d688b91de4473423c3cf0d5f9c464cb9b2c4a36, and proof/newlower.md,
blob 3d63269fce39d039c90091dcdf7895098827e1b3. No imports, output, or
arithmetic routines from the supplied certificates are used here.

Run python3 -B work/split_independent.py. All bounds are rational.
Power bounds use dyadic exponents and directed integer square roots.
Subintervals are chosen by recursive bisection with common endpoints.
"""
from fractions import Fraction as Q
from functools import lru_cache
from math import factorial, isqrt

if not __debug__:
    raise RuntimeError("Use Python without -O")


def taylor(x, n):
    term = total = Q(1)
    for j in range(1, n+1):
        term *= x / j
        total += term
    return total


# For degree 16 at 1, every ratio in the tail is <= 1/17.
e_lo = taylor(Q(1), 16)
e_hi = e_lo + Q(1, 16*factorial(16))
a, t = Q(17,20), Q(29,20)
w_lo, w_hi = (taylor(Q(-51,100), n) for n in (15, 16))
den = Q(49,100)
precision, bits = 2**56, 37


def rounded(n, d, upper):
    return -(-n//d) if upper else n//d


@lru_cache(maxsize=20000)
def power(x, p, upper):
    """One-sided bound for a positive rational to a rational power in [0,1]."""
    assert x > 0 and 0 <= p <= 1
    if x == 1 or p in (0,1):
        return x if p == 1 else Q(1)
    # Round exponent up for an upper bound if x>1, down if x<1.
    m = rounded(p.numerator << bits, p.denominator, upper == (x>1))
    if m == 1 << bits:
        return x
    root = rounded(x.numerator*precision, x.denominator, upper)
    assert root > 0
    acc = precision
    for i in reversed(range(bits)):
        n = root*precision
        root = isqrt(n)
        if upper and root*root < n:
            root += 1
        if (m>>i) & 1:
            acc = rounded(acc*root, precision, upper)
    return Q(acc, precision)


def lower(x, p):
    return power(x, p, False)


def upper(x, p):
    return power(x, p, True)


def moment():
    # For u>0, (u-(1-exp(-5u))/5)/u^2 = 5 int_0^1 (1-v) exp(-5uv) dv.
    # Both sides after division by u^2 decrease. Use the adverse endpoints.
    margin = Q(1)
    for i in range(1100):
        l, r = Q(i,1000), Q(i+1,1000)
        right = Q(27,250)*(5*r-1+taylor(-5*r,27))/(r*r)
        left = taylor(-a*l,16)
        margin = min(margin, right-left)
    assert margin > Q(1,1000)
    # u >= 11/10. Divide both sides by u and use max u exp(-au).
    assert 1/(a*e_lo) < Q(27,50)*Q(9,11)
    print("[U] (3) normalized slack on 1100 intervals, floor in 1e-9 units:",
          int(margin*10**9))


def preliminaries():
    assert e_lo > Q(2718,1000)
    assert (2/(a*e_lo))**2 < Q(3,4)
    assert (3/(a*e_lo))**3 < Q(11,5)
    # H20 - 1/40 - .577 > log(20) by a positive partial exponential sum.
    arg = sum(Q(1,j) for j in range(1,21)) - Q(1,40) - Q(577,1000)
    assert arg > 0 and taylor(arg,24) > 20
    assert Q(1,4)+Q(1,9)+Q(1,16)+Q(1,25)+Q(1,6) > Q(3,5)
    # Verify the reduced constants in H and in F2.
    c, u1, u2, delta = Q(7,10), Q(149,500), Q(3,20), Q(1,40)
    r1, r2 = (c*u/(1-c-u) for u in (u1,u2))
    assert r1 == Q(1043,10) and r2 == c
    assert 2*(u1-u2) == Q(37,125)
    assert 2*delta*Q(3,4) == Q(3,80)
    assert (r1-r2)*Q(2,3)*delta**2*Q(11,5) == Q(2849,30000)
    assert 9-(1+2*Q(999,1000))**2 < Q(21,1000)


def bounds(l, r):
    """Lower bounds on [l,r]. All rational expressions are evaluated exactly."""
    assert Q(7,10) <= l < r <= 1
    kl, kh = 1/(4*(1+r)), 1/(4*(1+l))
    # s*k increases, k decreases. Each retained product factor is positive.
    E = (1+r/kl)/(1+l*kh/18)
    for n in range(1,17):
        E *= 1-l*kh/((n+r)*(n+kh))
    # g's exponent increases with 1-s on [0,3/10].
    g = upper(e_hi, Q(423,1000)*(1-l)-Q(3,10)*(1-l)**2)
    zl, zh = lower(2,l), upper(2,r)
    Al, Ah = 2-zh**2/2, 2-zl**2/2
    assert 0 <= Al <= Ah
    dl, dh = 2*(zl-1)/(r*(1+r))-1, 2*(zh-1)/(l*(1+l))-1
    cl, ch = Q(3,20)-Q(7,10)*dh, Q(3,20)-Q(7,10)*dl
    assert 0 < cl <= ch
    Bl = t*(2*(zl**2-1)/(1+r)-r*zh*ch)-a*Ah/den
    Bh = t*(2*(zh**2-1)/(1+l)-l*zl*cl)-a*Al/den
    assert 0 < Bl <= Bh
    # Dbar increases in k since (1-6^-k)/k = int_0^log6 exp(-k x) dx.
    Dl = Q(27,50)*(1-(1-lower(Q(1,6),kl))/(5*kl))
    Dh = Q(27,50)*(1-(1-upper(Q(1,6),kh))/(5*kh))
    Xl, Xh = (w_lo-a*Dh)/den, (w_hi-a*Dl)/den
    assert 0 < Dl <= Dh < 1 and 0 < Xl <= Xh < 1
    Sl = lower(Dl,r)*lower(Xl,1-l)
    Sh = upper(Dh,l)*upper(Xh,1-r)
    # H increases in D and s. Drop both loss terms in its upper bound.
    Hl = Q(37,125)*(Dl-Q(3,80)*(1-l)/(2-l))-Q(2849,30000)*(1-l)/(3-l)
    Hh = Q(37,125)*Dh
    assert 0 < Hl <= Hh
    gain_l = t*l*lower(Q(1,40),1-l)
    gain_h = t*r*upper(Q(1,40),1-r)
    Yl, Yh = Bl*Sl-gain_h*Hh, Bh*Sh-gain_l*Hl
    derivative = l/Dh - a*(1-l)/(w_lo-a*Dh)
    assert derivative > 0 and 0 < Yl <= Yh
    Yprime_l = Bl*Sl*derivative-Q(37,125)*gain_h
    cost_h = E*upper(Q(20,3),kh)*upper(Q(20,29),l)*(Ah*w_hi/den+kh*E*g*Yh)
    target_l = (1+2*min(l*(2-l),(3+l)/4))**2
    return Bl, Dl, Xl, Hl, Yl, Yprime_l, target_l-cost_h


def verify():
    # Split at the two changes of active denominator, include endpoints.
    edges = (Q(7,10),Q(3,4),Q(249,250),Q(1))
    leaves = []
    def visit(l,r):
        if r-l <= Q(1,128):
            b = bounds(l,r)
            if min(b[:-1]) > 0 and b[-1] > Q(23,1000):
                leaves.append((l,r,b))
                return
        if r-l < Q(1,10**7):
            raise ArithmeticError((l,r))
        m = (l+r)/2
        visit(l,m)
        visit(m,r)
    for l,r in zip(edges,edges[1:]):
        visit(l,r)
    assert leaves[0][0] == edges[0] and leaves[-1][1] == edges[-1]
    assert all(x[1] == y[0] for x,y in zip(leaves,leaves[1:]))
    assert sum(r-l for l,r,_ in leaves) == Q(3,10)
    print("Closed intervals:",len(leaves))
    print("Global lower bounds, floor in 1e-9 units:")
    for i,name in enumerate(("B","Dbar","X(Dbar)","H(Dbar)","Y(Dbar)","Y'(Dbar)","squared slack")):
        b,l,r = min((v[i],l,r) for l,r,v in leaves)
        assert b > 0
        print(name, int(b*10**9), "on",l,"to",r)
    print("Certified squared slack > 23/1000 on [7/10,1]")


if __name__ == '__main__':
    preliminaries()
    moment()
    verify()
