# A uniform improvement in the linear test

The [fourteen-projection proof](extra.md) also proves the estimate
under the slightly stronger sufficient test

$$
         s(2R-3)\le \frac{26}{25}
         \qquad\Longleftrightarrow\qquad R\le\frac32+\frac{13}{25s}.
$$

This includes equality. Writing $y=R-101/50$, failure thus requires
$y>0$ and $s>26/(26+50y)$. Together with the same high-order test
one obtains $300dy^2+(381d-100)y>52$. Every order therefore works at

$$
 R\le \frac{101}{50}+\frac{104}{c_d+\sqrt{c_d^2+62400d}},
 \qquad c_d=381d-100 .
$$

For example this covers $2.17830,2.09363,2.06787$ in dimensions
one, two and three.

Use the same references and notation as in the fourteen-projection
proof. In G §1 the checked angular lower bound at the nodes minus
the interpolation error is

$$
    0.30073261770626-2000(1.6/2048)^2/8>0.3005 .
$$

The constant branch $p\ge1$ gives $1+b_1/2>0.3005$ as well.
Thus the same proof gives $\operatorname{Var}|Q|\ge0.3005\operatorname{Var} Q$.
Use $c=0.6995$ in G §2, replacing every projection cost function
$r(u)$ by $0.6995u/(0.3005-u)$ with $u<0.3005$.
All other constants from the joint moment inequalities remain unchanged.

Use P for $s\le0.22$, since
$5/6+2/(3s)-(3/2+13/(25s))=11/(75s)-2/3\ge0$.
Use L §1's lower-order branch with the new projection cost for
$0.22\le s\le0.54$. The same calculation with $\beta=0$ is valid
throughout that range by the checked $F_u>0$. On $[0.54,1)$
use the fourteen projections with $u_i=(0.3005+u_{i-1})/2$
and the following choices for $u_0$ and interpolation weights.

| $s$ | $u_0$ | $\alpha$ | $r_+$ | $r_-$ | $\mu$ |
|---|---:|---:|---:|---:|---:|
| $[0.54,0.57]$ | $0.21$ | $0.08$ | $3/4$ | $1/2$ | $4(s-0.54)$ |
| $[0.57,0.785]$ | $0.16$ | $0.14$ | $3/4$ | $1/2$ | $4(s-0.57)$ |
| $[0.785,0.914]$ | $0.18$ | $0.14$ | $9/10$ | $3/4$ | $20(s-0.785)/3$ |
| $[0.914,1]$ | $0.18$ | $10s-9$ | $9/10$ | unused | $10h$ |

They are nonnegative, including $\omega=1-\alpha-\mu$, and have
the required weighted mean $s$. The Euler-product estimate with
$\rho=0.09$ still works on the first three rows because $k\le0.17$
and $(n+1)(n+0.17)\le(n+0.09)(n+1.09)$ for $n\ge17$.
Use $\rho=0.07$ on the last row as before.

Here are the lower bounds on
$(1+2/(1/2+13/(25s)))^2-\mathcal C$ at $k=k_0$ with those choices.

| Range of $s$ | Cell width | Lower bound |
|---|---:|---:|
| $[0.22,0.54]$ | $1/5000$ | $0.02307$ |
| $[0.54,0.57]$ | $1/20000$ | $0.04329$ |
| $[0.57,0.785]$ | $1/20000$ | $0.03690$ |
| $[0.785,0.914]$ | $1/20000$ | $0.00328$ |
| $[0.914,0.95]$ | $1/100000$ | $0.00620$ |
| $[0.95,0.968]$ | $1/250000$ | $0.00188$ |
| $[0.968,1]$ | $1/500000$ | $0.00151$ |

The certificate below replaces the interval part of the previous
one. The function for the low-order test evaluates the projection
cost at run time, so it also uses the new function defined below.
As before, only these scalar checks include $s=1$. The strict
bounds persist for $k<k_0$ sufficiently close at each fixed
$s<1$, giving the asserted result by the same argument.

```python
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
```
