# The quadratic tagged flux vanishes on regular pressure

Date: 2026-11-02. Author: /root/direct_contact.
Status: auxiliary consequence of AGT, independently suggested also
by /root/signed_current. This is a weighted quadratic limit, not an
unweighted signed-current or entropy-production bound.

Dependencies: AGT `current_anchored_gaussian_density_trace.md`, frozen
`8b6c55d7a2fd5ed2096308d709fbd0d1ab5f6cd1`, and its independent audits;
WCP/PWM for low-gap pressure and velocity tails; ATC for the exact
posterior covariance variables; HLS for the fixed-age unbounded-label
extension. All quantities belong to the same selected extreme law.

## QEV1. Posterior notation and the meaning of a regular component

At one positive physical observation write

 c=E V,       S=Var(V),       a=E T,
 q=1/rho,    j=rho Cov(T,V),  sigma=rho S/D,
 dlambda=(rho/(2D))(v-v')^2 dnu(v,T)dnu(v',T').       (QEV1)

In the inverse chart, lambda has base density sigma<=1. If S=0 set
all covariance-to-S quotients below to zero; their numerators are then
zero. The exact identity is

 q j^2/D = sigma [Cov(T,V)^2/S].                    (QEV2)

A prelimit 'regular component' below means AGT's POSITIVE LATENT
root-selected observation measure. First fix its true root gap lower
bound, bounded root velocities, compact time/base window, and one
anchored orientation. Let beta_e be its observed inverse-chart base
measure. It satisfies

       0<=beta_e<=sigma_e dy,
       theta_e=d beta_e/(sigma_e dy) in [0,1].       (QEV3)

This is not the original tube multiplied by an ordinary graph
indicator at a nearby time. The final statement is obtained by AGT's
two-orientation regular-root exhaustion.

## QEV2. Full posterior velocity variance tends to zero under beta_e

AGT traces the full posterior first moment to the anchored root
velocity u_0. It also traces the full posterior second moment to
u_0^2. For the latter, apply AGT first to bounded truncations of V^2.
The inequality

 sigma_e E[V^2 1_(|V|>R) | observation]
                    <=2 sigma_(V^2 1_(|V|>R)),      (QEV4)

and PWM's pressure velocity-tail payment remove the truncation. This
uses the H6/PWM moment scope already present in AGT, not a formal
second-moment test without tail control. The retained root has
|u_0|<=M.

For every posterior and every root value u_0,

 S_e <= E[(V-u_0)^2 | observation]
      = E[V^2 | observation]-2u_0 c_e+u_0^2.        (QEV5)

Integrate this nonnegative quantity under the latent selected measure.
AGT's first/second posterior traces and the bounded root velocity give

                        integral S_e d beta_e ->0. (QEV6)

The root value need not be a function of the prelimit observed base;
QEV5 is valid before that latent root variable is integrated out.
No division by the small posterior variance is used in this step.

## QEV3. A pair split controls the normalized covariance

Suppose |T|<=L. Let W=V-V', DeltaT=T-T', with two independent samples
from the same posterior. Then

 C=Cov(T,V)=(1/2)E[DeltaT W],
                         E W^2=2S.                (QEV7)

For a separate algebraic gap cutoff kappa>0, split C=C_low+C_high.
Cauchy--Schwarz and |DeltaT|<=2L give

 C_low^2<=L^2 E[W^2 1_(|W|<=kappa)],
 C_high^2<=2 L^2 S P(|W|>kappa).

Thus

 C^2/S <=4 L^2 {
       E[W^2 1_(|W|<=kappa)]/E W^2
                       +P(|W|>kappa)}.             (QEV8)

The constants are immaterial, but the first term is a PRESSURE fraction,
not an inverse-gap moment. Multiplying by beta_e and using theta_e<=1
bounds its integral by the full low-gap pressure mass:

 integral (C_e^2/S_e)d beta_e
   <=4L^2 lambda_e(|v-v'|<=kappa)
                +4L^2 integral P_e(|W|>kappa)d beta_e.   (QEV9)

The second term tends to zero at fixed kappa, since
P_e(|W|>kappa)<=2S_e/kappa^2 and QEV6 holds. WCP's uniform low-gap
pressure estimate makes the first term tend to zero as kappa decreases.
Consequently

          integral theta_e q_e j_e^2/D_e dy ->0.   (QEV10)

This proof uses only the bound on T, not continuity of T at the
crossings. It is even uniform over a family of observation-dependent
tags with the same fixed bound L. Identifying an actual tagged pair
law is not needed for this particular quadratic estimate.

## QEV4. The full weak energy measure has no regular pressure part

For a bounded tag, covariance Cauchy--Schwarz gives

              q_e j_e^2/D_e<=L^2 sigma_e.          (QEV11)

Hence the energy measures are locally bounded and dominated by the
positive pressure measures. For any weakly convergent subsequence,
apply QEV10 to every fixed regular root selection, then exhaust the
two orientations, root gap and root velocity cutoffs as in AGT7.
The positive unselected pieces have exactly their own actual base
limits; low-gap pressure and velocity tails vanish in the exhaustion.
The remaining base measure is carried by the original singular
pressure component.

Thus, after pushing back to the actual time--rank base, every weak
limit of the measures `(q_e j_e^2/D_e)dy` is singular with respect to
ordinary time--rank Lebesgue measure. Equivalently its Pi_ac component
is zero. This statement does not label a prelimit neighborhood of a
possibly nonclosed singular carrier as 'the singular part'.

In particular the regular contribution of
`q_e j_e^2/[(1+a_e)D_e]` also vanishes for bounded nonnegative tags.

## QEV5. Fixed-age nonnegative unbounded source labels

Let T>=0 be an actual fixed-h source label with HLS's uniform positive
pressure-tail payment. Put T_L=min(T,L), R_L=T-T_L, and a=E T.
Covariances are linear in T. Therefore

 q j_T^2/[(1+a)D]
   <=2 q j_(T_L)^2/D
                    +2 q j_(R_L)^2/[(1+a)D].      (QEV12)

ATC's positive weighted Cauchy--Schwarz gives
q j_(R_L)^2<=a_(R_L) p_(R_L). Since a_(R_L)<=a,

 q j_(R_L)^2/[(1+a)D]
       <=p_(R_L)/D<=2 sigma_(R_L).                 (QEV13)

At fixed h, HLS/PWM gives

       lim_(L->infinity) sup_e integral sigma_(R_L)=0

on the buffered pressure window. First take e->0 in the root-selected
regular component, using QEV10 for T_L, and then let L increase. This
proves the fixed-h limit

 integral_reg q_e j_T,e^2/[(1+a_e)D_e] ->0,         (QEV14)

with the same root-selection/exhaustion interpretation. The full
energy is bounded by 2 sigma_T, so the unselected regular pressure
exhaustion is paid by the same tag-pressure tail and bounded-tag
argument. No clipped source evolution equation is imposed.

The denominator 1+a is consequential. Division by a alone cannot be
substituted: when the ordinary tag mean is zero and a rare posterior
outlier carries the tag, the normalized expression with a in the
denominator can retain a nonzero pressure limit.

## QEV6. What this does not cancel

The result removes the REGULAR quadratic concentration of the tagged
flux with the q weight and the entropy denominator 1+a. It does not
bound j/D, does not give a trace of the uncentered tag secant, and
does not control `j partial_m log(1+a)`. On regular pressure q can
tend to zero, so the latter conclusions cannot follow by division.
The singular-pressure part of the quadratic energy is also retained.

ATC's exact stress system remains

 q j_t+2u_m j+pi a_m+partial_m(p_T-a pi)=-kappa qj.

QEV supplies a new strong weighted-square limit in this system.
Using it to handle the derivative terms would require an additional
justified compensated estimate. No such estimate is asserted here.
