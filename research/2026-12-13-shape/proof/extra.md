# A stronger linear contrast test at every order

**Theorem.** In the local classical setting of [the original problem](../../../docs/research/TARGET.md),
the requested interior Euclidean Hölder estimate holds for every
$d\ge1$, $0<s<1$ and $0<\lambda\le\Lambda$ satisfying

$$
           R=\frac{\Lambda}{\lambda}\le\frac{38}{25}+\frac1{2s}.
                                                               \tag{1}
$$

Equality is included. The exponent and constant may depend on the fixed tuple.

**Consequence for the order set.** Put $y=R-101/50$. Failure requires
$y>0$ and $s>1/(1+2y)$. Together with the
[high-order test](../../2026-12-13-endpoint/proof/clean.tex)
$R\le3/4+1/(3d(1-s))$, this implies
$12d y^2+(381d/25-4)y>2$. Thus every order works whenever

$$
 R\le\frac{101}{50}+
      \frac4{c_d+\sqrt{c_d^2+96d}},\qquad c_d=\frac{381d}{25}-4.
$$

For example this includes $2.17295,2.09096,2.06610$ in dimensions
one, two and three, respectively. In particular the bad set is empty
through ratio $2.02$, independently of dimension. Whether the bad
set is connected when nonempty remains open.

## 1. The estimates used

We use the following earlier proofs.

* [C](../../2026-12-13-explicit/proof/covariance.tex), *A dimension-free order and contrast bound*.
* [P](../../2026-12-13-explicit/proof/pairing.tex), *Pairing opposite translations*.
* [U](../../2026-12-13-entropy/proof/newlower.md), *Unequal Gaussian factors*.
* [G](../../2026-12-13-entropy/proof/angular.tex), *The ratio two in every dimension*.
* [L](../../2026-12-13-entropy/proof/linear.tex), *A linear test for the order*.

For $0<s\le0.24$ use P, since
$5/6+2/(3s)-(38/25+1/(2s))=1/(6s)-103/150>0$ there.
For $0.24\le s\le0.6$ use the scalar bounds of L with a new
right side in the strict calculation in §4 below. The lower-order
calculation in L §1 applies also on $[0.24,0.25]$, since it only
uses $0<s<1$, $F_u>0$ and its choice making $\beta=0$.
The remaining argument treats $0.6\le s<1$.

At a maximizing Gaussian covariance of C §2 with $0<k<k_0=1/(4+4s)$,
use the frequency law of U §1. With $U$ the nonnegative dimensionless
squared velocity frequency, write

$$
 H(y)=\mathbb E e^{-yU}\le(1+y)^{-k}\quad(y>-1),\qquad
 \mathbb E U=k,\qquad \mathbb E U^2\le k(1+k).
$$

Fix $a=0.836$ and abbreviate $H=H(-a)$, $H_0=(1-a)^{-k}$.
Use the tilted law $\mathbb E_* f=\mathbb E[Uf]/k$ and
$S_r=\mathbb E_* U^r e^{-aU}$, $D=S_1$.
The key improvement is to estimate the source norm $H$ jointly
with both $D$ and $S_{9/10}$. We also apply the quadratic
projection of G at fourteen successively smaller mark sizes.

## 2. Joint moment inequalities

Let $\tau=0.91$, $\ell=0.0368$. For $z>0$ define
$L_b(z)=1-(1-e^{-bz})/(bz)$ and $W_y(z)=(e^{yz}-1)/z$.
For each row of this table we claim

$$
 z^r e^{-az}+\ell W_a(z)\le v+cL_b(z)+mW_\tau(z).                  \tag{2}
$$

| $r$ | $b$ | $c$ | $m$ | $v$ |
|---:|---:|---:|---:|---:|
| $1$ | $4.87$ | $0.555742$ | $0.017577$ | $0.014770$ |
| $9/10$ | $6.14$ | $0.531467$ | $0.017643$ | $0.015213$ |

**Proof.** Multiply the difference of the right and left sides by $z$.
It becomes

$$
 (v+c)z+\frac cb(e^{-bz}-1)+m(e^{\tau z}-1)
                 -\ell(e^{az}-1)-z^{1+r}e^{-az}.
$$

For $z\ge10$ use $m e^{\tau z}\ge\ell e^{az}$ by $mT_8(0.74)>\ell$,
where $T_i$ is the degree $i$ Taylor polynomial of the exponential at
zero. Also $z^{1+r}e^{-az}\le z^2 e^{-az}\le100e^{-8.36}<1$ by
differentiation and $e>2$. The remaining bound
$10(v+c)-c/b-m+\ell-1$ is positive.

On $[0,1],[1,3],[3,10]$ use degree pairs $(n,j)$ equal to
$(59,32),(119,80),(239,80)$ respectively. Replace the four
exponentials in order by

$$
 T_n(-bz),\qquad T_j(\tau z),\qquad
 T_j(az)+2(az)^{j+1}/(j+1)!,\qquad T_j(-az).
$$

