# The weak time-average identity and its unpaid Lebesgue curvature term

Date: 2026-11-04. Author: /root/counterexample.
Status: complete upper-bound test and scoped obstruction.
Abbreviation: WAI. This tests an upper estimate for the fixed-threshold
variation debt. It does not supply that upper estimate.

## WAI1. Classical field, convention, and the faithful smooth average

Let psi be one fixed nonnegative smooth compactly supported velocity
weight in one dimension, with integral one. Suppose U is classical
on a time-space rectangle times an open velocity neighborhood of
supp psi. Its true exterior velocity values are retained, and

    (partial_t+v partial_x)U = epsilon L_k U + g,
    epsilon in {+1,-1},
    L_k U=(1/2)integral delta_w^2 U(t,x,v) k(t,x,v,w)nu(dw),
    nu(dw)=|w|^(-1-sigma)dw.

Here lambda<=k<=Lambda and k(t,x,v,w)=k(t,x,v,-w).
The original full receiving kernel is
K(t,x,v,v+w)=k(t,x,v,w)|w|^(-1-sigma).
No receiver/source symmetry is assumed.

The physical forward equation has epsilon=+1. In AHB's original
martingale convention U_alpha(t,x,v)=u_alpha(-t,-x,v), one has
epsilon=-1 and g=0: partial_t U+v partial_x U+L_k U=0.

Define the unclipped velocity average and flux

    F_psi(t,x)=integral psi(v)U(t,x,v)dv,
    J_psi(t,x)=integral v psi(v)U(t,x,v)dv.               (WAI1)

A smooth compact psi may replace OLU's uniform B_1 average in its
receiver proof. The finite selected channel has a uniform positive
lower density on this fixed receiver support, so the same original
tag deficit rate holds for the clipped psi-average, with new fixed
constants.

On every fixed compact time-space-velocity region, STE/AHB's
two-anchor range bound makes U_alpha differ from its [0,1] clip
by O(alpha), uniformly. Thus F_psi differs from the faithful clipped
psi-average by O(alpha) on a fixed rectangle. CTD7--8 transfer its
fixed-threshold variation debt to F_psi at another fixed threshold.
One may equivalently apply the deficit argument to an affine
normalization of F_psi into [0,1] on that rectangle.

This permits the linear identity below to be used without treating
the nonsmooth clipping operation as a classical nonlocal function.

## WAI2. Exact weak time derivative and the independent flux debt

Integrating the original equation against psi gives, distributionally
on the time-space rectangle,

    partial_t F_psi + partial_x J_psi
            =epsilon A_psi[U]+G_psi,
    A_psi[U]=integral psi(v)L_k U(t,x,v)dv,
    G_psi=integral psi(v)g(t,x,v)dv.                      (WAI2)

For every compactly supported smooth test phi(t,x),

    -integral F_psi partial_t phi
    -integral J_psi partial_x phi
                  =integral (epsilon A_psi[U]+G_psi)phi. (WAI3)

The full velocity average is over sources where the equation is
valid. For a fixed classical U on a compact source rectangle, its
local second velocity derivatives dominate the small paired
increments, and the true exterior tail is assumed integrable as
specified in WAI3 below. Hence this identity follows first at
finite mark cutoff and then by dominated convergence.

To turn (WAI2) into an ordinary L1 time-variation upper bound, one
would need to pay BOTH

    |partial_x J_psi| on the rectangle,
    ||A_psi[U]||_(L1(dt dx)).

Boundedness of J_psi only bounds its distributional derivative
against tests with a derivative norm. It does not bound its
variation against arbitrary tests with ||phi||_infinity<=1.
Thus even a hypothetical collision L1 bound would not by itself
give the desired temporal BV estimate.

A narrow velocity weight can make J_psi-v_0 F_psi uniformly small,
but the spatial derivative of that error remains uncontrolled.
This exact derivative cannot be discarded on account of its
small amplitude.

The fixed-threshold CTD objective is weaker than ordinary BV.
Nevertheless the signed weak identity alone supplies no bound on
its number of large oscillations; that requires an additional
estimate using the solution and its actual profile geometry.

## WAI3. The true far tail is explicit and harmless on fixed compacts

Choose a fixed r_0>0 such that all receiving velocities v+/-w with
v in supp psi and |w|<r_0 remain in the original classical velocity
region. Split A_psi=A_psi^near+A_psi^far. The true far part satisfies

    |A_psi^far[U](t,x)| <= Lambda T_(psi,r_0)[U](t,x),

    T_(psi,r_0)[U]
       =(1/2)integral psi(v) integral_(|w|>=r_0)
          (|U(v+w)|+|U(v-w)|+2|U(v)|)nu(dw)dv.           (WAI4)

