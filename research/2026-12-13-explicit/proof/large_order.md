# A quantitative upper band by directional coefficient entropy

13 December 2026. Let $\sigma=2s$, $\Delta=2-\sigma$,
$p=1+\sigma$, $R=\Lambda/\lambda$. For the exact bounded classical
problem the following is sufficient in every dimension.

$$
                       1-s\le \frac{1}{16dR}.                 \tag{A}
$$

This is a non-sharp bound. Both $s$ and the ellipticity bounds are
fixed when asserting the estimate. No common Hölder exponent or norm
constant across tuples is claimed here.

## Inputs and route

I use Theorem 1 of [O] with its interior classical convention.
For orientation, [U] uses a local occupation argument related to
the diffusion results discussed there. I take from that approach
the idea of differentiating a coefficient functional with respect to
the amount of Gaussian smoothing. The argument here is directly
nonlocal and includes the computation. I adapt the projection and
flight steps of [P] §§4–5 to $L^q$ near one.

| Source, relative to research/ | Git blob |
|---|---|
| [O] 2026-12-13-characterization/proof/overlap.tex | bff14ffdcaf62b8cfa62d87f78c7cace50dd566c |
| [P] 2026-12-13-characterization/notes/contrast_new.md | 34420e0793ba4b2b40ff24903aa62a81cbc1833f |
| [U] 2026-12-13-thresholds/notes/nearone_new.md | 90f7b7ecb58103aae9a898bfe5c0b9bb305315bc |
| [U review] 2026-12-13-thresholds/audits/audit_upper.md | 2a15177d2900aabb3f19c2c9146cb173fa8b90fa |

Under (A), $\Delta\le1/(8dR)$ and $\sigma\ge15/8$. We prove
time-position occupation compactness and positivity of every limit
for the processes in [O]. The estimates use one number $q>1$
sufficiently close to one. The key bound is that the $q$-power of
the smoothed phase density, integrated in time, grows strictly more
slowly than $r^{-(q-1)}$ when smoothing velocity at $r$ and position
at $r^p$. This suffices because averaging in velocity saves a full
factor $r^{q-1}$ for the $q$-power on the corresponding spatial
frequency shell.

All process estimates below are uniform in the deterministic Borel
rule. Throughout, the velocity noise has a full additive symmetric
stable background and an increment-even excess supported on a finite
annulus separated from zero per rule, as in [O]. There is no common
cutoff or intensity cap other than the multiplier bounds. Each such
process is constructed by interlacing the background with finitely
many proposals on bounded intervals and accepting at the pre-state.
Position satisfies $\dot X=V$. Compensation below unit mark size,
or equivalently summation on symmetric annuli, is understood.

## 1. Normalization and the moving Gaussian

Write $d\omega$ for uniform probability on $\mathbb S^{d-1}$
(including the two points in dimension one). Put
$b=\sqrt{2/5}$, $\rho=\Delta/\sigma$. Normalize the intensity to

$$
 k(u,Z,w)\,Q(dw)\,du,\quad
 Q(dw)=2d\Delta b^{-\Delta}r^{-1-\sigma}dr\,d\omega,\quad
 w=r\omega,\qquad 1\le k\le R.
$$

Multiplying both phase variables of the process by the same constant
$D$ multiplies the lower jump coefficient by $D^\sigma$. Thus this
normalization is harmless. Arbitrary fixed starts and common fixed
positive horizons will be covered.

At clock $u$ shear to $(X_u-uV_u,V_u)$ with law $\mu_u$ and put
$L_u=(-u I,I)^\top$ in block notation. In expressions integrated
against the sheared law evaluate $k$ at the corresponding original
phase point. For $h>0$ let

$$
 G=G_u(h)=h^\rho\int_u^{u+h}L_\ell L_\ell^\top d\ell,\qquad
 P=P_{u,h,\theta}=\mu_u*g_{2\theta G},\qquad H_{u,h,\theta}=\int P^q ,
$$

