from fractions import Fraction as Q
from math import factorial, comb, lcm
a,t,l=Q(836,1000),Q(91,100),Q(368,10000)
def bernstein(p,L,U):
    n=len(p)-1
    terms=[Q(0)]*(n+1)
    if L==0:terms=[z*U**i/comb(n,i) for i,z in enumerate(p)]
    else:
        for i,z in enumerate(p):
            for j in range(i+1):
                terms[j]+=z*comb(i,j)*L**(i-j)*(U-L)**j/comb(n,j)
    den=lcm(*(x.denominator for x in terms))
    coefs=[(i,int(x*den)) for i,x in enumerate(terms) if x]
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
    return check([sum(c*comb(j,i) for i,c in coefs if i<=j) for j in range(n+1)])
for r,b,c,m,v in [(1,Q(487,100),Q(555742,10**6),Q(17577,10**6),Q(14770,10**6)),
                  (Q(9,10),Q(614,100),Q(531467,10**6),Q(17643,10**6),Q(15213,10**6))]:
    assert m*sum(Q(74,100)**i/factorial(i) for i in range(9))>l
    for L,U in ((0,1),(1,3),(3,10)):
        q=r.denominator if L==0 else 1
        n=59 if L==0 else (119 if L==1 else 239)
        j=32 if L==0 else 80
        p=[Q(0)]*(n*q+1)
        p[q]=v+c
        for i in range(1,n+1):p[i*q]+=c/b*(-b)**i/factorial(i)
        for i in range(1,j+1):p[q*i]+=(m*t**i-l*a**i)/factorial(i)
        p[q*(j+1)]-=2*l*a**(j+1)/factorial(j+1)
        if L==0: upper={q+r.numerator:Q(1)}
        elif r==1: upper={2:Q(1)}
        else:
            w=Q(1) if L==1 else Q(31,25)
            upper={1:w**9/10,2:Q(9,10)/w}
        for k,z in upper.items():
            for i in range(j+1):p[q*i+k]-=z*(-a)**i/factorial(i)
        print(r,L,U,bernstein(p,L,U))
from pathlib import Path
src=Path("research/2026-12-13-entropy/code/linear.py").read_text()
exec(src[:src.index("n=10000\ngrid")].replace('goal=1+4*s/(1+s)','goal=1+2/(q(13,25)+1/(2*s))'))
a,t,j,l=q(836,1000),q(9,5),q(61,100),q(368,10000)
w=exp(-a*j)
assert (2*a*q(2718,1000)*q(47,100)*q(47,100)).l>B
def margin(s,part):
    if part<=1:return check(s,part)
    k=1/(4+4*s)
    assert k.h<=q(5,32).h
    E=1+s/k
    for n in range(1,17): E*=1-k*s/((n+s)*(n+k))
    E/=1+s*k/q(1707 if part==4 else 1709,100)
    h=1-s
    z=val(2)**s
    A=2-z*z/2
    F=2*(z*z-1)/(1+s)
    da=2*(z-1)/(s*(1+s))-1
    u=q(16,100) if part==2 else q(18,100)
    F2=F-s*z*(u-res(u)*da)
    g=exp(q(423,1000)*h-q(322,1000)*h*h-q(67,1000)*h*h*h)
    G=(q(3,10)**(-2*k)-1)/k
    H0=(1-a)**(-k)
    def J(b,c,m,v):
        return q(v,10**6)+q(c,10**6)*(1-(1-(1+b)**(-k))/(b*k))+q(m,10**6)*G+l/k
    U=J(q(487,100),555742,17577,14770)
    T=J(q(614,100),531467,17643,15213)
    beta=t*F2-a*A/(1-a*j)
    assert beta.l>0
    if part==2 or part==3:
        b=10*a/q(85,100)
        M=(q(85,100)/a)**q(3,4)*(q(82,10000)+q(483,1000)*(1-(1-val(2)**(-k)*((1+b)/2)**(-k))/(b*k)))
        alpha=q(14,100)
        L=q(47,100)+l*H0/k if part==2 else M+l*H0/k
        R=M+l*H0/k if part==2 else T
        mu=4*(s-q(57,100)) if part==2 else q(20,3)*(s-q(785,1000))
    else:
        alpha=10*s-9
        L=val(0)
        R=T
        mu=10*h
    nu=1-alpha-mu if part<=3 else val(0)
    S=alpha*U+mu*R+nu*L
    b2=(1+k)/(a*q(2718,1000))
    b3=4*b2/(a*q(2718,1000))
    step=q(1,2)**h
    W=t*s*q(1,5)**h
    delta=q(1,5)
    slope=beta
    Y=beta*S
    for i in range(14):
        u1=(u+q(3,10))/2
        corr=2*(u1-u)*2*h*delta*b2/(2-s)
        corr+=(res(u1)-res(u))*q(2,3)*h*delta*delta*b3/(3-s)
        Y+=W*(corr-2*(u1-u)*U)
        slope-=2*W*(u1-u)
        delta/=2
        u=u1
        W*=step
    assert (slope-(1-alpha)*beta).l>0
    F0=A*w/(1-a*j)+k*E*g*Y
    F1=E*g*l*slope
    H=small(H0,F0/(2*F1))
    cost=E/t**s*H*(F0-F1*H)
    goal=1+2/(q(13,25)+1/(2*s))
    return (goal*goal-cost).l

for part,lo,hi,n in [(0,240,500,5000),(1,500,600,5000),(2,600,785,10000),
                     (3,785,914,20000),(4,914,960,40000),(4,960,975,200000),(4,975,1000,500000)]:
    assert B%n==0 and n%1000==0
    gap,i=min((margin(V(i*B//n,(i+1)*B//n),part),i) for i in range(lo*n//1000,hi*n//1000))
    print(part,lo,hi,"squared slack",gap,"/",B,"at",i,"/",n,flush=True)
    assert gap>0
