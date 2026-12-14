"""Gaussian quadratic absolute variance via eight angular harmonics.
Exact checks. Run Python 3 without -O. No external packages.
"""
from math import prod, factorial
from fractions import Fraction as Q
if not __debug__:
    raise RuntimeError('Enable assertions')

# Coefficients in units of 1/100000
b = [0,-90291,361150,-812593,-991705,2450065,3394255,-3467656,-5509710]
assert sum(map(abs,b)) < 171*100000
def poly(n):
    return sum(b[j]*prod(n-i for i in range(j))*prod(n+i+1 for i in range(j,8))
               for j in range(1,9))

# Expand poly(20+x) by multiplying each term directly.
def vector():
    out = [0]*9
    for j in range(1,9):
        c = [b[j]]
        for i in range(8):
            r = 20-i if i<j else 21+i
            c = [r*u+v for u,v in zip(c+[0],[0]+c)]
        out = [x+y for x,y in zip(out,c)]
    return out

print('Maximum for n=1,...,19',max(map(poly,range(1,20))))
print('Polynomial from 20 onwards',vector())
assert max(map(poly,range(1,20)))<=0 and max(vector())<=0

# Elementary outward fixed-point arithmetic, units 10^-14.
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

def val(x):
    if isinstance(x,V):return x
    assert isinstance(x,int)
    return V(x*B)
def q(i,j):
    return val(i)/j

def atan(n):
    return sum(Q((-1)**i,(2*i+1)*n**(2*i+1)) for i in range(18))
lower = 16*atan(5)-4*(atan(239)+Q(1,37*239**37))
upper = 16*(atan(5)+Q(1,37*5**37))-4*atan(239)
pi = V(int(B*lower),int(B*upper)+1)
assert 3*B < pi.l < pi.h < 32*B//10

def trig(t,shift):
    # shift 0 cosine through degree 22, shift 1 sine through degree 23
    assert Q(8,5)**24/factorial(24)<Q(1,B)
    x=t*t
    v=val(1)
    for i in range(11,0,-1):
        v=1-v*x/((2*i+shift)*(2*i+shift-1))
    return (t*v if shift else v)+V(-1,1)

def check(i,n):
    theta=pi*i/(2*n)
    p=trig(theta,1)
    r=trig(theta,0)
    v=4/pi*(theta/2-p*r/2+p*p*(pi/2-theta))
    h=[val(0),r]
    for _ in range(2,10):h.append(-2*p*h[-1]-h[-2])
    a=[val(0),2*(theta+p*r)/pi]
    for j in range(2,9):
        a.append(4/pi*(p*h[j]/j+(h[j+1]/(j+1)+h[j-1]/(j-1))/2))
    return (v+sum(b[j]*a[j]*a[j]/200000 for j in range(1,9))).l

N=2048
m,i=min((check(i,N),i) for i in range(N+1))
print("Nodal minimum lower bound",m,"/",B,"at",i,"/",N)
error=Q(2000,8)*(Q(8,5)/N)**2
assert Q(m,B)-error>Q(3,10)
assert 1+Q(b[1],200000)>Q(3,10)
print("Certified excess after interpolation",Q(m,B)-error-Q(3,10))