If the original field is globally bounded by M, this is at most

    (4 Lambda M/sigma) r_0^(-sigma).

No smoothness of the exterior is used. For the normalized ancient
sharp profiles, use the stronger pointwise range information of
STE/AHB instead of their possibly large unnormalized global bound.
On a fixed compact time-space rectangle and compact source velocity
set, it gives

    |U_alpha(t,x,v+w)|
       <=1+C_Q alpha[1+log(2+|w|)](2+|w|)^alpha.

For alpha<=sigma/4 this is uniformly integrable against nu on
|w|>=r_0. Therefore the far part is O_(Q,psi,r_0)(1), uniformly in
alpha. The same estimate for the overshoot alone shows that replacing
U_alpha by its clip in this far part costs O(alpha).

The pointwise estimate is AHB3's two-anchor range bound with its
gauge bounded by C_Q(2+|w|) on this fixed source region. Source:
../2026-10-30-window/current_ancient_horizon_curvature_budget.md,
1f03dfed40ed048469ae409ca9921d6bc36be82c.

The unresolved part of the collision average is therefore already
present at arbitrarily small receiving marks inside the classical
region, not in an omitted exterior term.

## WAI4. Exact adjoint cutoff and the rough coefficient difference

For 0<delta<R<infinity, Fubini and the two velocity changes of
variables give the exact identity

    A_(psi;delta,R)[U]
      =(1/2)integral U(t,x,v)
          integral_(delta<|w|<R) B_psi(t,x,v,w)nu(dw)dv,  (WAI5)

where

    B_psi(v,w)=psi(v-w)k(v-w,w)+psi(v+w)k(v+w,w)
                                      -2psi(v)k(v,w).   (WAI6)

In this formula the product psi(v)k(t,x,v,w) is defined to be zero
off supp psi. Equivalently one may extend k there by any bounded
even row before multiplying by psi. Thus the adjoint identity
requires k only at original source velocities where psi is nonzero.

All (t,x) variables are retained in every k. In particular this is
the second velocity difference of the PRODUCT psi(v)k(v,w).
It is not k(v,w) times the second difference of psi.

When k is independent of the source velocity, the ordinary
adjoint test estimate is valid:

    integral psi L_k U = integral U L_k psi,

and, for bounded U,

    |integral U L_k psi|
       <=C Lambda M [||psi''||_1+||psi||_1].             (WAI7)

The small-mark contribution uses
||delta_w^2 psi||_1<=|w|^2||psi''||_1, and the large marks use
||delta_w^2 psi||_1<=4||psi||_1.

For the unrestricted row, the corresponding estimate for (WAI6)
would require control of source-velocity differences of k. Its
mere boundedness only gives an O(1) bound on those differences,
which is not integrable against nu near zero. The original
source-side integral still exists for each fixed classical U,
because delta_w^2 U=O(|w|^2); the adjoint rewrite has not supplied
a uniform bound on its absolute value.

Equivalently, separate the constant lower stable row:

    A_psi[U]=lambda integral U L_nu psi
       +(1/2)integral psi(v) integral
                   (k(v,w)-lambda)delta_w^2 U(v)nu(dw)dv. (WAI8)

The first term has the harmless fixed-test estimate. The second
term retains the full small-mark absolute curvature of U under
Lebesgue source integration if estimated in absolute value.

## WAI5. A calibration of the instantaneous operator obstruction

This is an algebraic calibration, not a bounded-forcing solution
or a sharp-failure family. Fix lambda<Lambda and set

    a_0=(lambda+Lambda)/2,
    a_1=(Lambda-lambda)/4,
    k_N(v,w)=a_0+a_1 cos(Nv),
    U_N(v)=1/2+epsilon_N cos(Nv).

Every row is increment even and lies in the SAME fixed stable
interval. Let

    c_sigma=integral (1-cos w)|w|^(-1-sigma)dw>0.

Since L_nu cos(Nv)=-c_sigma N^sigma cos(Nv),

    A_psi[U_N]
      =-c_sigma epsilon_N N^sigma
          [a_0 integral psi(v)cos(Nv)dv
                         +a_1 integral psi(v)cos^2(Nv)dv]
      =-(c_sigma a_1/2+o(1))epsilon_N N^sigma.           (WAI9)

