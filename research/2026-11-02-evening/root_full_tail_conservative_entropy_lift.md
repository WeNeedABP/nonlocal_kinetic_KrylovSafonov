# Conservative raw entropy lifts with the original full stable tail

Date: 3 November 2026. Author: `/root`.
Status: auxiliary theorem; independent audit requested.
This extends RCC's analytic lift to 1<sigma<2 without assuming a
finite GLOBAL second velocity moment. It does not add or prove the
whole-graph premise needed by other source-entropy arguments.

## FRC1. Precise actual-law scope

There is one physical position and one velocity. Let an ACTUAL positive
finite phase law nu_t, of constant mass M, be represented by a kinetic
path law with

    X_t=X_s+integral_s^t V_r dr.

Assume V is a true cadlag martingale on the finite slab [s,b], with
E sup_(s<=t<=b)|V_t|<infinity. It is enough to have an initial p moment
and the usual upper-row estimate for some 1<p<sigma. Assume a finite
first position moment and every-time nonatomic spatial marginals on
the actual slab, with the genuine narrow endpoint continuity.

The original physical row K is increment-even and satisfies

    0<=K(t,x,v,w)<=Lambda |w|^(−1−sigma),
    1<sigma<2,                                        (FRC1)

on the ENTIRE velocity increment line. Its stable lower floor may
also be retained, but is not needed for upper estimates. Allow a
finite signed phase source Q in the original-row phase equation

    (partial_t+v partial_x)nu=L_K^*nu+Q.               (FRC2)

The actual law representing nu may have an additional even source
channel; it need not have just the K row. Require that it have the
true martingale property above, and that its compact entropy source
has the time-density bound

    s_eta=integral L_K eta nu_t dt+integral eta Q,
    |s_eta(t,.)|(R)<=A_eta<infinity, eta in C_c^2.       (FRC3)

These assumptions are paid for the full-tail versions of the positive
linear-age/source-cohort tilts described in FRC6 below whenever the
specified actual original path law is given. No existence of a
whole-graph law for the unrestricted target is inferred.

## FRC2. Local second moment from a true martingale identity

For a nonnegative smooth compact spatial test phi, let

    F(x)=integral_(−infinity)^x phi(y)dy,
    0<=F<=||phi||_1.

Because X is continuous of finite variation, product Ito gives at
every localizing stop tau_n increasing to b

    integral_s^tau_n phi(X_t)V_t^2 dt
       =V_tau_n F(X_tau_n)−V_s F(X_s)
                            −integral_s^tau_n F(X_t)dV_t.        (FRC4)

Localize the velocity and the stochastic integral so the latter has
zero expectation. The endpoint is dominated by
||phi||_1 sup_t |V_t|, which is integrable. Nonnegativity, Fatou and
the same endpoint bound first prove integrability of the left side.
Then the localized endpoint convergence and monotone convergence
give the exact identity in expectation:

    E integral_s^b phi(X_t)V_t^2 dt
        =E[V_b F(X_b)−V_s F(X_s)].                    (FRC5)

Thus, for every spatial Borel set A of finite Lebesgue measure,

    integral_s^b integral_(x in A) v^2 nu_t(dx,dv)dt
       <=M (E|V_b|+E|V_s|)|A|.                        (FRC6)

In particular P=integral v^2 nu is a locally finite spacetime
measure even though integral v^2 nu_t over ALL space may be infinite.
This estimate uses a fixed spatial test; it does not give a joint
spacetime density or an arbitrary moving-set bound. Its bounded-
primitive martingale mechanism is already present in the inherited
LVM/GCO programme. Here it pays precisely the local second-moment
premise needed by the raw full-tail chart; it is not claimed as a
new general moment method.

The exact expectation assertion in FRC5 can also be verified directly
from the original full even row when desired. For a bounded predictable
integrand the compensated small marks are square integrable, and
the large marks are integrable because sigma>1. For the finite-source
tilted laws, the additional distinguished source has finite expected
count and bounded marks. The displayed localization argument requires
only the stated true martingale and integrable path supremum.

