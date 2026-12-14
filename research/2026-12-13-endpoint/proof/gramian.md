# A single moving covariance and a sharper upper band in every dimension

13 December 2026. Source [D] below is
research/2026-12-13-explicit/proof/directional.tex. I use its convention
for the equation and its reduction to position occupation via [O].
This note gives a direct replacement for the estimate of the phase
density in [D] §§1–5. The argument grew out of trying to choose the
velocity width independently of the position width in dimension one.
It applies to every dimension.

**Proposition.** In the original problem write $R=\Lambda/\lambda$.
A sufficient condition for the interior Euclidean Hölder estimate is

$$
                     d(1-s)(57R-20)\le20.                    \tag{A}
$$

This includes equality. The same proof gives the stronger condition
(14) below. There is no claim of sharpness.

## The covariance

Use $\sigma=2s,\ \Delta=2-\sigma,\ \rho=\Delta/\sigma$. Under (A),
$\Delta\le40/37$ and therefore $\sigma>9/10,\ \rho\le20/17<6/5$.
The argument through (14) uses just $0<\rho\le6/5$. Fix an auxiliary
$0<\delta<1$. Put

$$
 c=\frac{1-\delta}{2+3\rho/2},\qquad
 b=\frac{2c}{3(2+\rho)},\qquad a=\frac{5b}{3(3+\rho)}.
$$

For the law $\mu_u$ sheared by $(X_u,V_u)\mapsto(X_u-uV_u,V_u)$
let $L_u=(-uI,I)^\top$ and $S_u=\left(\begin{smallmatrix}I&-uI\\0&I\end{smallmatrix}\right)$.
At clock $u$, with remaining time $h>0$, define

$$
 G=h^\rho S_u
 \begin{pmatrix}a h^3 I&-b h^2 I\\-b h^2 I&c h I\end{pmatrix}
 S_u^\top,\qquad
 P=g_{2G}*\mu_u,\qquad H=\int P^q,\quad 1<q<2 .
$$

The dot means differentiation at fixed $T=u+h$. Here $\partial_h$
instead holds $u$ fixed. Three facts replace the averaging in an
extra covariance parameter in [D].

$$
 \dot G\ \ge -(1-\delta)h^\rho L_u L_u^\top,\qquad
 \partial_hG\ \ge \mu h^\rho L_u L_u^\top,\qquad
 L_u^\top G^{-1} L_u=\frac{1}{r h^{1+\rho}}I,                \tag{1}
$$

where the scalar $\mu$ (without a clock subscript) and $r$ are

$$
 \mu=\frac{(1-\delta)(1+3\rho)}{10(1+3\rho/4)},\qquad
 r=\frac{1-\delta}{5(1+\rho/2)}.
$$

Indeed after undoing the shear, dividing by $h^\rho$ and dividing
each position row and column by $h$, the two derivatives become

$$
 \begin{pmatrix} b/3&-c/3\\-c/3&-(1+\rho)c\end{pmatrix},
 \qquad
 \begin{pmatrix}(3+\rho)a&-(2+\rho)b\\-(2+\rho)b&(1+\rho)c\end{pmatrix}.
$$

The Schur complements are respectively $-(1-\delta)$ and $\mu$.
Finally $c-b^2/a=r>0$, which proves positivity and the last identity.

## Normalization, the directional coefficient and its entropy

Let $g=57/25$, a scalar, and set

$$
 b_0^2=2rg=\frac{114}{125}\,\frac{1-\delta}{1+\rho/2},
 \qquad t_0=b_0h^{1/\sigma}.
$$

As in [D], dilate the two phase variables by a common fixed factor
to normalize the background jump measure to

$$
 Q(dw)=2d\Delta b_0^{-\Delta}t^{-1-\sigma}dt\,d\omega,\qquad
 w=t\omega,
$$

with $d\omega$ uniform probability on the sphere and $1\le k\le R$
evaluated in the sheared variables. Below $t_0$ put $t=t_0z$ and
$dm(z)=\Delta z^{1-\sigma}dz$ on $(0,1)$. Then $Q=2d h^\rho
t^{-2}dm\,d\omega$ on those marks. Write $D_\omega=(L_u\omega)
\cdot\nabla$, $D_w=tD_\omega$,