The last equality follows by integration by parts for the fixed
smooth psi and the identity cos^2=(1+cos(2Nv))/2.
Choose epsilon_N=N^(-sigma/2), restricting to large N so that
epsilon_N<=1/4. Then U_N converges uniformly to 1/2, while the
magnitude of its averaged collision action diverges.

Thus an amplitude-only instantaneous estimate for A_psi is false
even for a source-scalar activity row. This scalar coefficient class
already has an inherited Holder theorem; the calibration does not
contradict that theorem.

It also does NOT rule out a time-integrated estimate for actual
solutions. If U_N were simply kept stationary and forcing were
defined by the equation, that forcing would be unbounded. The
separate resonant-tail classical calibration being audited in this
window addresses generic ordinary BV bounds; it does not supply
a fixed-threshold counterexample.

## WAI6. Smooth clipping and its exact extra response

For completeness, let Phi be a smooth approximation to the clip,
with 0<=Phi'<=1 and bounded Phi''. Set b=Phi(U). Its exact equation is

    (partial_t+v partial_x)b
       =epsilon L_k b-epsilon R_Phi[U]+Phi'(U)g,         (WAI10)

    R_Phi[U](v)
       =integral [Phi(U(v+w))-Phi(U(v))
                   -Phi'(U(v))(U(v+w)-U(v))]k(v,w)nu(dw).

The Taylor remainder is O(|w|^2) near zero for each fixed classical
U and fixed Phi. Moreover

    |R_Phi[U](v)|
       <=(Lambda ||Phi''||_infinity/2)
                              integral |U(v+w)-U(v)|^2 nu(dw). (WAI11)

For the sharp profiles the far square increment is integrable when
2alpha<sigma, and the local part is finite by classical regularity.

Averaging (WAI10) creates the same rough collision average as before,
and also the LEBESGUE velocity average of R_Phi. The actual Tanaka
source budget for the nonsmooth clip is a pathwise semimartingale
statement. It does not turn this new Lebesgue source average into
an L1(dt dx) bound. No principal-value assertion for a nonsmooth
velocity corner of the literal clip is used here.

The unclipped average in WAI1 avoids this extra clipping term while
retaining the fixed-threshold debt, so clipping cannot remove the
principal unresolved terms in (WAI2).

## WAI7. Why the actual raw-curvature budget does not pay the displayed term

On TSC's OWN actual law Q, AHB1.4 gives, for each fixed horizon,

    E_Q integral_0^T integral
             |delta_w^2 U_alpha(t,X_t,V_t)|nu(dw)dt <=C_T alpha. (WAI12)

This is integration against the actual phase occupation

    rho_Q(dt,dx,dv)=dt Law_Q(X_t,V_t)(dx,dv).

The upper-bound test in (WAI8) instead asks for

    integral_Qtx integral psi(v) integral_(|w|<r_0)
             |delta_w^2 U_alpha(t,x,v)|nu(dw)dv dx dt.   (WAI13)

No domination of this Lebesgue source measure by rho_Q has been
proved. Full tagged support only gives mass to open sets; it does
not give a lower density for the actual phase occupation. OLU's
receiver identity pays wrong-color VALUES at freshly sampled
receiving velocities. It does not, by itself, pay the absolute
small-mark CURVATURE at that new source under Lebesgue dt dx.

One can keep the same TSC law when using its own spatial-tag
upgrade; the mismatch still remains between its actual occupation
and (WAI13). Transferring to the original MRP law would add a
second, unnecessary law-change issue and is not done here.

A sufficient new estimate would have to control the exact
averaged response in (WAI8), or a weaker response adapted to
fixed-threshold oscillations, on the SAME common profile and
under the relevant spatial source measure. The presently proved
actual curvature and clipping-source budgets do not state that.

## WAI8. Endpoint of the upper-bound test

The finite-cutoff identity is exact, the full true exterior is
paid, and the clipping response is explicit. No uniform upper
bound smaller than CTD's temporal debt follows from these inputs.

There are two precise surviving terms:

1. the spatial variation of the averaged transport flux J_psi;
2. the source-velocity-correlated small-mark action in (WAI8),
   or its exact adjoint product difference (WAI6).

The actual raw-curvature budget controls neither after simply
replacing actual occupation by Lebesgue source integration.
A successful fixed-threshold estimate would need additional
cancellation or communication tied to the full normalized
common profile. This note does not assert that such an estimate
is impossible.

The unrestricted exact target remains open.
