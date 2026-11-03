# Reconstruction of the time-dependent and moving radial applications

Date: 3 November 2026. Reviewer: `/root`.
Candidates, in their final locally bounded-exterior versions:

- TRH, `counter_time_dependent_radial_holder.md`, Git blob
  `c9c490f026c872299bbd7c176807edaf0bf9165b`.
- MRH, `counter_moving_radial_holder.md`, Git blob
  `f099d511911829a1072fa1512299566237b79ceb`.

**Verdict: NO_GAP_FOUND in the stated proper classes.** I read both
complete applications, reconstructed their formulas, and read the
actual STF2 temporal interface at its exact source blob
`13af34dfef791bb2d2ff03f3a6b14ffc1cb20e43`. I authored their OSP/TSB
coupling inputs and discussed the radial change of variable with the
author; this is a separate reconstruction of the application proofs,
not independent discovery or an independent audit of my own OSP/TSB
theorems. Those inputs have their separate counterexample-agent
receipts. I requested the local-tail source refinement reflected in
the two versions above. No full-target resolution is inferred.

## 1. Exact scalar measure and domain

At a zero relative velocity, the coordinate Y=|x-X|^2+J_r(v-V)
equals |x-X|^2 and a velocity increment w adds
J_r(w)=(r^2+|w|^2)^q-r^(2q), independently of the source radius.
Its inverse squared mark radius is
v(z)=(r^(2q)+z)^(1/q)-r^2. The stable tail is exactly
(|S^(d-1)|/sigma)v(z)^(-sigma/2); differentiating gives the stated
positive decreasing density, including its factor 1/(2q).

For z=F_h(v)=(h+v)^q-h^q, the ratio
F_h(v)/[v(h+v)^(q-1)] lies in [1,q]. Therefore the logarithmic
tail derivative z nu_r(z)/N_r(z) lies in
[sigma/(2q),sigma/2]. Integrating gives exact global weak scaling.
The density normalization at one is uniformly positive and finite
as r ranges in [0,rho_*]. This checks every scalar-base hypothesis,
including the Borel time-dependent base used by MRH.

For y<=3Y0 and r<=rho_*, the actual source radius is at most
4^(1/(2q))rho_*<=R0/2. Every extended scalar value used before
cutoff is consequently a bounded true profile value. For source
y<=Y0, a disagreement with the actual exterior requires
J_r(w)>Y0, hence |w|>rho_*sqrt(2^(1/q)-1). This fixed positive
threshold is uniform in r, including r=0. The complete tail error
is therefore C Lambda M with only structural constants.

## 2. Essential source and selected scalar row

The revised proofs correctly truncate the true far tail before
extending almost-everywhere inequalities to the selected source
fiber. On a fixed small mark ball all nearby receivers remain
within the original classical region; its extremals and material
derivative are continuous. The discarded actual tail is bounded
absolutely. At the selected source, the small receiving values
coincide with the scalar lift; its own bounded tail is restored
with another structural cost. This proves the desired full scalar
extremal inequalities without continuity of the true exterior and
without evaluating an arbitrary representative of h at a null fiber.

Projection of U_t onto the interval [M^-,M^+] and convex interpolation
of the two sign-extremizing rows gives the exact pointwise scalar
equation. The denominator-zero cases are correct: either the two
ellipticity endpoints agree, or the entire receiving response is zero.
All response integrals are Borel, using the bounded cutoff function,
its individual positive-y derivative, and the uniform finite first
moment. In the moving case no time continuity of nu_(r(t)) is used.

## 3. The moving-center cancellation does not differentiate r

For y>0 the common trace is
G(t,y)=f(t,X(t)+sqrt(y)e1,V(t)); it is also the corresponding
negative-sign trace. At the relative velocity center, local evenness
makes grad_v f=0. Differentiating either actual trace at fixed y
therefore gives G_t=f_t+X' dot grad_x f. The two spatial gradients
are plus and minus 2sqrt(y)e1 G_y. The actual material derivatives
are consequently G_t plus and minus
2sqrt(y)(V-X') dot e1 G_y, exactly as MRH states.

Both source points have the same radial receiving function and
the same scalar extremal interval, even though their actual kernels
can differ. Averaging their upper inequalities and their lower
inequalities separately cancels the center term. No bound on X',
V', or any derivative of r is present. Indeed r can be merely Borel:
the time derivative was taken on the actual classical trace, and
not on the moving coordinate formula at a general velocity.

Only positive y is needed for this argument. The scalar process
has positive increments, so the fixed-function cutoff error is
controlled on the compact bounded below by the smaller starting y.
After the cutoff/gap limits, the structural Holder estimate extends
to y=0 by continuity of the actual trace. No bounded G_y at zero
or unproved equation at a singular scalar endpoint is assumed.

## 4. Spatial and temporal coordinate transfers

OSP gives a scalar spatial exponent beta and time exponent beta/a1.
For fixed r, Y_r(x,v) is uniformly Lipschitz on the displayed fixed
phase box. TRH's explicit c gives Y_r<=Y0/64, safely inside both
scalar output intervals. Since a1<1, its time exponent exceeds beta;
the Euclidean C^beta conclusion follows. The fixed affine time
restriction multiplies both ellipticity bounds equally and leaves
the exponent's contrast ratio unchanged.

In MRH only the SAME-TIME phase transfer is made from the moving
coordinate. Its common-patch hypothesis is explicit: the bounds
on the center positions place one fixed outer phase box inside
every moving inner box over the entire comparison time interval.
Those bounds contain no center speeds. Without this condition the
note asserts only a moving-core same-time estimate.

On the common patch, the Euclidean beta seminorm controls the
kinetic same-time beta seminorm. STF2 then gives the true original
characteristic estimate h^(beta/sigma), with bounded actual tail
and essential source retained. Comparing at the later common time
uses the STRONGER Euclidean spatial estimate to pay the free-flight
shift by h^beta. The resulting time exponent is therefore
min(beta,beta/sigma)=beta/max(1,sigma), as claimed. This argument
does not differentiate Y in time away from the velocity center.

## 5. Contrast and scope

The explicit beta is bounded below by c_sigma lambda/Lambda.
At lambda=1 the audited FPL stationary subfamily imposes a matching
inverse-contrast upper order for the radial class. This checks only
the order, not an optimal numerical exponent. The norm constants
also depend on the fixed interior geometry and absolute coefficients.

TRH allows arbitrary time-dependent scalar radial shapes. MRH adds
arbitrary bounded regularization schedules and arbitrary C1 center
motion, with the stated common-patch qualification for spacetime
regularity. Neither represents arbitrary kinetic solutions or sums
of unrelated profiles. The unrestricted authoritative target is
still unresolved.