where $g_\Sigma$ is the centered Gaussian of covariance $\Sigma$,
integrals in phase use Lebesgue measure, and $1<q<2$.
Use $\theta$ on $[a,1]$, $a=1/3$. For a function of $\theta$ an
overbar means averaging with weight $(1-\theta)/Z$ where
$Z=(1-a)^2/2=2/9$. Two facts about the Gramian are

$$
 L_u^\top G^{-1}L_u=4h^{-1-\rho} I,\qquad
 G_u(h)\le aG_u(12h).                                           \tag{1}
$$

Indeed, undoing the shear at $u$ yields the two-by-two scalar
blocks $h^\rho(h^3/3,-h^2/2,h)$ in upper-triangular order.
Inverting gives the first identity. For $0\le t\le h$ the same
inverse at $12h$ gives
$L_{u+t}^\top G_u(12h)^{-1}L_{u+t}\le 4(12h)^{-1-\rho}I$
since the scalar numerator is $4-12z+12z^2$ at $z=t/(12h)$.
Integrating proves the second claim.

We differentiate in $u$ at fixed $T=u+h$. In this derivative

$$
 \dot G=-h^\rho L_u L_u^\top -(\rho/h)G .
$$

The dot notation for any function of $(u,h)$ means the same
derivative. Let $D_\omega=(L_u\omega)\cdot\nabla$ and
$D_w=r D_\omega$. At each phase point set

$$
 A_h(\omega)=\frac{\Delta}{(b h^{1/\sigma})^\Delta}
 \int_0^{b h^{1/\sigma}} k(u,\cdot,r\omega) r^{1-\sigma} dr ,
 \qquad B_\omega=\frac{g_{2\theta G}*(A_h(\omega)\mu_u)}{P}.
$$

Both lie in $[1,R]$. Write $P_w=g_{2\theta G}*(k(u,\cdot,w)\mu_u)$
and $\delta_w f(z)=[f(z+L_u w)+f(z-L_u w)]/2-f(z)$.
The sheared weak equation, by compensating the jump increments,
gives

$$
 \dot P= d h^\rho\int D_\omega^2[(B_\omega-\theta)P]\,d\omega
       -(\theta\rho/h)G:D^2P+E,
$$

$$
 E=\int_{|w|\le b h^{1/\sigma}}
       (\delta_w P_w-\tfrac12 D_w^2 P_w)\,Q(dw)
   +\int_{|w|>b h^{1/\sigma}}\delta_w P_w\,Q(dw).
                                                               \tag{2}
$$

Indeed, the second moments below the cutoff give $d h^\rho A_h$
in each direction after the factor $1/2$. The term with $-\theta$
uses $d\int \omega\omega^\top d\omega=I$.

At fixed $h$ bounded away from zero on a compact time interval the
calculations are for smooth convolutions. To justify the clock
derivative, integrate the jump formula for the moving Gaussian
against the law. Derivatives in phase through any fixed order are
bounded in $L^1$ and $L^\infty$ there, and the paired small integrand
is $O(|w|^2)$ in both norms. Thus (2) holds as an absolutely
continuous evolution in $L^q$ on subintervals with $h>0$,
with derivative for almost every clock. No clock derivative of a
coefficient is taken.

## 2. A tilted Gaussian estimate

The following device keeps the constants small. Fix any probability
$\mu$, positive covariance $\Sigma$, $P=\mu*g_\Sigma$, $H=\int P^q$.
Consider the law on $(y,z)$ with density

$$
       H^{-1}g_\Sigma(z-y) P(z)^{q-1}\,\mu(dy)\,dz .
$$

For a direction $e$ with $e^\top\Sigma^{-1}e=1$ put
$Z_1=e^\top\Sigma^{-1}(z-y)$. Expectations in this paragraph use
the displayed law.

For every real $t$,
$\mathbb E e^{tZ_1}\le e^{t^2/2}$, since Gaussian tilting translates
one factor and $\int P^{q-1}(z)P(z-te)\,dz\le H$ by Hölder.
Also

