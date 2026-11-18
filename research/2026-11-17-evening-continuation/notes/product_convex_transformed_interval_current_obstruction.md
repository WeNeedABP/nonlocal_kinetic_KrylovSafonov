# Stability of the full-interval snapshot obstruction under fixed smooth convex coordinate transforms

Date: 2026-11-18 UTC. Author: /root/product_current.
Identifier: **CTI28**, version 2.
Version 2 states the C^2 classical regularity and the nonnegative penalty convention explicitly; the current estimate is unchanged.
Status: exact one-time extension of FIO28 that retains the TRUE original Bregman birth. It is not a native future-strip counterexample and does not rule out a transformation used with additional native dynamic information.

## 1. Statement and exact scope

Let Phi:[0,delta_raw]->[0,D] be increasing and convex, Phi(0)=0,
Phi(delta_raw)=D. Fix an interval length

    D<ell<2D.

Assume Phi is C^2 with strictly positive derivative on a neighborhood
of u_*=Phi^(-1)(ell/2), and u_* is strictly inside (0,delta_raw).
These assumptions include the fixed smooth quadratic, power,
exponential and reciprocal-type transforms at an ordinary interior
active level.

There are a fixed finite original contrast, one sequence of C^2
classical common-field snapshots with bounded disjoint RAW coordinates u_i,
and genuine original time jets T u_i=-L_k u_i, such that the full
interval risk of the TRANSFORMED coordinates v_i=Phi(u_i) satisfies

    E<=C s exp(-A^2/64),
    J<=-c s A^(-sigma),                              (CTI1)

for every positive increment-even auxiliary row for which the
complete current is defined. Here s>0 is one sufficiently small
constant chosen BEFORE A tends to infinity.

The original transformed-coordinate Bregman birth is explicitly
included in J. Thus CTI1 is not obtained by prescribing an arbitrary
transformed time jet.

## 2. Put FIO's template inside a small regular transformed range

Use the complete FIO28 v1 population and smooth receiver profiles.
Denote its active template coordinate by v^0, with source heights
0.5, 0.5+L and 0.9, and L=exp(-A^2/64). Its original interval
length is 1.

Set

    v_*=ell/2, b=v_*-s/2,
    v=b+s v^0

on every active color slice, while the opposite coordinate remains
zero. Every old decision threshold is transformed in the same way.
Their sum is

    2b+s=ell.

Choose a fixed small s so all transformed active profiles and
decision thresholds lie in a compact neighborhood of v_* contained
in (ell-D,D). This is possible because ell/2 lies strictly inside
that interval. The actual larger decision range [ell-D,D] creates
no new better minimizer: the three old breakpoints remain feasible,
and the convex decision objective has its same minimizing
breakpoint(s).

The exact old losses, receiving cost curvatures and risk scale by s.
In particular,

    A_j^v(h)<=0 for every source and every mark,
    E=s E^0,
    t_j^v=t_j^0.                                    (CTI2)

The true KKT tangents are unchanged. The transformed coordinate
values stay away from zero and from the cap on each occupied
receiving slice; the inactive opposite coordinate stays exactly zero.

Let psi=Phi^(-1), and define the RAW receiver profiles by

    u=psi(v).

They are C^2 and bounded in an interior subinterval of
(0,delta_raw). Distinct spatial slices make them compatible with
one common C^2 raw field, exactly as in FIO28. If Phi is smooth on
the chosen range, the raw fields may be taken smooth as well.

## 3. Retain the original equation and its genuine transformed birth

Choose the same original source coefficients k_j as in FIO28,
with the fixed contrast selected there, and impose the RAW material
jets

    T u_j=-L_(k_j)u_j.

The transformed material derivative is therefore

    T v_j=Phi'(u_j)T u_j,

