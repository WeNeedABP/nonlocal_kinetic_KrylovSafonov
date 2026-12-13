from pathlib import Path
src=Path("research/2026-12-13-entropy/code/linear.py").read_text()
exec(src[:src.index("n=10000\ngrid")].replace('goal=1+4*s/(1+s)','goal=1+2/(q(1,2)+q(13,25)/s)'))
a,t,j,l=q(836,1000),q(9,5),q(61,100),q(368,10000)
w=exp(-a*j)
assert (2*a*q(2718,1000)*q(47,100)*q(47,100)).l>B
def res(u):return q(6995,10000)*u/(q(3005,10000)-u)
def margin(s,part):
    if part==0:return check(s,part)
    k=1/(4+4*s)
    assert k.h<=q(17,100).h
    E=1+s/k
    for n in range(1,17): E*=1-k*s/((n+s)*(n+k))
    E/=1+s*k/q(1707 if part==4 else 1709,100)
    h=1-s
    z=val(2)**s
    A=2-z*z/2
    F=2*(z*z-1)/(1+s)
    da=2*(z-1)/(s*(1+s))-1
    u=q(21,100) if part==1 else q(16,100) if part==2 else q(18,100)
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
    if part<=3:
        b=10*a/q(85,100)
        M=(q(85,100)/a)**q(3,4)*(q(82,10000)+q(483,1000)*(1-(1-val(2)**(-k)*((1+b)/2)**(-k))/(b*k)))
        alpha=q(8,100) if part==1 else q(14,100)
        L=q(47,100)+l*H0/k if part<=2 else M+l*H0/k
        R=M+l*H0/k if part<=2 else T
        mu=4*(s-q(54,100)) if part==1 else 4*(s-q(57,100)) if part==2 else q(20,3)*(s-q(785,1000))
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
        u1=(u+q(3005,10000))/2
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
    goal=1+2/(q(1,2)+q(13,25)/s)
    return (goal*goal-cost).l

for part,lo,hi,n in [(0,220,540,5000),(1,540,570,20000),(2,570,785,20000),
                     (3,785,914,20000),(4,914,950,100000),(4,950,968,250000),(4,968,1000,500000)]:
    assert B%n==0 and n%1000==0
    gap,i=min((margin(V(i*B//n,(i+1)*B//n),part),i) for i in range(lo*n//1000,hi*n//1000))
    print(part,lo,hi,"squared slack",gap,"/",B,"at",i,"/",n,flush=True)
    assert gap>0