$$
 A_h(\omega)=\int k(u,\cdot,t_0z\omega)\,dm(z),\qquad
 PB_\omega=g_{2G}*(A_h(\omega)\mu_u),\qquad
 P_w=g_{2G}*(k(u,\cdot,w)\mu_u).
$$

Use the entropy of $C_\omega=B_\omega-1+\delta$, with center
$C_*=\delta+3(R-1)/7$,

$$
 f(x)=x\log(x/C_*)-x+C_*,\qquad
 F=\int P^q\int f(C_\omega)\,d\omega .
$$

Here $0\le F\le C_R H$. For $q$ sufficiently close to one and
$\zeta_q=1-5(q-1)/q$ one has
$$
 \zeta_q\mu h^\rho\int P^q\int\frac{|D_\omega B_\omega|^2}{C_\omega}
       d\omega
 \le -\partial_h F+\frac{0.158(R-1)\rho}{h}H .              \tag{2}
$$

To see this, with $A_h$ frozen the derivative of the covariance
uses the heat generator $(\partial_h G):D^2$ on both $P$ and $PC_\omega$.
In the negative entropy derivative the quadratic form for a direction
has terms
$q(q-1) f(C)|\nabla\log P|^2+2(q-1)f'(C)
\langle\nabla\log P,\nabla C\rangle + |\nabla C|^2/C$
in this metric. Since $C/C_*\le7/3$, the estimate
$C\log^2(C/C_*)\le5 f(C)$ in [D] gives the coefficient $\zeta_q$
after completing the square. Now apply (1).
For the coefficient derivative, changing the integration radius gives
$h\,\partial_h A_h=\rho(k(u,\cdot,t_0\omega)-A_h)$ for a.e. $h$,
by the fundamental theorem applied to the radial integral at fixed $u$.
Thus the extra term in $h\partial_h F$ is bounded by $\rho H$ times
the supremum of $(B'-B)\log((B-1+\delta)/C_*)$ for $B',B\in[1,R]$.
This is at most $0.158(R-1)$ by the elementary log-ratio argument
in [D] §4, since adding $\delta$ to numerator and denominator only
reduces the absolute logarithm. In detail, with $x=(B-1)/(R-1)$
and $c_*=3/7$ the two bounds divided by $R-1$ are $x\log(c_*/x)
\le c_*/e$ below $c_*$ and $(1-x)\log(x/c_*)\le
(1/2+\log(14/9))^2/6$ above, using the tangent at $2/3$.
The case $R=1$ costs zero.

The coefficient derivative is needed only in the scale variable at
fixed clock. The formula holds under the smoothing and directional
integrals by Fubini and local Lipschitz bounds in $h$ from the radial
primitive. All covariance differentiations and integrations by parts
are justified on intervals bounded away from $h=0$ as in [D] §§1–4.
In particular the score and conditional weighted scores are square
integrable with weight $P^q$ there, and $C_\omega\ge\delta$.

## Small marks

In the notation of [D], $\delta_w$ denotes the averaged second
difference in the direction $L_u w$ with center subtracted.
Write exactly

$$
 \delta_wP_w-\tfrac12 D_w^2P_w=D_w T_w,\qquad
 T_w=\tfrac12\int_0^1[P_w(\cdot+lL_u w)-P_w(\cdot-lL_u w)]\,dl
       -\tfrac12D_wP_w,\quad
 T_\omega^{\rm av}=\int\frac{2T_w}{t P}\,dm(z).              \tag{3}
$$

The small marks thus contribute $d h^\rho\int[D_\omega^2(PB_\omega)
+D_\omega(P T_\omega^{\rm av})]d\omega$ to $\dot P$.
The covariance derivative in $\dot P$ contributes $\dot G:D^2P$.
Since $d\int\omega\omega^\top d\omega=I$, by (1) their combined
contribution to $\dot H$, divided by $d h^\rho q(q-1)$, is at most

$$
 -\int P^q\int\left[C_\omega |D_\omega\log P|^2+
      (D_\omega\log P)(D_\omega B_\omega+T_\omega^{\rm av})\right]
      d\omega .
$$

Complete the square before estimating the Taylor remainder. For
any $l>0$ this is bounded above by

$$
 \frac{1+l}{4}\int P^q\int \frac{|D_\omega B_\omega|^2}{C_\omega}
       d\omega
 +\frac{1+1/l}{4}\int P^q\int\frac{|T_\omega^{\rm av}|^2}{C_\omega}
       d\omega .                                              \tag{4}
$$

The division by $C_\omega$ is important in the second term.
Specifically, uniformly for $q$ sufficiently close to one,

$$
 \int P^q\frac{|T_\omega^{\rm av}|^2}{C_\omega}
 \le \frac{4g^3 H}{t_0^2}
 \left[
   0.0112\,(R-1)\frac{\Delta}{6-\sigma}
   +\frac{0.0109}{\delta}\left(\frac{\Delta}{4-\sigma}\right)^2
 \right].                                                     \tag{5}
$$

Use the probability on $(y,x)$ with density
$H^{-1}g_{2G}(x-y)P(x)^{q-1}\mu_u(dy)\,dx$. The standardized
innovation $Z=e^\top(2G)^{-1}(x-y)$, with $e=L_u\omega/
|L_u\omega|_{(2G)^{-1}}$, has exponential moments bounded by the
standard normal moment generating function, and converges in law
uniformly to the standard normal as $q\downarrow1$, by [D] §2.
In this fixed direction $\gamma=t|L_u\omega|_{(2G)^{-1}}=\sqrt g\,z$.
Then $T_w/P$ is the conditional expectation given $x$ of
$k(u,y,w)J_\gamma(Z)$, where

$$
 J_\gamma(v)=\gamma v/2-\int_0^1e^{-\gamma^2 l^2/2}
                                     \sinh(\gamma l v)\,dl .
$$

Write $k=(k-1)+1$, $C_\omega=(B_\omega-1)+\delta$. By conditional
Cauchy–Schwarz using the weight $k-1$ for the first part, and
conditional Jensen for the second,

$$
 \frac1H\int P^q\frac{|T_\omega^{\rm av}|^2}{C_\omega}
 \le\frac4{t_0^2}\left[
   (R-1)\mathbb E\int J_{\sqrt g\,z}(Z)^2 z^{-2}\,dm(z)
 +\delta^{-1}\mathbb E\left(\int J_{\sqrt g\,z}(Z) z^{-1}
                                 dm(z)\right)^2\right].        \tag{6}
$$

This also holds where $B_\omega=1$, since the first numerator then
vanishes. The second expectation keeps the radial averaging inside
the square.

For a standard normal $Z_0$ the mixed product of $J_\gamma,J_{\gamma'}$
has expectation
$\sum_{m\ge1}(\gamma\gamma')^{2m+1}/[(2m+1)!(2m+2)^2]$.
Indeed averaging the two weighted hyperbolic sines gives
$\sinh(\gamma\gamma' ll')$, and the linear term cancels.
Write $a_m=g^{2m-2}/[(2m+1)!(2m+2)^2]$. The normal values for the
two expectations in (6), divided respectively by
$g^3\Delta/(6-\sigma)$ and $g^3(\Delta/(4-\sigma))^2$, are

$$
 \sum_{m\ge1} a_m\,\frac{6-\sigma}{4m+2-\sigma},
 \qquad
 \sum_{m\ge1} a_m\,\left(\frac{4-\sigma}{2m+2-\sigma}\right)^2 . \tag{7}
$$

In the second sum the radial power is $z^{2m}$ in each independent integral, giving the denominator $2m+2-\sigma$. Both sums decrease with $\sigma$. At $\sigma=9/10$ the first term is
$1/96$ for each, the second terms are respectively below $0.000687$
and $0.000445$, and the third below $0.000034$ and $0.000016$.
Ratios from term three onwards are below $1/10$ since
$g^2/[(2m+3)(2m+2)]\le5.29/72$ there and the remaining factors
only decrease. Thus the sums are strictly below $0.0112$ and
$0.0109$. Uniform convergence of the tilted law and its exponential
moments transfer these strict bounds to (6) for $q$ near one at
the fixed tuple. The integrands are continuous functions of $Z$
with at most polynomial times exponential growth by the Taylor
bound on $J_\gamma/\gamma^3$ in [D]. This proves (5).

## Large marks

For fixed $w$ pair the two opposite translations and use $P\le P_w
\le RP$. Changing variables in one of the two terms gives

$$
 \int P^{q-1}\delta_w P_w=
 \tfrac12\int (P_w(x)-P_w(x+L_uw))
       (P(x+L_uw)^{q-1}-P(x)^{q-1})\,dx .
$$

The part $P_w=P$ contributes at most zero. For the rest, at each
point let $A$ be the smaller of the two values of $P$ and $tA$
the larger, $t\ge1$. The integrand before the factor $1/2$ is
bounded above by $(R-1)A^q(t^{q-1}-1)$. The supremum of

$$
 \frac{t^{q-1}-1}{(q-1)(1+t^q)}
$$

converges to $\sup_{t\ge1}\log(t)/(1+t)<0.279$ as $q\downarrow1$.
The uniform tail bound is $\log(t)/t$ and the strict inequality
follows by the logarithm tangent at $1/0.279$ with
$0.279e^{1.279}>1$ (already true through degree seven of the
exponential series). Thus each mark costs at most
$0.279(R-1)(q-1)H$. The large-mark mass is $2d\Delta/(\sigma b_0^2h)$.

## Integration and constants

Combine (2), (4), (5) and the large marks to get

$$
 \dot H \le d q(q-1)
 \left[
 \frac{1+l}{4\mu\zeta_q}
       \left(-\partial_h F+\frac{0.158(R-1)\rho}{h}H\right)
       +\frac{\Delta}{h}K H
 \right],                                                      \tag{8}
$$

$$
 K=\frac{(1+1/l)g^3}{b_0^2}
 \left[\frac{0.0112(R-1)}{6-\sigma}
       +\frac{0.0109\Delta}{\delta(4-\sigma)^2}\right]
       +\frac{0.558(R-1)}{\sigma b_0^2}.
$$

Take $\beta=(q-1)/(q\sigma)$ and
$I=\int_0^{T_0}\int_0^{T_0-u}h^{\beta-1} H\,dh\,du$. At any fixed
proposal rate $I<\infty$ by the longest-free-interval bound in
[D] §5 for $q$ sufficiently close to one. Integrate (8) against
$h^\beta$ on this triangle. The left side gives $\beta I$ minus
the initial contribution by integration at fixed $T=u+h$. The initial
contribution is bounded uniformly in the rate and starting law
by the Gaussian determinant as in [D]. At fixed clock integrate
$-\partial_h F$ by parts to bound its contribution by $\beta C_R I$.
For both integrations the $h=0$ boundary is zero in the limit,
by $H\le C_{\rm rate} u^{-d(2+\sigma)(q-1)/\sigma}$ for $u>0$
and $F\le C_RH$, first keeping the rate fixed. These operations
can be performed on $h\ge\varepsilon$ before taking the limit.

Thus $I\le C_q+D_qI$, with

$$
 D_q=\frac{d q(q-1)}{\beta}\left[
 \frac{1+l}{4\mu\zeta_q}\left(\beta C_R+0.158(R-1)\rho\right)+\Delta K
 \right],
 \qquad
 \lim_{q\downarrow1}\frac{D_q}{d\Delta}
 =\frac{(1+l)0.158(R-1)}{4\mu}+\sigma K .                     \tag{9}
$$

In this last expression set $l=1/2$. Substitution of (1) gives
the following explicit upper bound, with equality before rounding
the numerical coefficients:

$$
 \frac1{1-\delta}\left[
 \left(
 0.5925 \frac{1+3\rho/4}{1+3\rho}
 +0.2183328 \frac{1+\rho/2}{1+3\rho/2}
 +\frac{0.558}{0.912}(1+\rho/2)
 \right)(R-1)
 +\frac{0.2124846\,\Delta}{\delta}
 \frac{(1+\rho/2)(1+\rho)}{(1+2\rho)^2}
 \right].                                                     \tag{10}
$$

For example the coefficient $0.2183328$ is
$3(2.28)^3(0.0112)/(2\cdot0.912)$, and $0.2124846$ uses $0.0109$
in the same expression. The parenthesis multiplying $R-1$ is at
most its value at zero for $0\le\rho\le6/5$, since its difference
from that value divided by $\rho>0$ is

$$
 -\frac{2.25\cdot0.5925}{1+3\rho}
 -\frac{0.2183328}{1+3\rho/2}+\frac{0.558}{1.824}<0.
$$

Thus (10) is bounded by

$$
 \frac{A(R-1)+B\Delta/\delta}{1-\delta},
 \qquad A=57/40,\qquad B=0.213.                               \tag{11}
$$

Write $x=A(R-1)$ and $y=B\Delta>0$. The minimum over $\delta$ of
$(x+y/\delta)/(1-\delta)$ equals
$(\sqrt{x+y}+\sqrt y)^2$, attained at
$\delta=\sqrt y/(\sqrt{x+y}+\sqrt y)$. Consequently it suffices that

$$
 d\Delta\left(\sqrt{A(R-1)+B\Delta}+\sqrt{B\Delta}\right)^2<1. \tag{12}
$$

Under (A), $d\Delta(AR-1/2)\le1$ and
$2\sqrt{(AR-1/2)B\Delta}\le2\sqrt{B}< A-1/2=0.925$.
This yields the strict comparison

$$
 \sqrt{A(R-1)+B\Delta}+\sqrt{B\Delta}<\sqrt{AR-1/2}.                    \tag{13}
$$

Indeed, square after moving the second term to the right (that side
is positive by the preceding strict inequality and $R\ge1$).
This proves (12), also at equality in (A).

For an unrounded variant let $A_\rho$ denote the parenthesis in
(10) and $B_\rho=0.2124846(1+\rho/2)(1+\rho)/(1+2\rho)^2$.
Replacing $A,B$ by these values in (12) proves sufficiency whenever

$$
 0<\rho\le6/5,\qquad
 A_\rho(R-1)<\frac1{d\Delta}-2\sqrt{\frac{B_\rho}{d}}.        \tag{14}
$$

In (14) positivity of the right side ensures the squaring is
reversible. One can additionally optimize $l$ in (9).

## Return to position observations

Fix $q>1$ sufficiently close to one that $D_q<1$, the preceding
moment estimates hold, and the initial and free-gap powers are
integrable. Thus $I$ is bounded uniformly over the annular rules
and initial laws. At $h$ comparable to a sufficiently small fixed
multiple of $r_1^\sigma$, undoing the shear in $2G$ gives a covariance
dominated by $\operatorname{diag}(r_1^{2(1+\sigma)}I,r_1^2 I)$,
since its blocks are the fixed positive matrix above scaled by
$h^{(3+\rho)/2},h^{(1+\rho)/2}$. Additional smoothing is contractive.
Integrating this comparison over a factor-two interval of such $h$
in $I$ for $T_0=3$ gives the first inequality of [D] (10).
The second follows verbatim by the transport commutator and the
paired jump formula, with the fixed normalization $b_0$ allowed
in the constants. The strict gain in the position averaging estimate
is still $q-1-\sigma\beta>0$. Apply [D] §§6–7, including the
broad-flight positivity argument for all limits and the common-rule
criterion [O], to obtain the original estimate. All tuple-dependent
auxiliary choices above precede the rate limit. No new regularity
of the row or data is required.

## All-order corollary

Combining (A) with the pairing addendum in the same directory as
[D], the sufficient region includes

$$
 R\le\max\left\{\frac56+\frac{2}{3s},\;
          \frac{20}{57}+\frac{20}{57d(1-s)}\right\}.
$$

Its all-order threshold is the larger root of
$d(6R-9)(57R-20)=20(6R-5)$, approximately $1.72795$ for $d=1$.
In particular every order works when
$R\le3/2+80/(393d)$. Indeed at $R=3/2+x/d$ the inequality
$d(6R-9)(57R-20)\le20(6R-5)$ becomes
$393x+(342x^2-120x)/d\le80$, valid at $x=80/393$.
The all-order corollary does not give necessity or an exact
critical ratio.
