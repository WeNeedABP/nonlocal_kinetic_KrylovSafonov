"""Exact checks for the angular improvement, including the unequal split moment. Standard library, Python 3."""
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
# Exact majorant for 7/10 <= s <= 1
dlt=q(1,40)
t=q(29,20)
u1,u2=q(149,500),q(3,20)
c=q(7,10)
def R(u):
    return c*u/(1-c-u)
def check(s):
    k=1/(4+4*s)
    E=1+s/k
    for n in range(1,17): E*=1-k*s/((n+s)*(n+k))
    E/=1+s*k/18
    u=1-s
    g=exp(q(423,1000)*u-q(3,10)*u*u)
    A=2-val(4)**s/2
    z=val(2)**s
    F=2*(val(4)**s-1)/(1+s)
    da=2*(z-1)/(s*(1+s))-1
    D=q(27,50)*(1-(1-val(6)**(-k))/(5*k))
    X=(w-a*D)/(1-a*j)
    S=D**s*X**u
    R0=t*(F-s*z*(u2-R(u2)*da))-a*A/(1-a*j)
    # Bound D by the contact value above. Check increasing dependence.
    assert D.l>0 and X.l>0 and R0.l>0
    derivative=S*(s/D-a*u/(w-a*D))
    assert (R0*derivative-2*t*s*(q(1,5)**u)*(q(1,8)**u)*(u1-u2)).l>0
    # Bounds (2/(a*e))^2 and (3/(a*e))^3. e>2.718.
    b2=q(3,4)
    b3=q(11,5)
    assert ((2/(a*q(2718,1000))) * (2/(a*q(2718,1000)))).h<b2.l
    x=3/(a*q(2718,1000))
    assert (x*x*x).h<b3.l
    gain=2*(u1-u2)*(D-2*u*dlt*b2/(2-s))
    gain-=(R(u1)-R(u2))*q(2,3)*u*dlt*dlt*b3/(3-s)
    Y=R0*S-t*s*(q(1,5)**u)*(q(1,8)**u)*gain
    assert Y.l>0
    cost=E*(1-a)**(-k)/t**s*(A*w/(1-a*j)+k*E*g*Y)
    goal=1+2*small((s+3)/4,s*(2-s))
    return (goal*goal-cost).l
n=10000
lo,i=min((check(V(i*B//n,(i+1)*B//n)),i) for i in range(7*n//10,n))
print("Minimum certified squared slack",lo,"/",B,"at",i,"/",n)
assert lo>0
