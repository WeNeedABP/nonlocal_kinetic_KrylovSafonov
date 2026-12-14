# A joint tilted-moment test for the order

**Theorem.** In the exact local classical setting of [the target](../../../docs/research/TARGET.md)
the interior Hölder estimate holds at every fixed tuple with
$d\ge1$, $0<s<1$, $R=\Lambda/\lambda$ and

$$
             R\le 2+\frac1{55}+\frac{1-s}4.
$$

The constants and positive exponent can depend on that tuple.
In particular the bad set of orders is empty at $R\le 2+1/55$ in
every dimension. For $x=R-2>1/55$, a bad order must satisfy
$s>1-4(x-1/55)$. Combining this with the known high-order test
$R\le3/4+1/(3d(1-s))$ gives a further necessary condition for failure

$$
                  3d(5+4x)(x-1/55)>1 .
$$

This proves the interval conjecture in the enlarged range where
the bad set is empty. It leaves open the case of a nonempty bad set.

References under [the earlier entropy proof](../../2026-12-13-entropy/proof/):

* [L](../../2026-12-13-entropy/proof/linear.tex), *A linear test for the order*.
* [G](../../2026-12-13-entropy/proof/angular.tex), *The ratio two in every dimension*.
* [U](../../2026-12-13-entropy/proof/newlower.md), *Unequal Gaussian factors*.
* [C](../../2026-12-13-explicit/proof/covariance.tex), the underlying covariance argument.

For $s\le93/100$ use L directly, since
$(1-s)(1/(2s)-1/4)\ge (7/100)(50/93-1/4)>1/55$.
For larger orders we keep the squared norm of the source in U §1
as an unknown and estimate it jointly with the first tilted moment
of the response.

## The joint bound

Use the contact and notation of U §1, with $0<k<k_0=1/(4+4s)$.
In particular $U\ge0$ is the dimensionless squared velocity frequency,

$$
 H(y)=\mathbb E e^{-yU}\le(1+y)^{-k}\quad(y>-1),\qquad
 \mathbb E U=k,\qquad \mathbb E_* f=\mathbb E[U f]/k.
$$

Set $a=0.85$, $b=5.2$, $\tau=0.91$, $v=0.0128$, $c=0.538$,
$m=0.0198$, $\ell=0.036$. Define

$$
 L_b(z)=1-\frac{1-e^{-bz}}{bz},\qquad W_y(z)=\frac{e^{yz}-1}{z}
                     \qquad(z>0).
$$

We use the pointwise inequality

$$
 z e^{-az}+\ell W_a(z)\le v+c L_b(z)+m W_\tau(z).                 \tag{1}
$$

Indeed multiply the right side minus the left by $z$ to get

$$
 (v+c)z+\frac cb(e^{-bz}-1)+m(e^{\tau z}-1)
                    -\ell(e^{az}-1)-z^2 e^{-az}.
$$

On $[0,10]$ replace the four exponentials in order by
$T_{199}(-bz),T_{80}(\tau z),T_{80}(az)+2(az)^{81}/81!,T_{80}(-az)$,
where $T_j$ is the degree $j$ Taylor polynomial at zero.
The result is a lower bound by Taylor's theorem and the positive
tail ratio $8.5/82<1/2$. The certificate below verifies the resulting
polynomial is nonnegative using the Bernstein procedure in L §2,
with degree 199 after rescaling $z=10w$. It uses six terminal intervals
and maximum depth five. For $z\ge10$ we have
$m e^{\tau z}\ge\ell e^{az}$ by $mT_8(0.6)>\ell$.
Also $z^2 e^{-az}\le100 e^{-8.5}<1$ by differentiation and $e>2$.
The remaining lower bound $(v+c)10-c/b-m+\ell-1$ is positive.

Write $H=H(-a)$, $S_p=\mathbb E_* U^p e^{-aU}$ and $D=S_1$.
Taking tilted expectation of (1) yields

$$
 \begin{split}
   D &\le D_0-\ell H/k,\\
   D_0&=v+c\left(1-\frac{1-(1+b)^{-k}}{bk}\right)
                  +m\frac{(1-\tau)^{-k}-1}{k}+\frac{\ell}{k}.
 \end{split}                                                       \tag{2}
$$

Here $\mathbb E_* W_y(U)=(H(-y)-1)/k$ and
$\mathbb E_*L_b(U)=1-(1-H(b))/(bk)$, including when the untilted
law has an atom at zero.

## Reduction to a scalar estimate

Take $t=1.8$, $j=0.61$, $u=0.2$, $u_1=0.2997$, $\delta=1/125$.
In the notation of L,

