from fractions import Fraction as Q
from math import factorial, comb, lcm
a,b,t=Q(17,20),Q(26,5),Q(91,100)
c,h,l,v=Q(538,1000),Q(198,10000),Q(36,1000),Q(128,10000)
assert h*sum(Q(3,5)**i/factorial(i) for i in range(9))>l
n=199
poly=[Q(0)]*(n+1)
poly[1]=v+c
for i in range(1,n+1):
    poly[i]+=c/b*(-b)**i/factorial(i)
for i in range(1,81):
    poly[i]+=(h*t**i-l*a**i)/factorial(i)
poly[81]-=2*l*a**81/factorial(81)
for i in range(81):
    poly[i+2]-=(-a)**i/factorial(i)
terms=[a*10**i/comb(n,i) for i,a in enumerate(poly)]
den=lcm(*(x.denominator for x in terms))
coefs=[int(x*den) for x in terms]
def check(row,d=0):
    if min(row)>=0:
        return 1,d
    assert d<20
    left,right=[row[0]],[row[-1]]
    while len(row)>1:
        row=[x+y for x,y in zip(row,row[1:])]
        left.append(row[0])
        right.append(row[-1])
    a,b=check([v<<(n-i) for i,v in enumerate(left)],d+1)
    c,e=check([v<<(n-i) for i,v in enumerate(right)][::-1],d+1)
    return a+c,max(b,e)
print(check([sum(coefs[i]*comb(j,i) for i in range(j+1)) for j in range(n+1)]))
from pathlib import Path
src=Path("research/2026-12-13-entropy/code/linear.py").read_text()
exec(src[:src.index("def check(s,part):")])

def margin(s):
    k=1/(4+4*s)
    E=1+s/k
    for n in range(1,17): E*=1-k*s/((n+s)*(n+k))
    E/=1+s*k/q(1707,100)
    h=1-s
    z=val(2)**s
    A=2-z*z/2
    F=2*(z*z-1)/(1+s)
    da=2*(z-1)/(s*(1+s))-1
    u=q(1,5)
    F2=F-s*z*(u-res(u)*da)
    a=q(17,20)
    t=q(9,5)
    j=q(61,100)
    w=exp(-a*j)
    g=exp(q(423,1000)*h-q(322,1000)*h*h-q(67,1000)*h*h*h)
    l=q(36,1000)
    D0=q(128,10000)+q(538,1000)*(1-(1-q(31,5)**(-k))/(q(26,5)*k))
    D0+=q(198,10000)*(q(3,10)**(-2*k)-1)/k+l/k
    M=q(82,10000)+q(483,1000)*(1-(1-val(2)**(-k)*q(11,2)**(-k))/(10*k))
    beta=t*F2-a*A/(1-a*j)
    assert D0.l>0 and M.l>0 and beta.l>0 and F2.l>0
    u1=q(2997,10000)
    delta=q(1,125)
    W=t*s*q(1,5)**(3*h)
    correction=2*(u1-u)*2*h*delta*q(3,4)/(2-s)
    correction+=(res(u1)-res(u))*q(2,3)*h*delta*delta*q(11,5)/(3-s)
    F0=A*w/(1-a*j)+k*E*g*(4*h*beta*M+W*correction)
    F1=k*E*g*(beta*(4*s-3)-2*W*(u1-u))
    H=small((1-a)**(-k),k*(F0+F1*D0)/(2*F1*l))
    cost=E/t**s*H*(F0+F1*(D0-l*H/k))
    goal=1+2/(1+q(1,55)+h/4)
    return (goal*goal-cost).l

n=80000
L,i=min((margin(V(i*B//n,(i+1)*B//n)),i) for i in range(93*n//100,n))
print("Squared slack",L,"/",B,"at",i,"/",n)
assert L>0