These substitutions give a lower bound by Taylor's theorem, since
$az/(j+2)<1/2$ on the respective intervals. For $r=9/10$ on $[0,1]$
set $z=x^{10}$. On the other two intervals multiply the final
$T_j(-az)>0$ by an upper bound on $z^{1+r}$, namely
$z(w^9/10+9z/(10w))$ with $w=1$ on $[1,3]$ and $w=31/25$ on
$[3,10]$. This is the tangent to $z^{9/10}$ at $w^{10}$ times $z$.

The resulting six polynomials are nonnegative by the Bernstein
calculation below. As in L §2, after mapping the interval affinely
from $[0,1]$, convert the power coefficients $p_i$ of the degree $N$
polynomial to Bernstein coefficients
$\sum_{i\le j}p_i\binom ji/\binom Ni$. Nonnegative coefficients
suffice. Otherwise subdivide at the midpoint using consecutive
adjacent averages, clearing only common positive factors. The pairs
(number of terminal intervals, maximum depth) are
$(4,3),(1,0),(5,4)$ and $(7,6),(1,0),(4,3)$ in the two rows.
This proves (2).

Taking tilted expectation gives $S_r\le B_r-\ell H/k$, where

$$
 B_r=v+c\left(1-\frac{1-(1+b)^{-k}}{bk}\right)
                 +m\frac{(1-\tau)^{-k}-1}{k}+\frac{\ell}{k}.
$$

Indeed $\mathbb E_* W_y(U)=(H(-y)-1)/k$ and
$\mathbb E_*L_b(U)=1-(1-H(b))/(bk)$, even if the untilted
law has an atom at zero.

Use two more bounds of the same form $S_r\le B_r-\ell H/k$, with

$$
 \begin{split}
 B_{1/2}&=0.47+\ell H_0/k,\\
 B_{3/4}&=(0.85/a)^{3/4}
       \left(0.0082+0.483\left(1-\frac{1-(1+b)^{-k}}{bk}\right)\right)
                 +\ell H_0/k,\qquad b=10a/0.85 .
 \end{split}
$$

Here $(2ae)^{-1/2}<0.47$ and L §2's pointwise bound at power $3/4$
is applied at the rescaled argument $az/0.85$. Finally $H\le H_0$.

## 3. Fourteen projections

Take $t=1.8$, $j=0.61$, $h=1-s$ and use the following notation of L.

$$
 \begin{split}
 A&=2-4^s/2,\quad F=2(4^s-1)/(1+s),\quad
 d_s=2(2^s-1)/(s(1+s))-1,\quad r(u)=0.7u/(0.3-u),\\
 F_u&=F-s2^s(u-r(u)d_s),\qquad \beta=t F_u-aA/(1-aj).
 \end{split}
$$

For $s\le0.785$ take $u=0.16$. For $s\ge0.785$ take $u=0.18$.
Either choice with its corresponding interpolation below works at the
common endpoint. Put $u_0=u$ and for $1\le i\le14$ take

$$
 u_i=(0.3+u_{i-1})/2,\qquad
 \delta_i=0.2\cdot2^{1-i},\qquad W_i=t s\delta_i^h.
$$

Write $\Delta_i u=u_i-u_{i-1}$ and
$\Delta_i r=r(u_i)-r(u_{i-1})$. For the small-mark error use

$$
 b_2=\frac{1+k}{2.718a},\quad b_3=\frac{4(1+k)}{(2.718a)^2},
 \qquad C_i=2\Delta_i u\,\frac{2h\delta_i}{2-s} b_2
          +\Delta_i r\,\frac{2h\delta_i^2}{3(3-s)} b_3 .
$$

Indeed $S_2\le b_2$, $S_3\le b_3$ by $\mathbb E_*U\le1+k$ and
maximization of $z e^{-az}$ and $z^2e^{-az}$.

With the jump quantities $P_a,I,\nu$ of U §§1–2,
$E_0=\Gamma(1+s)\Gamma(k)/\Gamma(k+s)$, and $\beta>0$, we have

$$
 \left(1+\frac{2\int P_a\,d\nu}{I}\right)^2\le
 E_0 H t^{-s}\left[\frac{A e^{-aj}}{1-aj}
 +\frac{k}{\mathbb E U^s}
 \left(\beta S_s-\sum_{i=1}^{14} W_i(2\Delta_i u\, D-C_i)\right)\right].
                                                               \tag{3}
$$

To verify this, in U (1) keep the exact squared norm $H$ of the
source in Cauchy–Schwarz. As in L §1, use the projection of G with
$u$ on all marks, in the term with weight $t/y$, and the tangent
inequality of U (2) with $0<aj<1$. This gives (3) without the sum.
For the improvement, in that same term increase the projection
parameter from $u_{i-1}$ to $u_i$ on $y\le\delta_i$ in succession.
The regions are nested and $u_i<0.3$. Each change saves the integral of

$$
 \mathbb E e^{-aU}\left[\Delta_i u\, Q(yU)-\Delta_i r\,T(yU)\right]
$$