$$
 \int P^q|\partial_e\log P|^2\le H/q.                         \tag{3}
$$

Indeed $\partial_e^2\log P\ge -1$ by the Gaussian conditional variance
formula. Integrating this inequality against $P^q$ and integrating by
parts gives (3). The weighted score is already square integrable by
conditional Jensen on $Z_1$ and the exponential bound. Thus spatial
cutoffs may be removed by Cauchy–Schwarz, and the second derivatives
are integrable with the required weights by the same score formulas.

Uniformly over $\mu,\Sigma,e$, the tilted $Z_1$ converges in law to
a standard normal as $q\downarrow1$. In fact the moment generating
function $M(t)$ satisfies

$$
 M'(t)-tM(t)=(q-1)\mathbb E[e^{tZ_1}\partial_e\log P(z)]
$$

by integration by parts in $z$. On bounded $t$ intervals the right
side is $O(q-1)$ by (3) and the exponential bound. Integrating this
first-order identity gives the assertion by moment generating
function uniqueness and tightness, or along any sequence using the
uniform exponential moments.

For $0<\gamma\le2$ define

$$
 J_\gamma(z)=\frac{\gamma z}{2}
              -\int_0^1 e^{-t^2\gamma^2/2}\sinh(t\gamma z)\,dt .
$$

For every $q>1$ sufficiently close to one,
uniformly in all the indicated choices,

$$
                   \mathbb E J_\gamma(Z_1)^2\le \gamma^6/64 .    \tag{4}
$$

To check this, $J_\gamma(z)/\gamma^3$ extends continuously to
$\gamma=0$ and is bounded on $[0,2]$ by
$C(1+|z|^3)e^{2|z|}$ by Taylor expansion with remainder. Compactness
of the $\gamma$ interval and the preceding uniform convergence reduce
the claim to a strict bound for the normal. At a standard normal $Z_0$,

$$
 \gamma^{-6}\mathbb E J_\gamma(Z_0)^2
   =\sum_{m\ge1}\frac{\gamma^{4m-4}}{(2m+1)!(2m+2)^2}
   <\frac1{64}.
$$

