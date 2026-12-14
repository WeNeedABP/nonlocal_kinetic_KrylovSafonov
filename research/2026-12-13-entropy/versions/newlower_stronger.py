"""Further improvement by angular projection. Same notation as newlower.md.

Claim R<=1+8/(6s+3) in every dimension, hence 17/9 for every order
and R=2 through 5/6. For s<=3/10 use the preceding theorem since
3s/4+3/8>=s+1/5. For the rest change only F and the goal as below.

In (1) replace the response integral over g of D_w^2 by the
square of E_g |D_w| (before Cauchy in y and phase). Keep the old
estimate for its integral with y^{-1-s}, and improve the second
integral against y^{-2-s}. For fixed phase and clock decompose D_w
as a constant, a centered quadratic and a residual in L² of the
standard Gaussian g. If the three norms are m,q,r then
(E_g |D_w|)^2 <= m²+(1-u)q²+(1+c u/(1-u-c))r², c=0.819,
0<=u<1-c. Indeed [C] §3 rotation implies the square of the absolute
first moment of a constant plus quadratic is <= m²+c q².
By duality any sign has its corresponding three norms M,Q,R with
M²+Q²/c<=1 (test all such quadratics) and M²+Q²+R²<=1.
Take the convex combination with coefficient c u/((1-u)(1-c))
on the first constraint, then weighted Cauchy against D_w.

On a single Fourier mode with z=yU, the total variance in g of
cos(g·v)-1, |v|²=2z, equals (1-e^{-2z})²/2. The centered quadratic
projection is -e^{-z}((g·v)²-|v|²)/2, hence squared norm 2z² e^{-2z}
by Gaussian integration. These calculations transfer by Plancherel.
Integrating these two squared norms over y^{-2-s} and dividing by
U^{1+s} Gamma(1-s)/s gives respectively
2^{1+s}(2^s-1)/(1+s) and s 2^s. Thus the residual is the latter
times da=2(2^s-1)/(s(1+s))-1. The permissible saving from F is
s 2^s u(1-c da/(1-u-c)), maximized over the finite displayed u's
and zero. It is less than F by positivity. The same certificate
below gives minimum squared slack 16129289498847/10^14.
"""
"""Exact certificate for the asymmetric split. Standard library, Python 3."""
from fractions import Fraction as Q
from math import factorial, comb
if not __debug__:
    raise RuntimeError("Enable assertions.")

a0 = Q(17,20)
# 5u - 1 + e^(-5u), Taylor to degree 21, times exp(au) to degree 8.
# The actual first factor is nonnegative. Thus this is a lower bound.
p = [Q(0)]*30
for j in range(2,22):
    for i in range(9):
        p[i+j] += Q(27,250)*Q((-5)**j, factorial(j))*a0**i/factorial(i)
p[2] -= 1
for N in [50]:
    coeff = [sum(c*Q(11,10)**i*comb(N-i,j-i) for i,c in enumerate(p) if i<=j)
             for j in range(N+1)]
    if min(coeff[2:])>0:
        print('N',N,'minimum',min(coeff[2:]));break
else: raise AssertionError
assert Q(1,a0*sum(Q(1,factorial(j)) for j in range(8))) < Q(27,50)*Q(9,11)
# Outward intervals. Endpoints are multiples of 10^-14.
B=10**14
class V:
    def __init__(self,lo,hi=None):
        self.l=lo
        self.h=lo if hi is None else hi
        assert self.l<=self.h
    def __add__(self,y):
        y=val(y)
        return V(self.l+y.l,self.h+y.h)
    __radd__=__add__
    def __neg__(self):
        return V(-self.h,-self.l)
    def __sub__(self,y):
        return self+-val(y)
    def __rsub__(self,y):
        return -self+y
    def __mul__(self,y):
        y=val(y)
        edges=(self.l*y.l,self.l*y.h,self.h*y.l,self.h*y.h)
        return V(min(edges)//B,-(-max(edges)//B))
    __rmul__=__mul__
    def __truediv__(self,y):
        y=val(y)
        assert y.l>0
        return self*V(B*B//y.h,-(-B*B//y.l))
    def __rtruediv__(self,y):
        return val(y)/self
    def __pow__(self,y):
        return exp(y*log(self))
def val(x):
    if isinstance(x,V):return x
    assert isinstance(x,int)
    return V(x*B)
def q(i,j):
    return val(i)/j
def small(x,y):
    x,y=val(x),val(y)
    return V(min(x.l,y.l),min(x.h,y.h))
def big(x,y):
    return -small(-val(x),-val(y))
def exp(x):
    # range reduction followed by Taylor; tail <= 2*2^-17/17!
    x=val(x)/8
    assert -B//2<=x.l<=x.h<=B//2
    v=val(1)
    for i in range(16,0,-1):v=1+x*v/i
    v+=V(-1,1)
    for _ in range(3):v*=v
    return v
def log(x):
    x=val(x)
    t=(x-1)/(x+1)
    assert -4*B//5<=t.l<=t.h<=4*B//5
    m=max(abs(t.l),abs(t.h))
    n=30 if m<=B//2 else 85
    # tail <= 2*r^(2n+1)/(1-r^2), r=1/2 or 4/5.
    w=t*t
    v=val(0)
    for i in range(2*n-1,0,-2):v=w*v+1/val(i)
    return 2*t*v+V(-1,1)
assert (sum(q(1,j) for j in range(1,21))-log(5)-log(4)-q(1,40)).l>q(577,1000).h
a=q(17,20)
j=q(3,5)
w=exp(-a*j)
def check(s):
    k=1/(4+4*s)
    E=1+s/k
    for n in range(1,5): E*=1-k*s/((n+s)*(n+k))
    E/=1+s*k/6
    u=1-s
    g=exp(q(423,1000)*u-q(3,10)*u*u)
    A=2-val(4)**s/2
    F=2*(val(4)**s-1)/(1+s)
    z=val(2)**s
    da=2*(z-1)/(s*(1+s))-1
    gain=val(0)
    for i in (4,7,9,11,13,15,16,17):
        j0=q(i,100)
        gain=big(gain,j0*(1-q(819,1000)*da/(1-j0-q(819,1000))))
    F-=s*z*gain
    Dbar=q(27,50)*(1-(1-val(6)**(-k))/(5*k))
    D=small(Dbar,s*w/a)
    assert D.l>0 and (w-a*Dbar).l>0
    C=k*E*g*D**s*((w-a*D)/(1-a*j))**u
    h=small(j,q(1,5)+q(11,20)*s)
    t=big(q(29,20),q(13,5)-2*s)
    cost=E*(1-a)**(-k)/t**s*(A*exp(-a*h)/(1-a*h)+big(0,F*t-a*A/(1-a*h))*C)
    goal=1+2*(s*q(3,4)+q(3,8))
    return (goal*goal-cost).l
n=2000
lo,i=min((check(V(i*B//n,(i+1)*B//n)),i) for i in range(3*n//10,n))
print("Minimum certified squared slack",lo,"/",B,"at",i,"/",n)
assert lo>0