$$
 \begin{split}
 A&=2-4^s/2,\quad F=2(4^s-1)/(1+s),\quad
 d_s=2(2^s-1)/(s(1+s))-1,\quad r(u)=0.7u/(0.3-u),\\
 F_u&=F-s2^s(u-r(u)d_s),\qquad
 \beta=t F_u-aA/(1-aj),\qquad h=1-s,\quad W=t s\delta^h,\\
 M&=0.0082+0.483\left(1-\frac{1-11^{-k}}{10k}\right),\\
 B_1&=2(u_1-u)\frac{2h\delta}{2-s}\frac34
     +(r(u_1)-r(u))\frac{2h\delta^2}{3(3-s)}\frac{11}5,\\
 Y(D)&=\beta(4h M+(4s-3)D)-W(2(u_1-u)D-B_1).
 \end{split}
$$

Use the jump quantities $P_a,I,\nu$ of U §§1–2. For $\beta>0$ the
argument in L §§1–2 gives

$$
 \left(1+\frac{2\int P_a\,d\nu}{I}\right)^2
 \le E_0 H t^{-s}
 \left[\frac{A e^{-aj}}{1-aj}+\frac{k}{\mathbb E U^s}Y(D)\right],
 \qquad E_0=\frac{\Gamma(1+s)\Gamma(k)}{\Gamma(k+s)}.               \tag{3}
$$

Specifically the only occurrence of $(1-a)^{-k}$ in U (1) comes
from bounding $\|m_-\|_2^2=H$ in Cauchy–Schwarz. Leave it exact.
The tangent inequality in U §2 applies since $0<aj<1$.
Apply G §§2–3 with $0<u<u_1<0.3$ and use the stronger projection
on $y\le\delta$ whenever it saves a positive amount. Its normalized
saving is at least $(k/\mathbb E U^s)s\delta^h(2(u_1-u)D-B_1)$ by
the estimates for $Q,T$ there and $\Gamma(2-s)\le1$. The two moment
bounds for the error terms still apply since $a$ is unchanged.
The remaining term $\beta S_s$ is bounded by
$\beta(4h M+(4s-3)D)$ by convexity and L's $S_{3/4}\le M$.
These are precisely the substitutions in (3).

Take the upper bounds

$$
 \begin{split}
 g&=\exp(0.423h-0.322h^2-0.067h^3)\ge1/\Gamma(1+s),\\
 E&=\frac{1+s/k}{1+sk/17.07}
      \prod_{n=1}^{16}\left(1-\frac{sk}{(n+s)(n+k)}\right)\ge E_0 .
 \end{split}
$$

The first is from L §3. For the second, in G §4 use $k\le0.13$
and $(n+s)(n+k)\le(n+1)(n+0.13)\le(n+0.07)(n+1.07)$ for $n\ge17$.
The reciprocal lower bounds telescope to $1/17.07$.
Now $1/\mathbb E U^s\le E g$ by U §2. Define

$$
 F_0=\frac{A e^{-aj}}{1-aj}+kEg(4h\beta M+W B_1),\qquad
 F_1=kEg\left(\beta(4s-3)-2W(u_1-u)\right).
$$

The certificate verifies $\beta,F_1>0$ at $k=k_0$. Thus $Y(D)\ge0$
for $D\ge0$ by its constant term and slope. Using (2), (3) is at most

$$
 E t^{-s} H (F_0+F_1 D_0-F_1\ell H/k).
$$

Maximize the concave quadratic subject to $H\le(1-a)^{-k}$ by taking

$$
 H_*=\min\left((1-a)^{-k},\frac{k(F_0+F_1 D_0)}{2F_1\ell}\right).
$$

## Strict verification

At $k=k_0$ the certificate below yields on $0.93\le s\le1$

$$
 \left(1+\frac{2}{1+1/55+h/4}\right)^2-
 E t^{-s} H_* \left(F_0+F_1(D_0-\ell H_*/k)\right)>0.00295 .
$$

Only the scalar calculation includes $s=1$. At fixed $s<1$ the
strict bounds persist for $k<k_0$ sufficiently close. This proves
$(R-1)\int P_a\,d\nu<I$ with a uniform strict relative margin at
the stated tuple, including equality in the contrast bound. All
remaining steps from this dissipation estimate to the interior
estimate are those of L §3 and C §§4–5.

The following Python code runs from the repository root, with
assertions enabled. It reuses the integer interval arithmetic of
[L's certificate](../../2026-12-13-entropy/code/linear.py)
through the definition of `res`.
The grid consists of 5600 closed cells of width $1/80000$.
All endpoints use integer units of $10^{-14}$ and the rational
Taylor remainders of L §3. We split $0.09^{-k}=0.3^{-2k}$,
$11^{-k}=2^{-k}(11/2)^{-k}$, $\delta^h=(1/5)^{3h}$.
The minimum lower bound was $295235915117/10^{14}$ on the cell
starting at $79870/80000$.


```python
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
```
