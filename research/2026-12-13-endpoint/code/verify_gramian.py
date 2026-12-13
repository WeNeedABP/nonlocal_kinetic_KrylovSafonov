"""Exact arithmetic checks for gramian.md, revision 2, and its dimension refinement.
Run with Python 3. All inputs and comparisons are rational, including root brackets.
The analytic estimates are inputs. Equation numbers refer to the proof.
"""
from fractions import Fraction as Q
from math import factorial

if not __debug__:
    raise RuntimeError("Run without -O so assertions are enabled.")

REV = "e91fca66b978161241e1228f316e9fe748ff0010"
print("Gramian revision 2, Git blob", REV)

# (1) Divide a,b,c,mu,r by c so c=1. Then (1-delta)/c=w.
# Each identity below becomes affine in rho after cancelling denominators.
# Two values therefore certify each identity over the full interval.
for t in (Q(0), Q(6, 5)):
    w = 2 + 3*t/2
    b = 2/(3*(2+t))
    a = 5*b/(3*(3+t))
    assert 2*b - (3+t)*a == b/3 and (2+t)*b - 1 == -Q(1, 3)
    assert -(1+t) - 1/(3*b) == -w
    assert 1+t - (2+t)**2*b*b/((3+t)*a) == (1+3*t)/5
    assert (2+t)*(1-b*b/a) == 2*w/5
print("(1) Normalized shear rows, Schur complements and inverse passed")

# (2) and large marks. Truncated positive exponential series give lower bounds.
def exp_lower(x):
    return sum(x**i/factorial(i) for i in range(8))

drift, tail = Q(".158"), Q(".279")
assert 2*Q(7, 3) < 5
assert Q(3, 7) < drift*exp_lower(Q(1))
assert Q(14, 9) < exp_lower(Q(".45"))
assert (Q(1, 2) + Q(".45"))**2 / 6 < drift
assert tail*exp_lower(1+tail) > 1
print("(2) Entropy loss 0.158 and paired large-mark cost 0.279 passed")

# (5)-(7) Normalized moments. The two radial integrals in the second
# expression each have power z^(2m) against dm, giving 2m+2-sigma.
# Ratios (a-sigma)/(b-sigma) decrease with sigma for b>=a.
g, s0 = Q(57, 25), Q(9, 10)
assert 2/(1+Q(6, 5)) > s0
assert g*g/72 < Q(1, 10)  # ratio from m>=3, all other factors <=1
k1, k2 = Q(".0112"), Q(".0109")
for j, cap, second, third in [
    (1, k1, Q(".000687"), Q(".000034")),
    (2, k2, Q(".000445"), Q(".000016")),
]:
    terms = []
    for m in (1, 2, 3):
        a = g**(2*m-2)/(factorial(2*m+1)*(2*m+2)**2)
        radial = (6-s0)/(4*m+2-s0) if j == 1 else (4-s0)/(2*m+2-s0)
        terms.append(a*radial**j)
    u, v, w = terms
    assert u == Q(1, 96) and v < second and w < third
    assert u + second + Q(10, 9)*third < cap
    print(f"(7) Sum {j} <= {u+v+Q(10,9)*w} < {cap}")

# (8)-(11) Constants at l=1/2. The difference quotient for A_rho-A_0
# increases with rho. The numerator of B_rho's shape factor is bounded
# coefficientwise by its denominator 1+4*rho+4*rho^2.
ell = Q(1, 2)
b0 = 2*g/5  # b0^2 after factoring out (1-delta)/(1+rho/2)
p = (1+ell)*drift*10/4
f = (1+1/ell)*g**3/(2*b0)
a, b, c = f*k1, f*k2, 2*tail/b0
assert (b0,p,a,b) == tuple(map(Q, (".912",".5925",".2183328",".2124846")))
top = Q(6, 5)
assert -Q(9,4)*p/(1+3*top) - a/(1+3*top/2) + c/2 < 0
A, B = Q(57, 40), Q(".213")
assert p+a+c < A and b < B
print(f"(10)-(11) A_rho <= {p+a+c} < {A} and B_rho <= {b} < {B}")

# Put z=1/sqrt(d) in (0,1], M=z^2/Delta, x=A(R-1), y=B Delta.
# The stronger bound R<=1-37z/57+20z^2/(57(1-s)) gives
# 0<=x<=M-Hz, H=37/40. The original gives x<=M-H<=M-Hz.
# Thus Delta<=z/H<=1/H, so rho<=20/17. Since H>2 sqrt(B),
# x < M-2 sqrt(My). This forces M>4y, so sqrt(x+y)+sqrt(y)<sqrt(M).
# The comparison stays strict at either proposed boundary and proves (12).
H = A*Q(37, 57)
assert H == A-Q(1, 2) == Q(37, 40) and A*Q(40, 57) == 1
assert (1/H)/(2-1/H) == Q(20, 17) < top
assert H**2-4*B == Q(29, 8000) > 0
print("(12) Both R bounds passed for all d>=1, including equality")
print("Refinement R <= 1 - 37/(57 sqrt(d)) + 20/(57 d (1-s))")
print("Strict squared slack H^2 - 4B =", H**2-4*B)

# Crossing with P at s=4/(6R-5). At R=3/2+u the equation becomes
# 342 d u^2 + (171 d + 222 L - 120) u - 80 = 0,
# where L=d for (A), L=sqrt(d) for the stronger bound.
# Strictly increasing for u>=0. For L=sqrt(d) compare by squaring
# only when the rational part of the polynomial is strictly negative.
def positive(d, u, refined):
    v = 342*d*u*u + (171*d-120)*u - 80
    if not refined:
        return v + 222*d*u > 0
    return v >= 0 or d*(222*u)**2 > v*v

scale = 10**12
def bracket(d, refined):
    lo, hi = 0, scale
    while hi-lo > 1:
        mid = (hi+lo)//2
        if positive(d, Q(mid, scale), refined):
            hi = mid
        else:
            lo = mid
    assert not positive(d, Q(lo, scale), refined)
    assert positive(d, Q(hi, scale), refined) and hi < scale//2
    return f"[1.{scale//2+lo:012d}, 1.{scale//2+hi:012d}]"

assert 342*Q(80,393) < 120  # original all-order lower bound
print("All-order sufficient thresholds by crossing with the pairing bound")
for d in (1, 2, 3):
    print(f"d={d}    original {bracket(d, False)}    refined {bracket(d, True)}")
print("All exact checks passed.")
