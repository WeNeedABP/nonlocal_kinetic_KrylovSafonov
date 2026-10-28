# Paired phase frequencies: exact kinetic mode equations and two obstructions

Date: 2026-10-28. Author: `/root/entropy_approximation`.
Status: finite-mode research probe, not a constructed stationary kinetic
segregation law. Independent mode calculation is in progress.

The proposed mechanism is to pair cos(nx+mv) and cos(nx-mv), hoping that
multiplication creates an order-epsilon^2 spatial factor cos(2nx) after
velocity integration. The multiplication identity is correct. It does
not by itself solve the stationary forward equation. The transport and
the zero at the shell multiplier's zero frequency both matter.

## PKM1. Exact first and second mode equations with an OU envelope

Use x in R/(2pi Z), v in R, stable order 0<sigma<2, and define

    L0 f(v)=int [f(v+w)-f(v)-1_(|w|<1) w f'(v)]
                                      |w|^(-1-sigma)dw,
    Fourier(L0 f)(eta)=-c_sigma |eta|^sigma fhat(eta),
    Lm f(v)=int_(1/m<=|w|<2/m) [f(v+w)-f(v)]
                                      |w|^(-1-sigma)dw,
    Q_m(eta)=m^sigma Q(eta/m),
    Q(z)=int_(1<=|w|<2)(1-cos(zw))|w|^(-1-sigma)dw.

All increments are even. Consider the finite-shell coefficient

    k(x,v,w)=a0+epsilon b(x,v)1_(1/m<=|w|<2/m),
    b=cos(nx+mv)+cos(nx-mv)=2 cos(nx)cos(mv).          (PKM1.1)

For sufficiently small fixed epsilon it has prescribed strict stable
ellipticity. Add a velocity drift -gamma v, gamma>0. This OU drift is an
EXTRA model assumption and is not part of the original zero-drift LSP law.
The stationary forward equation is exactly

    v partial_x rho=gamma partial_v(v rho)+a0 L0 rho
                                      +epsilon Lm(b rho).          (PKM1.2)

The unperturbed velocity density has characteristic function

    phat0(eta)=exp[-a |eta|^sigma/(gamma sigma)],
    a=a0 c_sigma,

and is uniform in x. The coefficient of e^(inx) in b is cos(mv).
Writing a formal perturbation rho=p0+epsilon rho1+epsilon^2 rho2+...,
let r1 be rho1's e^(inx) coefficient and r2 be rho2's e^(2inx)
coefficient. Equating powers gives the exact necessary equations

    A_n r1=Lm[p0 cos(mv)],
    A_(2n) r2=Lm[cos(mv) r1],
    A_l=i l v-gamma partial_v(v .)-a0 L0.              (PKM1.3)

These equations also define the first two forced responses. No analytic
expansion of an invariant probability is assumed without a separate
existence/differentiability argument.

With Fourier convention fhat(eta)=int exp(-i eta v)f(v)dv,

    A_l fhat=(gamma eta-l) partial_eta fhat+a|eta|^sigma fhat,

    fhat1(eta)=-(Q_m(eta)/2)
                     [phat0(eta-m)+phat0(eta+m)],
    fhat2(eta)=-(Q_m(eta)/2)
                     [rhat1(eta-m)+rhat1(eta+m)].       (PKM1.4)

For l>0 the bounded forced Fourier solution is

    rhat(eta)=int_0^infinity
       exp[-a int_0^s |eta_u|^sigma du] fhat(eta_s) ds,
    eta_s=l/gamma+(eta-l/gamma)exp(-gamma s).           (PKM1.5)

The formula follows by integrating along the affine Fourier characteristic.
For bounded solutions the terminal homogeneous term vanishes: eta_s tends
to l/gamma, where the killing is strictly positive. These are Fourier
identities even when the velocity's first moment is unavailable; they
can be interpreted distributionally or obtained directly from the explicit
unperturbed OU kinetic semigroup.

The physical cos(2nx) spatial-marginal amplitude, if r2 is an integrable
velocity correction, is 2 epsilon^2 rhat2(0), not the bare product's
coefficient. The spatial zero mode also has its own normalization equation.
In particular Q_m(eta)=O(m^(sigma-2)eta^2) near eta=0. A velocity-independent
cross-product factor is not acted on with strength m^sigma.

## PKM2. A globally periodic product cannot be realized by a finite shell

Here is a direct global obstruction, including arbitrary bounded Borel
finite-shell corrections rather than only the two trigonometric ones.
Let p(v)>0 be C2 and comparable to <v>^(-1-sigma), with

    |p'(v)|<=C p(v)/<v>,    |p''(v)|<=C p(v)/<v>^2.

For example p=C(1+v^2)^(-(1+sigma)/2) has these properties. The argument
below is stated with these explicit envelope hypotheses. It does not
require that this particular p be an exact OU invariant density. For
sigma=1 an appropriately scaled Cauchy p is the exact stable OU envelope.

Let F(x,v) be C1 in x, C2 in v, periodic in both variables, with all these
derivatives bounded. Suppose the candidate rho=pF satisfies (in distributions)

    0=-v partial_x rho+gamma partial_v(v rho)+a0 L0 rho+B* rho,

where B is ANY increment-even bounded coefficient perturbation supported
on a fixed finite annulus delta<=|w|<=R. Then necessarily

    (gamma partial_v-partial_x)F=0.                    (PKM2.1)

Proof. First, |L0(pF)(x,v)|<=C_F p(v). On |w|<=1 use the centered second
difference and the derivative bounds. On 1<|w|<=|v|/2 use comparability
of p(v+w) with p(v). For |w|>|v|/2, split the receiving velocity u=v+w
into |u|<=|v|/2 and its complement: the former is bounded by
C |v|^(-1-sigma) int p, and the latter by C p(v) times the tail rate.
Compact v are harmless. This proves the bound for every 0<sigma<2.

The finite-annulus adjoint is the ordinary absolutely convergent expression

    B* rho(x,v)=int [b(x,v-w,w)rho(x,v-w)-b(x,v,w)rho(x,v)]nu(dw).

Since b is bounded and p(v-w)<=C_R p(v) on that annulus,
|B* rho|<=C_(delta,R,b,F) p(v), without differentiating b.
Also gamma[p+vp']F=O(p). The remaining leading transport/drift term is

    v p(v)[gamma partial_v F-partial_x F].

The stationary identity therefore gives |v (gamma F_v-F_x)|<=C almost
everywhere. Its bracket is continuous and periodic in v, so translating
any nonzero open patch through arbitrarily large v contradicts this bound.
This proves (PKM2.1). The same proof works for the sigma-finite constant
envelope p=1, with the elementary bound |L0 F|<=C_F.

Consequently the literal paired product

    F=[1+epsilon cos(nx+mv)][1+epsilon cos(nx-mv)]

cannot be an exact global stationary density for ANY such bounded finite-shell
correction when n,m>0 and epsilon!=0. The two first-order phase frequencies
would require simultaneously n=gamma m and n=-gamma m. Its second-order
cos(2nx) term violates (PKM2.1) as well.

This obstruction is about the global periodic product ansatz. It does NOT
exclude profiles with velocity envelopes/modulations that change across
scales or velocities, a stationary density with nonperiodic v correction,
or a genuinely infinite-shell coefficient. The constants in the finite-shell
bound grow as delta decreases, so no uniform conclusion about an infinite
Riesz construction follows just by taking delta->0. The OU drift itself
also remains an extra assumption outside the original LSP class.

## PKM3. Exact free constant-baseline calculation and the kinetic scale

For a separate diagnostic put gamma=0 and p0=1. This is a sigma-finite
baseline, not a stationary probability on velocity R. Its formal Fourier
responses are still exactly computable. Let n>0. The first source is

    fhat1=-pi m^sigma Q(1)[delta_m+delta_(-m)],

and the solution decaying at positive eta infinity is

    rhat1(eta)=-(pi m^sigma Q(1)/n)
       sum_(e=+1,-1) 1_(eta<=e m)
          exp[-(a/n) int_eta^(e m)|z|^sigma dz].         (PKM3.1)

In particular

    |rhat1(0)|=(pi Q(1)m^sigma/n)
                       exp[-a m^(sigma+1)/(n(sigma+1))]
                 <=C/m.                               (PKM3.2)

For the second spatial mode, (PKM1.4) and the 2n Fourier resolvent give

    rhat2(0)=(pi m^sigma Q(1)/(4n^2))
       int_0^(2m) Q_m(eta)
       exp[-a eta^(sigma+1)/(2n(sigma+1))
            -(a/n)int_(eta-m)^m |z|^sigma dz]deta.       (PKM3.3)

The calculation reveals a missing resonance in the naive product. For
eta>0, rhat1(eta+m)=0. In rhat1(eta-m), the source at -m also contributes
only when eta<=0. Thus the opposite-sign frequency pairing contributes
nothing to this zero-velocity-frequency endpoint integral; only the
same-orientation Fourier path remains on 0<eta<2m.

Write kappa=n/m^(sigma+1) and

    F_sigma(z)=z^(sigma+1)/(2(sigma+1))
                         +int_(z-1)^1 |u|^sigma du,   0<=z<=2.

This continuous function has a strictly positive minimum: its two
nonnegative terms cannot vanish at the same z. Formula (PKM3.3) becomes

    rhat2(0)=C/(m kappa^2)
                   int_0^2 Q(z)exp[-a F_sigma(z)/kappa]dz,

so

    0<=rhat2(0)<=C/m                              for EVERY n,m>0.  (PKM3.4)

For kappa->0 the response is exponentially suppressed by transport through
the Fourier gap; for kappa->infinity it is suppressed by kappa^(-2).
The strongest response occurs at the kinetic scale n~m^(sigma+1), but
it still has the explicit 1/m factor in this sigma-finite calculation.

These are distributional zero-frequency response values, not marginals
of a finite probability. In particular the first response can have
oscillatory 1/v tails, and no absolute velocity integral is silently
asserted. The free 1/m bound must NOT be transferred to the OU probability
model without another argument. At fixed n and sigma>1, the OU mode
calculation instead suggests a second-order response of order
m^(sigma-2), which still vanishes but is slower. Its independent
asymptotic verification is recorded separately when completed.

## PKM4. Research consequence and remaining construction obligation

The paired trigonometric product does not supply an order-one spatial
Riesz factor merely because its algebra contains cos(2nx). An actual
stationary candidate must solve (PKM1.3)--(PKM1.5), including the velocity
zero-frequency behavior, normalization, and literal transport. The exact
global product fails the finite-shell stationary equation by PKM2.
The explicitly solvable free response also loses its alleged opposite-sign
resonance and has vanishing zero-frequency coefficients.

A possible infinite-scale counterconstruction would therefore need a
non-product family of velocity profiles, a proved persistent spatial
bias after solving these equations, tight actual stationary laws with
any confinement assumption stated, and a justified removal or localization
of that confinement before it could bear on the original zero-drift
kinetic problem. None is supplied by this probe.