## FRC3. Raw convexity with no flux-at-infinity premise

Set rho=integral nu, j=integral v nu and

    H(t,x)=integral (x-y)_+ rho_t(dy).

The first position moment makes H finite. Its spatial gradient is
the cumulative rho, and

    H_t(t,x)=−integral_(y<=x) v nu_t(dy,dv).            (FRC7)

There is an explicit way to differentiate this again without imposing
an unproved boundary condition on the infinite global P. Smooth only
the spatial hinge by a compact nonnegative kernel g_e, whose cumulative
function is F_e. At a fixed x the actual product rule for
V_t F_e(x−X_t) gives

    partial_tt H_e(t,x)=integral v^2 g_e(x−y)nu_t(dy,dv).        (FRC8)

FRC6 pays this expression locally in time and x. The martingale part
has zero expectation after the same legitimate localization. Together
with the other derivatives this proves distributionally

    D^2 H = [[P,−j],[−j,rho]] >=0.                    (FRC9)

Hence H is convex and its subgradients are bounded by M and
M E sup|V|. There is no discarded constant flux from spatial infinity.
The original full-tail velocity has not been stopped.

Free stream the genuine endpoint phase laws outside the slab. The
extended moment matrix remains positive, its first-moment gradient
bound remains finite, and its local P is also paid directly by FRC5
for free streams. Exterior focusing is allowed. As in RCC, use the
global convex resolvent and identify the continuous forward chart
only on the actual nonatomic slab.

Use COMPACTLY SUPPORTED common positive base mollifiers for H, the
phase moments, compact entropy fields and the entire current. This
avoids requiring Gaussian integrability of the globally infinite P.
At positive scale P is finite locally, and all exact formulas

    A=Id+[[P,−j],[−j,rho]],
    pi=rho P−j^2,
    J=1+rho+P+pi                                      (FRC10)

hold as in RCC. The addition of Id makes the smooth map globally
invertible even where a compact observation has zero mass. No
everywhere-positive observed phase density is required.

## FRC4. Full-tail hinge flux on compact threshold intervals

For eta_a(v)=(a−v)_+, increment evenness gives the extended nonnegative
integral

    L_K eta_a(v)
      =(1/2)integral (|w|−|a−v|)_+ K(t,x,v,w)dw.       (FRC11)

For a!=v its upper bound is exactly

    L_K eta_a(v)
       <=Lambda |a−v|^(1−sigma)/[sigma(sigma−1)].      (FRC12)

At a=v it can be infinite; the threshold singularity is locally
integrable because 1−sigma>−1. If the lower stable bound is present,
the same expression with lambda is a lower bound. For each L>0,

    sup_v integral_(−L)^L L_K eta_a(v)da
       <=2Lambda L^(2−sigma)
                   /[sigma(sigma−1)(2−sigma)].        (FRC13)

Indeed the integral of the symmetric decreasing function
|a−v|^(1−sigma) over [−L,L] is maximized at v=0. Its integral over
ALL thresholds is infinite, and that false global bound is not used.

Write W_a=integral L_K eta_a(v)nu_t(dv)dt. FRC13 pays its full
vertical mass on every compact threshold interval, uniformly in the
actual velocity. After a base-only chart push, its threshold-integrated
base variation is bounded by C_(L,sigma) rho/J. Thus, when an ordinary
active chart measure m is identified, the vertical base variation is
dominated by C_(L,sigma)m dy. It gives no mass to zero-active-density
sets. This alone does not rule out invisible horizontal pressure.

The distributional current identity is legal despite the pointwise
hinge singularity. For psi in C_c^infinity of the threshold, the
function

    v -> integral psi'(a)(a−v)_+ da
         =−integral psi(a)1_(v<a)da

is bounded and smooth in v, with compactly supported derivatives.
Testing the phase equation with this function proves

    T=(rho_<a,j_<a,−W_a),
    div T=Q(v<a)da,                                   (FRC14)

with the genuine time and localization faces. FRC13 justifies the
threshold interchange. No separate finite-variation assertion for
partial_a W is made.