not -L_(k_j)v_j. Their difference is the exact nonnegative birth

    B_j=(1/2)int k_j[
       (v_plus-v_j)-Phi'(u_j)(u_plus-u_j)
      +(v_minus-v_j)-Phi'(u_j)(u_minus-u_j)]nu(dh)>=0. (CTI3)

Equivalently,

    T v_j=-L_(k_j)v_j+B_j.

Because Phi is C^2 and its derivative is bounded below on the chosen
fixed raw interval, psi is C^2 there. Taylor's formula gives a finite
constant C_Phi such that for every permitted sender and receiver,

    0<=v_r-v_s-Phi'(u_s)(u_r-u_s)
                                      <=C_Phi(v_r-v_s)^2. (CTI4)

For example the upper constant follows from
(1/2)sup(Phi')sup|psi''| on this interval. It is independent of A.

Thus the ACTUAL current is

    J=J_template-scaled +sum_j m_j t_j B_j.           (CTI5)

The physical row contribution is still nonpositive for every q by
CTI2. No part of the original convex birth has been discarded in
the adverse direction.

## 4. The real birth is second order in the small active range

FIO28 proves the unweighted complete square-increment bound

    sum_j m_j int [
       (v_j^0(h)-v_j^0(0))^2
      +(v_j^0(-h)-v_j^0(0))^2]nu(dh)
                                  <=C[A^(-sigma)+L^2]. (CTI6)

Since 0<=t_j<=1, CTI3--4 and the scaling give

    sum_j m_j t_j B_j
        <=C_Phi Lambda C s^2[A^(-sigma)+L^2].         (CTI7)

The original FIO material margin, after scaling, is

    J_template-scaled<=-c_0 s A^(-sigma)

for all large A. Choose s small enough that

    C_Phi Lambda C s<=c_0/4,

as well as the earlier range constraints. This is a FIXED choice.
Then, for A sufficiently large, CTI5--7 imply

    J<=-(c_0/2)s A^(-sigma),

which proves CTI1 together with the scaled risk estimate.

The mechanism is a local-range comparison: the adverse original
tangent is first order in the selected transformed range s, while
the genuine convex birth is second order. A very curved fixed
transform merely forces a smaller fixed s; it does not erase the
test.

## 5. Common raw-field realization and what is NOT asserted

On the blue and red spatial slices set respectively

    W=delta_raw-B-u_0,
    W=1-delta_raw+B+u_1,

with a sufficiently small fixed nonnegative buffer and cap
delta_raw<1/4 if the repository's bounded-hinge convention is used.
The interior raw range supplies a strict buffer margin. Interpolate
through the central raw range between differently colored slices.
Choose the original row smooth in the spatial variable with the
prescribed source coefficients, and assign the original material
jet there. Thus the transform is applied to a genuine common raw
coordinate field, not to independent artificial receiving labels.

The construction still supplies only a snapshot. It does not prove
that the profiles arise from the original near-cap initial law,
satisfy the equation on a fixed future strip, or obey an
alpha-dependent native small-deficit history. A transformation
depending on alpha may also have to be analyzed jointly with its
actual native range and constants; the statement here fixes Phi
before the large-score parameter A grows.

The result does not cover the POST-AVERAGING localized functional
[B-C R]_+. Its threshold, receiving convention and signed reservoir
are different. In particular, that functional must not be identified
with an interval risk of one fixed coordinate transform.

A PER-PARTICLE positive part does have a simple relation:
for C>=0, 0<=a<=delta and c<=delta,

    [(a-c)_+-C(delta^2-a^2)]_+
                 =[a+C a^2-(c+C delta^2)]_+.

This is a fixed smooth quadratic coordinate transform with a shifted
threshold, so it is within the present instantaneous scope whenever
the resulting interval parameters are admissible.

## Sources

FIO28 v1, notes/receiving_full_interval_nonpositive_cost_current_obstruction.md,
git blob 9c61ca2a50d8eb0af13049b1a35395316123637e, supplies the all-mark
sublevel profiles, the fixed original contrast and CTI6. Its matching
independent audit is 202231bb1fefb5863eb2bd029d512cdc80a388b0.

The inverse-coordinate Taylor estimate and the retained-original-birth
extension are derived here. The target remains unresolved.

Fixed active deadline: 2026-11-18 04:39:15 UTC.