Indeed multiplying the two hyperbolic sine factors and averaging
gives $\sinh(t t'\gamma^2)$ after their exponential weights.
The linear term cancels. The sum is maximized at two. There its
first three terms are $1/96$, $16/4320$, $256/322560$ and successive
ratios from the third term onward are less than $1/6$, giving the
strict bound. This argument does not require a numerical choice of
$q$.

## 3. Cost of the nonlocal remainder

Fix $u,h,\theta$. Write $r_0=b h^{1/\sigma}$. We claim

$$
 q\int P^{q-1}E\le
 \frac{d\Delta q(q-1)}h
 \left[
  \frac{R b^2}{(4-\sigma)\theta^2}
  +\frac{2(R-1)c_q}{\sigma b^2}
 \right]H,\qquad
 c_q=(2-q)^{(2-q)/(q-1)}\longrightarrow e^{-1}.              \tag{5}
$$

For the large marks the constant lower part $P$ costs at most zero
by Hölder. The rest $P_w-P$ lies between $0$ and $(R-1)P$.
Moving the translations to $P^{q-1}$ and using
$t^{q-1}-1\le(q-1)c_q t$ for $t>0$ bounds its contribution for
each translation by $q(q-1)c_q(R-1)H$. The scalar inequality is
the maximum of $(t^{q-1}-1)/t$. The integrated mark mass is
$2d\Delta/(\sigma b^2 h)$.

For $|w|\le r_0$, use $\Sigma=2\theta G$,
$\gamma=|L_u w|_{\Sigma^{-1}}=\sqrt{2/\theta}\,|w|h^{-1/\sigma}$
and $e=L_u w/\gamma$. Here $\gamma\le\sqrt{12/5}<2$.
Write

$$
 \delta_w P_w-\tfrac12D_w^2P_w=D_w T_w,\qquad
 T_w(z)=\tfrac12\int_0^1
 [P_w(z+tL_u w)-P_w(z-tL_u w)]dt-\tfrac12 D_wP_w(z).
$$

Then $T_w/P$ is the conditional expectation given $z$ of
$k(u,y,w)J_\gamma(Z_1)$ under the tilted law (the coefficient in
sheared coordinates). Conditional Jensen and (4) give
$\int P^q|T_w/P|^2\le R^2\gamma^6 H/64$. Integrating the derivative
by parts against $qP^{q-1}$ and using (3) therefore costs at most
$q(q-1)R\gamma^4 H/8$. Integration in $w$ gives (5).
All these integrations by parts follow first with spatial cutoffs
then by (3)–(4) and Cauchy–Schwarz.

The covariance derivative term $-(\theta\rho/h) G:D^2P$ in (2)
costs at most $d(q-1)\rho H/h$ in the derivative of $H$.
This follows by integration by parts and applying (3) in a
$\Sigma^{-1}$-orthonormal frame of $2d$ vectors.

## 4. Directional coefficient entropy

For $r>0$ set
$f(r)=r\log(r/R)-r+R$ and define

$$
 \mathcal F_{u,h,\theta}=\int P^q\int f(B_\omega)\,d\omega .
$$

The outer integrals in these formulas are in phase. Here
$0\le f(r)\le R$ on $[1,R]$. For each direction, both $P$ and
$P B_\omega$ obey the heat equation in the parameter $\theta$ with
generator $G:D^2$. The following dissipation inequality holds.

$$
 -\partial_\theta \mathcal F\ \ge\
 \frac{2-q}{q}\int P^q\int
       \frac{|\nabla B_\omega|_G^2}{B_\omega}\,d\omega .         \tag{6}
$$

Indeed, after integration by parts the integrand divided by $P^q$
for one $B=B_\omega$ equals

$$
 q(q-1) f(B)|\nabla\log P|_G^2+
 2(q-1)f'(B)\langle\nabla\log P,\nabla B\rangle_G+
 f''(B)|\nabla B|_G^2 .
$$

Since $B\log^2(B/R)\le2f(B)$ for $0<B\le R$ (expand
$e^t-1-t$ at $t=\log(R/B)\ge0$), completing the square proves
(6). The derivatives of $B$ are square integrable with weight
$P^q$, by the conditional score formula for $\nabla(PB)/P$, bounded
coefficients and (3). Equivalently, the same pointwise quadratic
form shows that $(P,U)\mapsto P^q f(U/P)$ is convex for
$P>0$, $0<U/P\le R$. Thus for fixed $A_h$, convolution by an extra
Gaussian only decreases $\mathcal F$ by Jensen.

We now estimate the first term of (2) in $\dot H$.
For each $\omega$ its contribution divided by $d h^\rho q(q-1)$ is

$$
 -\int P^q\left[
 (B_\omega-\theta)|D_\omega\log P|^2
 +(D_\omega\log P)(D_\omega B_\omega)\right].
$$

For $\theta<1$ use $B_\omega-\theta\ge(1-\theta)B_\omega$
and complete the square. By (1),
$|D_\omega B_\omega|^2\le4h^{-1-\rho}|\nabla B_\omega|_G^2$.
Apply (6), integrate in $\theta$ with the prescribed weight, and
include (5) and the covariance derivative cost. This yields

$$
 \dot{\overline H}\le
 \frac{d q^2(q-1)}{(2-q)Z h}
    (\mathcal F_{u,h,a}-\mathcal F_{u,h,1})
 +\frac{d\Delta q(q-1)}h C_q H_{u,h,a},                        \tag{7}
$$

$$
 C_q=\frac{R b^2}{4-\sigma}M+
      \frac{2(R-1)c_q}{\sigma b^2}+\frac1{q\sigma},\qquad
 M=\overline{\theta^{-2}}=\frac{2-\log 3}{Z}.
$$

Here all $H_{u,h,\theta}$ are bounded by $H_{u,h,a}$ by
contraction under smoothing.

The slow drift of the coefficient in $h$ costs little even without
regularity in the mark. Set $F_u(h)=\mathcal F_{u,h,a}$. By (1) and
convexity, $F_u(12h)$ computed with $A_h$ instead of $A_{12h}$
is at most $\mathcal F_{u,h,1}$. At a fixed sender,
$A_{12h}(\omega)\ge12^{-\rho}A_h(\omega)$, also true after the
same positive smoothing and division by the same $P$. Because
$f$ is decreasing on $(0,R]$ and
$-r f'(r)=r\log(R/r)\le R/e$, the change to $A_{12h}$ raises the
functional by at most $(R/e)\rho\log(12) H_{u,h,a}$.
Consequently

$$
 \mathcal F_{u,h,a}-\mathcal F_{u,h,1}\le
 F_u(h)-F_u(12h)+ (R/e)\rho\log(12)\,H_{u,h,a}.                \tag{8}
$$

## 5. Integrating and absorbing

For a fixed horizon $T_0>0$ put
$\beta=(q-1)/(q\sigma)$ and

$$
 I=\int_0^{T_0}\int_0^{T_0-u}
             h^{\beta-1}\overline H_{u,h}\,dh\,du .
$$

At a fixed proposal rate this is finite **before** any uniform
bound. In fact, conditional on the proposal times and marks (not the
decisions) up to clock $u$, for $n$ proposals the longest free
interval has length at least $u/(n+1)$. A free interval of length $l$
has a phase density bounded by $C l^{-d(2+\sigma)/\sigma}$,
by Fourier inversion of
$\exp(-c\int_0^l|\eta+t\xi|^\sigma dt)$ and scaling. The integral
controls $l(|\eta|^\sigma+|l\xi|^\sigma)$ by compactness on the unit
sphere. A proposal at most doubles the density bound by translation
of an accepted submeasure, and free evolution contracts it.
Averaging $2^n(n+1)^{d(2+\sigma)/\sigma}$ gives a finite constant
depending on the rate, so $H\le C_{\rm rate}
u^{-d(2+\sigma)(q-1)/\sigma}$ by the unit mass. Take $q$ close
enough to one so the power is integrable.

Integrate (7) from $u=0$ to $T-\varepsilon$ with $h=T-u$, then
integrate in $\varepsilon$ against $\varepsilon^{\beta-1}d\varepsilon$
over $(0,T)$ and in $T$ over $(0,T_0)$. The endpoint term on the
left gives $I$. At $u=0$, Gaussian smoothing and the determinant
of $G_0(T)$ give a bound $C T^{-d(2+\sigma)(q-1)/\sigma}$ for
$\overline H_{0,T}$, hence a finite initial contribution $C_*$
independent of the rule and starting law. The terms on the right
are integrated against $\beta^{-1}h^{\beta-1}\,dh\,du$ after
removing $1/h$ from (7), since $\int_0^h\varepsilon^{\beta-1}
d\varepsilon=h^\beta/\beta$.

Apply (8). At every $u$, substitution $h\mapsto12h$ and
nonnegativity give

$$
 \int_0^{T_0-u} h^{\beta-1}(F_u(h)-F_u(12h))dh
 \le (1-12^{-\beta})\int_0^{T_0-u}h^{\beta-1}F_u(h)\,dh .
$$

Moreover $F_u(h)\le R H_{u,h,a}$ and
$H_{u,h,a}\le\overline H_{u,h/12}$ by (1), so the integral of
$H_{u,h,a}$ with the weight of $I$ is at most $12^\beta I$. We obtain

$$
 I\le C_*+D_q I,\qquad
 D_q=12^\beta\frac{d(q-1)}{\beta}\left[
 \frac{q^2 R}{(2-q)Z}(1-12^{-\beta}+\rho\log(12)/e)
     + q\Delta C_q\right].
$$

In particular, as $q\downarrow1$,

$$
 \frac{D_q}{dR\Delta}\longrightarrow
 \frac{\log(12)}{e Z}
 +\frac{\sigma b^2}{4-\sigma}M
 +\frac{2(1-1/R)}{e b^2}+\frac1R
 <8 .                                                          \tag{9}
$$

Indeed $\log(12)<5/2$, $\log3>1$, $e>27/10$ and $2/(eb^2)>1$,
so the sum is at most
$(5/2)/(2.7Z)+b^2/Z+2/(2.7b^2)<8$. With (A), we may therefore fix
$q>1$ near enough to one, also satisfying all earlier requirements,
such that $D_q<1$. Thus $I$ is bounded uniformly. The same proof
works whenever $dR\Delta$ times the expression on the right of (9)
is strictly less than one, with no need for $\sigma\ge15/8$
elsewhere.

## 6. From phase control to spatial compactness

Let $\nu_u$ be the unsheared phase law and
$\phi_r(x,v)=g_{r^{2p}I}(x)g_{r^2 I}(v)$. Put
$m_r=\nu_u*\phi_r$. For $0<r\le1$, with norms on
$[0,2]\times\mathbb R^{2d}$,

$$
 \|m_r\|_q^q\le C r^{-\sigma\beta},\qquad
 \|(\partial_u+v\cdot\nabla_x)m_r\|_q\le C r^{-\sigma-\sigma\beta/q}.
                                                               \tag{10}
$$

To prove the first, use $T_0=3$. Undoing the shear, $2\theta G_u(h)$
is bounded above by the covariance of $\phi_r$ on
$\delta r^\sigma\le h\le2\delta r^\sigma$ with $\delta$ sufficiently
small. Indeed the diagonal blocks are bounded by multiples of
$h^{3+\rho}$ and $h^{1+\rho}$ and the cross term is controlled by
positivity. The powers become $r^{2p}$ and $r^2$. Additional
smoothing decreases the $q$-power, so integrate over this interval
in $I$. An estimate with $\phi_{C_0r}$ for any fixed $C_0\ge1$
follows by contraction.

The unblurred weak equation and convolution give the second bound.
The transport commutator uses the kernel
$v\cdot\nabla_x\phi_r(x,v)$ bounded by $C r^{-\sigma}\phi_{2r}$.
At $|w|\le r$ the paired velocity difference of $\phi_r$ is
bounded by $C|w|^2 r^{-2}\phi_{2r}$ by Taylor's formula on the
Gaussian. The law weighted by each multiplier is dominated by
$R\nu_u$. These terms are therefore bounded by
$C r^{-\sigma}m_{2r}$. For larger marks take the $L^q$ norm
before integrating the translations and use the finite tail mass
$C r^{-\sigma}$. These formulas hold distributionally by testing
against the Gaussian, whose decay also handles the unbounded flight
velocity.

Fix a smooth compact velocity test $\psi$. For $a_0=r^p$ let
$\mathcal D_{a_0}$ be a smooth spatial Fourier multiplier
$\chi(a_0\xi)$ supported on $1/2\le|a_0\xi|\le2$.
For $h=r^\sigma$, $w_0(t)=1$ or $1-t$ on $[0,1]$, define

$$
 \mathcal T F(u,x)=\int_0^h w_0(t/h)
       \int\psi(v)(\mathcal D_{a_0} F)(u-t,x-tv,v)\,dv\,dt/h .
$$

On full Euclidean time and phase its $L^1\to L^1_{u,x}$ norm is
bounded by a fixed constant by translation and convolution. Its
$L^2\to L^2_{u,x}$ norm is at most $C r^{1/2}$. In fact, transforming
in time and space, the velocity integral has extra weight bounded by
$C/(1+h|\tau+v\cdot\xi|)$ by direct one-dimensional integration.
On the velocity support the squared weight integrates to at most
$C/(h|\xi|)\le C r$ by slicing along $\xi$. Cauchy–Schwarz and
Plancherel give the bound. Interpolation therefore bounds the $L^q$
operator norm by $C r^{1-1/q}$.

On $1\le u\le2$, the spatial shell of $\int\psi(v)m_r(\cdot,v)\,dv$
equals $\mathcal T m_r$ with weight one plus
$h\mathcal T[(\partial_u+v\cdot\nabla_x)m_r]$ with weight $1-t/h$
in the integrand, extending the inputs by zero outside $[0,2]$.
This follows by integrating the one-dimensional fundamental theorem
on characteristics over $[0,h]$ (or first mollifying in the flight
frame). The norm is at most $C r^{(q-1-\sigma\beta)/q}$ by (10),
a strictly positive gain.

This proves the same decaying shell bound, up to a second positive
power, for the original cutoff spatial law
$\int\psi(v)\nu_u(dx,dv)$. Indeed to undo the position convolution
replace $\chi(\zeta)$ by $\chi(\zeta)e^{|\zeta|^2/2}$ in the just
proved bound. The velocity test is now $g_{r^2 I}*\psi$, differing
from $\psi$ by $O(r^2)$ in supremum norm. On applying the original
spatial multiplier, the error has $L^q$ norm at most
$C r^2 a_0^{-d(1-1/q)}$ by its mass and the $L^q$ norm of the
convolution kernel. Choose $q$ sufficiently close to one that this
also decays.

Summing a smooth dyadic partition in $a_0$, the high-frequency
tails tend to zero in $L^q([1,2]\times\mathbb R^d)$ uniformly
and the low-frequency part is bounded by the unit mass times
a fixed kernel norm. This gives the cutoff spatial occupation a
density with a uniform $L^q$ bound, without any initial tightness
assumption. The dyadic sum identifies the density by distributional
convergence. All conclusions hold after a fixed launch and on an
arbitrary band $[T/2,T]$ after launch, by scaling time, velocity
and space by $T/2,(T/2)^{1/\sigma},(T/2)^{p/\sigma}$.

From tight starting laws the full spatial occupations have
precompact densities in $L^1$ on this band. For clarity,
after every launch, including a stopping time,

$$
 \Pr\Big(\sup_{l\le t}|V_l-V_0|>A\mid\text{launch data}\Big)
 \le C t A^{-\sigma} .                                         \tag{11}
$$

This follows by counting marks above $A$ and using the martingale
maximal inequality for the rest, with compensator of every annulus
zero by evenness. The noise drivers have independent future increments.
Thus both coordinates stay uniformly tight. After any fixed smooth
low-frequency cutoff and velocity cutoff, the projected phase laws
are equicontinuous in $(u,x)$ by the jump formula on translates of a
Schwartz spatial kernel times the velocity cutoff. Indeed transport
is bounded on the velocity support and the centered differences
cost $C\min(1,|w|^2)$ uniformly. On compact sets apply Arzelà–Ascoli,
then use the uniform $L^q$ tail estimate for local $L^1$
precompactness. Tightness in position upgrades this to global $L^1$
for each velocity cutoff. Increasing cutoffs to one and using
velocity tightness proves the assertion for the full occupations.

## 7. Positivity and application

I detail the adaptation of [P] §5 since $q$ can be arbitrarily close
to one. Every $L^1$ limit just obtained is positive almost everywhere
on $(1,2)\times\mathbb R^d$. Fix a positive-measure Borel set
$E\subset (1,2)\times B_M$, trimming the time margins while retaining
positive measure. Take $A$ such that with probability at least $1/2$,
$|X|+|V|\le A$ at each clock by tightness. Choose $D>2(M+A+1)$,
and let $h>0$ be small.

During $[1,2-2h]$ select the first background jump from such bounded
pre-states by predictable thinning to total rate $c h^\sigma$
with uniform absolute post-velocity $U$ in $B_{D/h}$. The
background density there is at least $c' h^{d+\sigma}$, so this
uses probabilities at most one. Marking the additive jumps does not
change their law or compensation.

By compensation the time density of first selection is between
$c h^\sigma/4$ and $c h^\sigma$ on the interval. Indeed earlier
selection costs at most $c h^\sigma$ in probability. Conditional
on launch and prehistory the selected $U$ is uniform by the same
calculation. After the jump, restart with independent future drivers.
No uniform estimates in the selection rate other than the displayed
bounds are needed.

At launch time $l$ observe at $u=l+h t$ for uniform $1<t<2$,
restricting to the event
$\sup_{[l,l+2h]}|V-U|\le B r$, $r=h^{1/\sigma}$.
Its conditional probability given $U$ and the launch history is
at least half for fixed large $B$ by (11). Divide this $(u,x)$
observation submeasure by $c h^\sigma$ and denote the result by
$\zeta_h$. The actual spatial occupation dominates
$c h^{1+\sigma}\zeta_h$ since there was only one selection and the
observation time density is $1/h$ on its window.

For fixed launch and prehistory, partition the velocity ball into
pieces of cubes of side $r$ with centers $U_j$. Their conditional
masses satisfy $p_j\le C(hr)^d$. On one piece subtract the flight
from $X_l$ with velocity $U_j$ and rescale elapsed time, velocity
and position by $h,r,hr$. This preserves all rule bounds and the
annular form by $h=r^\sigma$. The scaled velocities stay in a fixed
ball on the restricted event. Thus the restricted occupation in
$(t,\text{scaled position})$ is dominated by the unrestricted
occupation with a smooth velocity cutoff equal to one on that ball.
By §6 its $L^q$ norm is uniformly bounded. After returning to $(t,x)$
the $q$-power of that norm is at most $C(hr)^{-d(q-1)}$.
The supports lie in $|x-X_l-htU_j|\le C hr$ with uniformly bounded
overlap at each $t$. Therefore the $q$-power after mixing the pieces
is at most
$C(hr)^{-d(q-1)}\sum p_j^q\le C$.

Average over prehistory including the normalized launch density at
most one. The resulting $g_l(t,x)$ has uniformly bounded $L^q(dt\,dx)$
norm, extending by zero off the launch interval. Densities can be
chosen jointly measurably by differentiation of the measure kernels.
Hence $\zeta_h$ has density $\int_1^2 g_{u-ht}(t,x)\,dt$, of uniformly
bounded $L^q(du\,dx)$ by Jensen and a clock translation.

For nonnegative continuous tests $\phi$ compactly supported in
$(1,2)\times B_{M+1}$, and $h$ small with respect to the support
margins, one has

$$
 \int\phi\,d\zeta_h
 \ \ge\ c_1\int\phi\,du\,dx-C\,\omega_\phi(2Bhr).
$$

Here $\omega_\phi$ is its spatial modulus. Indeed the position error
on the retained event is at most $2Bhr$ and the ideal position
$X_l+ht U$ has density uniformly bounded below on $B_{M+1}$.
Use the uniform lower retention probability and launch density
before integrating in $t,l$. Approximate $\mathbf 1_E$ in $L^1$
and $L^{q/(q-1)}$ by one such test, using the uniform $L^q$ bound.
Then choose $h$ sufficiently small. We obtain
$\zeta_h(E)\ge c_1|E|/2$ uniformly over the sequence. Thus every
actual spatial occupation gives $E$ uniformly positive mass, proving
the positivity assertion for any $L^1$ limit.

If the original estimate failed, the infimum of common time-position
mass in [O], Theorem 1, would be zero. Normalize the two starts by
the common phase dilation of §1 and use the corresponding transformed
annular rules. Common mass is unchanged by this invertible coordinate
change. Take a minimizing sequence and pass to simultaneous $L^1$
limits of both spatial occupations by §6. Both densities are positive
almost everywhere on the observation band, so their integrated
minimum is positive. The integrated minimum is continuous in $L^1$
for the pair, a contradiction. This proves (A).