against $y^{-2-s}dy$ there, before normalization. The formulas for
$Q,T$ in G §2 depend on $a$ only through the external exponential.
Using $Q(z)\ge2z^2(1-2z)$ and $T(z)\le(2/3)z^4$ gives at least
$k\delta_i^h(2\Delta_i u\,D-C_i)/h$ for this integral. Multiply by
$t/I$ with $I=\Gamma(1-s)\mathbb E U^s/s$. Summing, taking the
better of the total improvement and the original projection, and
using $\Gamma(2-s)\le1$ proves (3), including if the sum is negative.

For interpolation, set $\alpha=0.14$ on the first two rows below.
The weights at $1,r_+,r_-$ are $\alpha,\mu,\omega$ respectively,
where $\omega=1-\alpha-\mu$.

| $s$ | $\alpha$ | $r_+$ | $r_-$ | $\mu$ |
|---|---:|---:|---:|---:|
| $[0.6,0.785]$ | $0.14$ | $3/4$ | $1/2$ | $4(s-0.57)$ |
| $[0.785,0.914]$ | $0.14$ | $9/10$ | $3/4$ | $20(s-0.785)/3$ |
| $[0.914,1]$ | $10s-9$ | $9/10$ | unused | $10h$ |

All weights are nonnegative and the weighted average of the
exponents is $s$. Thus $S_s\le\alpha D+\mu S_{r_+}+\omega S_{r_-}$
by convexity. The check below verifies $\alpha\beta>2\sum_i W_i\Delta_i u$.
So after this interpolation the parenthesis multiplied by
$k/\mathbb E U^s$ in (3) is bounded above by a nonnegative quantity
with positive coefficient on $D$. Insert §2's bounds to upper bound it by

$$
 Y-\frac{\ell H}{k}Z,\qquad
 \begin{split}
 Y&=\beta(\alpha B_1+\mu B_{r_+}+\omega B_{r_-})
               -\sum_i W_i(2\Delta_i u\, B_1-C_i),\\
 Z&=\beta-2\sum_i W_i\Delta_i u.
 \end{split}
$$

For $k\le k_0$ take

$$
 \begin{split}
 g&=\exp(0.423h-0.322h^2-0.067h^3)\ge1/\Gamma(1+s),\\
 E&=\frac{1+s/k}{1+sk/(17+\rho)}
       \prod_{n=1}^{16}\left(1-\frac{sk}{(n+s)(n+k)}\right)\ge E_0 .
 \end{split}
$$

Here $\rho=0.09$ on the first two rows and $0.07$ on the last.
The first inequality is from L §3. For the second use G §4's Euler
product. For $n\ge17$ one has
$(n+s)(n+k)\le(n+\rho)(n+1+\rho)$ by $k\le5/32$ on the
first two rows and $k\le0.131$ on the last. The reciprocal
lower bounds telescope to $1/(17+\rho)$, giving the stated denominator
by $e^{-x}\le1/(1+x)$.
Now $1/\mathbb E U^s\le E g$ by U §2. Define

$$
 F_0=\frac{A e^{-aj}}{1-aj}+kEgY,\qquad F_1=Eg\ell Z,\qquad
 H_*=\min(H_0,F_0/(2F_1)).
$$

Maximizing the concave quadratic $H(F_0-F_1H)$ over $H\le H_0$
bounds the left side of (3) by

$$
             \mathcal C=E t^{-s} H_*(F_0-F_1 H_*).
$$

## 4. Strict verification

Set $k=k_0$ for this calculation. On the first two rows in the
following table $\mathcal C$ is instead L §3's scalar upper bound
from its first and second branches with the same constants as in L.
The listed lower bounds apply to

$$
          \left(1+\frac{2}{13/25+1/(2s)}\right)^2-\mathcal C.
$$

| Range of $s$ | Cell width | Lower bound |
|---|---:|---:|
| $[0.24,0.5]$ | $1/5000$ | $0.15734$ |
| $[0.5,0.6]$ | $1/5000$ | $0.03353$ |
| $[0.6,0.785]$ | $1/10000$ | $0.08008$ |
| $[0.785,0.914]$ | $1/20000$ | $0.02819$ |
| $[0.914,0.96]$ | $1/40000$ | $0.00319$ |
| $[0.96,0.975]$ | $1/200000$ | $0.00291$ |
| $[0.975,1]$ | $1/500000$ | $0.00111$ |

Only these scalar checks include $s=1$. At fixed $s<1$ all strict
inequalities persist for $k<k_0$ sufficiently close, using the same
parameters or the same formulas for them in the low-order branches.
Hence $(R-1)\int P_a\,d\nu<I$ with a uniform strict relative margin
at the stated tuple, including equality in (1). The dissipation
estimate of U §1 and C §§4–5 apply without further changes,
as explained in L §3. This proves the theorem.

### Reproducible certificate

Run this Python code from the repository root with assertions enabled.
It uses the outward integer intervals of
[L's certificate](../../2026-12-13-entropy/code/linear.py)
through the definition of its scalar test, changing just that test's
comparison value. The interval unit is $10^{-14}$ with the series
and rational remainder bounds of L §3. Each cell is closed. The code
uses a factorization into smaller bases for powers whose bases would
otherwise lie outside the certified logarithm range.

```python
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
```