## FRC5. RCC's complete local lift now applies

The compact entropy generator remains bounded under the entire stable
upper row: its second difference is bounded by a multiple of
min(|w|^2,1). Thus FRC3 is compatible with the full tail. RCC's
two compact-entropy pair integrands have bounds independent of the
unobserved velocity. Consequently

    ||grad(C_eta composed with G)||_infinity
                                         <=C_eta(1+A_eta),       (FRC15)

uniformly in the common observation scale. Likewise, for a compact
threshold strip,

    integral_(−L)^L |A(rho_<a,j_<a)/J|da <=C_L         (FRC16)

by the exact symmetric pair formula and its threshold second gap.
These are pointwise LOCAL chart estimates, so an infinite global
second moment causes no defect.

FRC13 replaces the bounded-jump global-threshold estimate in RCC5.
It gives finite normal-current compactness on common compact chart
and threshold sets. The negative vertical sign, every actual phase
source mark and the time faces survive. The 1-Lipschitz inverse-
resolvent homotopy gives genuine physical pushback. The compact
entropy product rule and the whole-work identity are exactly

    grad c_eta dot Hhat_a
        =[G_eta rho_<a+rho_eta j_<a−j_eta rho_<a]/J.    (FRC17)

As in RCC, the product limit is taken for the entire normal current
and its actual boundary. It does not factor a pair of unrelated weak
limits. No bounded-velocity approximation or deletion of large
physical marks has been used.

## FRC6. Full-tail positive source tilts and limitations

Start from an actual original full-tail law with the displayed
sigma>1 upper row, a finite initial first position moment and an
initial p velocity moment for some 1<p<sigma. The standard conditional
upper-row maximal estimate and layer cake give finite E sup|V|^p.
Take a genuine even source channel in a fixed finite annulus. LMT's
positive path martingale and PCT's distinguished-source terminal
density use only that actual finite count and its compensator, so
their algebra and original post-source futures are unchanged.

For the original full-tail conditional future, the same p-th maximal
moment estimate has a constant times 1+|V_pre+w|^p. The source mark w
is bounded. Source-by-source compensation therefore pays the tilted
E sup|V|^p and first position moment, as in LMT13, with no use of a
global second moment. Their augmented velocities are true martingales:
the original or source-deleted row and the distinguished even source
all have zero first increment moment, with finite expected jump
contribution in this p scope. The direct path law pays existence even
when the terminal conditional hazard diverges.

Their original-K phase source remains

    Q=c kappa[beta_source,post^P−lambda_0 mu_t dt],

and its compact entropy source bound is C_eta(1+c), exactly as before.
Consequently FRC applies whenever the original law has the stated
nonatomic spatial marginal property. If it also has an ordinary
whole velocity graph, the fixed-h tilt preserves that graph by
absolute continuity; that is an additional inherited premise, not a
conclusion for the target. FRC itself does not need monokineticity.

This extends the RAW compact-entropy/current theorem to the original
full stable tail for sigma>1. It does not extend HST's uniform short-
slab H1 estimate without a separate uniform bound on integral beta P:
the time-collapsed FRC6 bound by itself need not pay that localized
1/h factor. It also does not extend the result to sigma<=1, where
both the global first-moment hinge framework and its full-tail hinge
generator require a different construction. Source-tag normality,
critical-time work and the unrestricted Holder conclusion remain open.

## Provenance

- RCC `root_raw_conservative_compact_entropy_lift.md`, independently
  audited at `eb9003f8eedcd66969e6aed7b2ac5f5315ce7c5a`.
- LMT/PCT: exact actual positive source laws and original futures;
  their original notes retain their original bounded-jump scope.
- VCW/LVM/GCO: inherited bounded-primitive streaming estimates and
  full-tail local moment methods. FRC4--6 explicitly pay the precise
  moment premise used here without pretending that global P is finite.
- FCV/CBL already used local full-tail second moments for sigma>1 in
  their different, genuinely stopped binary scope. FRC concerns the
  complete conservative law and its compact entropy chains.
