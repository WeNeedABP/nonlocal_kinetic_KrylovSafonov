# Free-law rank rigidity for measurable mixtures of curve densities

Date: 2026-10-28. Author: /root/l1_countertest.
Status: complete conditional positive criterion; independent audit requested.
This extends FRC's reference-measure class. It concerns constant-velocity
free laws only and does not replace an actual stable process by free paths.

## FCM1. Exact representation hypothesis and conclusion

Let J be a bounded open interval. Let mu_0,mu_1 be finite positive phase
measures on R^2, with coordinates (a,v) and velocities bounded by B.
Their free paths are X_t=a+t v. Assume the two spatial occupations have
ordinary L1 densities rho_i and rho_0 rho_1=0 almost everywhere. Assume
the mu_0 spatial marginal is nonatomic at EVERY deterministic t in J.

The new reference hypothesis is an explicit measurable representation

    mu_1=integral_Omega gamma_omega#(h(omega,s)ds) pi(domega),
    gamma_omega:[0,1]->R^2,                          (FCM1.1)

where Omega is a standard Borel space with a sigma-finite measure pi,
the map (omega,s)->gamma_omega(s) is measurable, every curve is
Lipschitz with a finite curve-dependent constant, and h>=0 is measurable
with finite total integral. Require

    |gamma'_omega(s)|>0 for h(omega,s)ds pi(domega)-a.e. point. (FCM1.2)

The derivative is taken at its almost-everywhere existence points;
finite differences supply a jointly measurable version there. Condition
(FCM1.2) is essential: allowing positive h mass on constant curves would
make every phase measure a vacuous example of (FCM1.1).

Then, for mu_0-almost every observed phase point z=(a_0,v_0),

    R_z(t)=mu_1{(a,v):a+t v<=a_0+t v_0}

is locally absolutely continuous and constant on J. Moreover mu_0
tensor mu_1 gives zero mass to free pairs that change spatial order
inside J. Every Borel restriction of the reference measure retains the
same representation, by multiplying h by its phase indicator.

This is an Alberti-type curve-density hypothesis written out explicitly.
No theorem that arbitrary measures with AC spatial projections possess
such a representation is assumed.

## FCM2. Critical crossing parameters are removed before disintegration

Write gamma_omega(s)=(a(omega,s),v(omega,s)). At a parameter where its
derivative exists and is nonzero, and for an observed point with
v_0!=v(omega,s), the crossing time is

    tau_z(omega,s)=(a(omega,s)-a_0)/(v_0-v(omega,s)).

Its s derivative vanishes precisely when

    a'(omega,s)(v_0-v(omega,s))
       +(a(omega,s)-a_0)v'(omega,s)=0.               (FCM2.1)

If v'=0, nonzero curve speed makes a'!=0, so this is impossible when
v_0!=v. If v'!=0, the critical centres lie on the tangent phase line

    a_0+t_s v_0=a(omega,s)+t_s v(omega,s),
    t_s=-a'(omega,s)/v'(omega,s).                    (FCM2.2)

At a critical centre the crossing time equals t_s. If t_s belongs to
J, the all-time no-atom assumption gives mu_0 mass zero to this line.
Thus for every admissible parameter the mu_0 mass of its critical
centres whose crossing is in J is zero. Fubini with the finite measure
h ds pi(domega) gives, for mu_0-almost every z,

    integral h 1_{tau_z in J, v!=v_0, partial_s tau_z=0}
                                           ds pi(domega)=0. (FCM2.3)

This order of integration handles an uncountable curve family directly;
it does not take an unjustified intersection of curve-dependent full
mu_0-measure sets.

## FCM3. Absolute continuity of the conditional crossing-time measure

Fix a centre z satisfying (FCM2.3). Restrict parameters to
|v-v_0|>1/n and crossing times in a compact subinterval of J. On each
curve the ratio defining tau_z is the restriction of a Lipschitz
function of s. For example replace 1/u away from |u|>1/n by a bounded
Lipschitz extension on the real line and multiply by a-a_0. Each curve
is bounded and Lipschitz on [0,1], so this extended function is Lipschitz.
Its derivative agrees with the ratio derivative on the restricted set.

For pi-almost every curve, (FCM2.3) and Fubini say that this derivative
is nonzero at h ds-almost every relevant parameter. The one-dimensional
area formula then implies that its crossing-time pushforward is
absolutely continuous on the compact time interval. Integrating these
AC measures over pi preserves absolute continuity: every fixed
Lebesgue-null time set has zero mass for almost every component.
Exhaust the velocity cutoffs and compact time intervals.

The reference measure has no phase point atoms. Indeed a Lipschitz
curve with nonzero derivative h ds-almost everywhere assigns zero h ds
mass to the inverse image of a point, again by the area formula;
integrating over pi preserves that property. Equal-velocity pairs away
from the phase diagonal never change order. Hence all relevant
crossings are accounted for by the AC crossing-time measure above.

Each reference free line contributes a signed step to R_z, with sign
determined by v_0-v. Its distributional derivative is dominated by that
AC crossing-time measure, and its total variation is bounded by the
reference mass. Therefore R_z is locally AC. The crossing measure has
no atoms, so its AC version agrees with the actual CDF expression at
every time, not merely almost every time.

## FCM4. The already-paid trace makes the cone argument legitimate

At almost every t the reference spatial CDF H_1(t,.) is absolutely
continuous. At almost every spatial point where rho_1(t,x)=0 its
ordinary derivative exists and equals zero. Segregation and the
observed L1 occupation put mu_0-almost every free path at those points
for almost every t.

The bounded-velocity cone comparison, together with the observed speed
bound, gives

    |R_z(t+h)-R_z(t)|
      <=H_1(t,X_t+2B|h|)-H_1(t,X_t-2B|h|)=o(|h|).

Thus the now-AC cross-rank has derivative zero almost everywhere and
is constant. To remove cancellation between crossing directions,
restrict the observed velocities above one rational threshold and the
reference velocities below a smaller rational threshold. The same
proof applies to these dominated subpopulations and the cross-rank is
monotone, so no such crossing occurs. Reverse the inequalities and
take the countable union over thresholds. This proves FCM1.

## FCM5. A genuinely larger reference-measure class

Let kappa be a compact nonatomic probability measure carried by a
Cantor set C of upper box dimension zero. Let h_0>=0 be any nonzero
compactly supported L1 function, with no boundedness assumption. Then

    mu_1(da,dv)=h_0(a)da kappa(dv)

has representation (FCM1.1) by horizontal curve pieces; split the
compact a interval into countably many parameterized unit intervals
if needed. Its spatial projections have L1 densities at every time.

This measure gives zero mass to every set of sigma-finite H1 measure.
For a set of finite H1 measure, only countably many horizontal slices
can have positive one-dimensional Lebesgue measure, since those slices
are disjoint and their H1 masses sum to at most the finite total.
All other slices have zero h_0(a)da mass. The countable exceptional
velocity set has zero kappa mass. Countable unions prove the assertion.

Its phase support has Hausdorff dimension at most one, since C has
upper box dimension zero. Thus it admits no positive-mass finite
s-energy piece with s>1. Consequently it lies outside both the
sigma-finite-length carrier premise of FRC and the supercritical
energy premise of FRE, while the present curve-mixture criterion
applies. This comparison concerns those two phase criteria; it does
not assert that every instance avoids all other density criteria.

The unresolved free-law class includes measures lacking both these
energy pieces and the explicit curve-density representation. Actual
stable laws add a further difficulty: their crossing times are not
the radial ratios of fixed initial phase points used here. No such
replacement has been made in this proof.
