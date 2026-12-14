"""Rational certificate for s(2R-3) <= 1. Run with Python 3, assertions on."""
from fractions import Fraction as Q
from math import factorial, comb, lcm
if not __debug__:
    raise RuntimeError("Enable assertions.")


def moments(r, t, c, v):
    # x=u^(1/4), u <= (9/8)^4. Multiply by u*exp(a*u).
    # [(c+v)*u+c/t*(T_59(-tu)-1)] * T_12(au) - x^(4+r).
    a, h = Q(17,20), Q(9,8)
    N = 4*(59+12)
    poly = [Q(0)]*(N+1)
    for j in range(1,60):
        b = v if j==1 else c/t*(-t)**j/factorial(j)
        for i in range(13):
            poly[4*(i+j)] += b*a**i/factorial(i)
    poly[4+r] -= 1
    # x=h*z. Power coefficients to Bernstein coefficients of degree N.
    d = [b*h**i/comb(N,i) for i,b in enumerate(poly)]
    L = lcm(*(b.denominator for b in d))
    terms = [(i,int(L*b)) for i,b in enumerate(d) if b]
    bern = [sum(b*comb(j,i) for i,b in terms if i<=j) for j in range(N+1)]
    def check(row,n):
        if min(row)>=0:
            return 1,n
        assert n<18
        left, right = [row[0]], [row[-1]]
        while len(row)>1:
            row = [u+z for u,z in zip(row,row[1:])]
            left.append(row[0])
            right.append(row[-1])
        L1,h1 = check([w<<(N-i) for i,w in enumerate(left)],n+1)
        L2,h2 = check([w<<(N-i) for i,w in enumerate(right)][::-1],n+1)
        return L1+L2,max(h1,h2)
    assert a*h**4>1
    print("Power",r,"/ 4. Bernstein leaves and maximum depth",check(bern,0))


moments(3,Q(10),Q(483,1000),Q(82,10000))
moments(4,Q(26,5),Q(5316,10000),Q(0))
assert 1/(2*Q(17,20)*Q(2718,1000))<Q(47,100)**2
assert sum(Q(1,factorial(i)) for i in range(8))>Q(2718,1000)
assert sum(Q(1,j*j) for j in range(2,51))+Q(1,51)>Q(644,1000)
assert sum(Q(1,j**3) for j in range(2,11))+Q(1,2*11**2)>Q(201,1000)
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

def res(u):
    return q(7,10)*u/(q(3,10)-u)


def check(s,part):
    k=1/(4+4*s)
    E=1+s/k
    for n in range(1,17): E*=1-k*s/((n+s)*(n+k))
    E/=1+s*k/18
    h=1-s
    z=val(2)**s
    A=2-val(4)**s/2
    F=2*(val(4)**s-1)/(1+s)
    da=2*(z-1)/(s*(1+s))-1
    u=q(1,10) if part==0 else q(1,5)
    F2=F-s*z*(u-res(u)*da)
    assert F2.l>0
    if part==0:
        a=s/(k+s)
        cost=E*(1-a)**(-k)*exp(-s)*(F2/a)**s*(A/h)**h
    else:
        a=q(17,20)
        t=q(17,10)
        j=q(3,5)
        w=exp(-a*j)
        g=exp(q(423,1000)*h-q(322,1000)*h*h-q(67,1000)*h*h*h)
        D=q(5316,10000)*(1-(1-q(31,5)**(-k))/(q(26,5)*k))
        M=q(82,10000)+q(483,1000)*(1-(1-val(2)**(-k)*q(11,2)**(-k))/(10*k))
        beta=t*F2-a*A/(1-a*j)
        assert D.l>0 and M.l>0 and beta.l>0
        if part==1:
            S=(3-4*s)*q(47,100)+(4*s-2)*M
        else:
            S=4*h*M+(4*s-3)*D
        Y=beta*S
        if part==3:
            u1=q(297,1000)
            delta=q(1,40)
            W=t*s*q(1,5)**h*q(1,8)**h
            gain=2*(u1-u)*(D-2*h*delta*q(3,4)/(2-s))
            gain-=(res(u1)-res(u))*q(2,3)*h*delta*delta*q(11,5)/(3-s)
            assert (beta*(4*s-3)-2*W*(u1-u)).l>0
            Y-=W*gain
        assert Y.l>0
        cost=E*(1-a)**(-k)/t**s*(A*w/(1-a*j)+k*E*g*Y)
    goal=1+4*s/(1+s)
    return (goal*goal-cost).l


n=10000
grid=[n//4,n//2,3*n//4,153*n//200,n]
for part,(lo,hi) in enumerate(zip(grid,grid[1:])):
    L,i=min((check(V(i*B//n,(i+1)*B//n),part),i) for i in range(lo,hi))
    print("Part",part,"squared slack",L,"/",B,"at",i,"/",n,flush=True)
    assert L>0
