# A common smooth cone flow can separate the one-switch cohorts

Date: 19 November 2026 UTC. Author: `/root/alternative`.
Identifier: **COS32**, version 1.
Status: complete auxiliary countercalibration. This does not treat
histories with two or more switches, the native bump-union source,
or the exact kinetic Hölder target.

The finite-mode reduction BPM32 has fixed disjoint velocity cones and
positive mode rates. Its original-coordinate/source provenance remains
essential. ICG32 separately shows that two different cone drift fields
can have nearly disjoint occupation. The calculation here addresses a
narrower question with a genuinely SINGLE smooth drift field for each
mode: can one common post-switch flow give a uniform overlap bound for
the two one-switch channels by canceling its endpoint Jacobian?

The answer is no. Both fields below are smooth, their deterministic
flows are unique and order preserving, and all structural velocity and
clock bounds are fixed. Their one-switch endpoint measures have
arbitrarily small overlap. The construction does not depend on a hidden
birth label; it uses only physical time, position, and the current mode.

## 1. Fixed parameters and the one-switch experiment

Fix

    T>0, D>0, 0<r<1/4, c>0.

The two modes have symmetric constant switching rate c. Their common
spatial drifts satisfy

    b_+(t,x)=1,
    -1-r <= b_-(t,x) <= -1+r.                         (COS1)

Start two cohorts at time zero, both in mode +, from x_0=0 and x_1=D.
Restrict each actual mode-clock law to the event of exactly one switch
on [0,T]. Conditional on that event, its switch time tau is uniform on
[0,T], and the path follows + before tau and - afterward. This event
has the same positive mass `m=cT exp(-cT)` for both starts.

Write mu_0 and mu_1 for the conditional terminal spatial probabilities.
For positive measures, `mu_0 wedge mu_1` denotes their largest common
submeasure. We construct a sequence of common smooth fields satisfying
COS1 for which

                 ||mu_0 wedge mu_1|| -> 0.            (COS2)

Thus the result is a failure of a UNIFORM overlap estimate for this
particular channel, not a claim that an individual smooth-stage density
has zero overlap.

## 2. Coordinates and two physical capture strips

During a minus flight put

    u=x+t,       z=x-t=u-2t.

We specify `u'=f(t,u)` with `|f|<=r`; then the physical drift is
`b_-(t,x)=-1+f(t,x+t)`, and

                  z'=-2+f in [-2-r,-2+r].            (COS3)

Consequently every minus flight passes through decreasing z, without
returning to an earlier strip. An unswitched plus cohort from x_i has
x=x_i+t, so at its actual switch birth it lies at

                  u=x_i+2tau,   z=x_i.               (COS4)

Choose a small lattice spacing delta>0. In a narrow strip immediately
below z=D we attract u toward the even lattice delta Z. In a separate
strip immediately below z=0 we attract u toward the odd midpoint
lattice delta(Z+1/2). Every even point is an exact equilibrium for the
second field as well. Therefore the leading cohort can pass through
the later strip while staying close to its first lattice; the trailing
cohort is captured by the other lattice.

Here is a smooth quantitative implementation, including the possible
repulsion of a leading trajectory inside the second strip.

## 3. Explicit smooth field and parameter choices

Fix `0<eta<1/100`, and put

    k=2 pi r/delta,
    A=log(100/eta),
    K=2(2+r)/(2-r),
    ell_O=A/k,             ell_E=(K+1)A/k,
    w_O=2(2+r)ell_O,       w_E=2(2+r)ell_E.           (COS5)

Take delta small enough that `w_E<D/2`. Let chi_E and chi_O be smooth
functions of z, between zero and one, with the following properties:

    support chi_E is contained in (D-w_E,D),
    chi_E=1 on the middle half of that interval;

    support chi_O is contained in (-w_O,0),
    chi_O=1 on the middle half of that interval.

The supports are disjoint. Set

    f(t,u)=r[-chi_E(u-2t)+chi_O(u-2t)]
                                      sin(2 pi u/delta).       (COS6)

This is a single globally smooth field, with `|f|<=r`. It has no
immutable-label argument. Its derivatives can depend on delta and eta;
no derivative bound is claimed or assumed in the cone class.

By COS3, a flight starting at the top of a strip of width w traverses
its middle half for at least `w/[2(2+r)]`, and spends at most
`w/(2-r)` in the whole strip. Therefore its integrated cutoff exposure
is at least ell_E or ell_O in the respective strip, while its total
odd-strip exposure is at most

                         K ell_O.                    (COS7)

The maximum time needed to finish the even strip after its switch
birth, and hence also to finish the smaller odd strip when born there,
is

    s_delta=w_E/(2-r)=K ell_E
                         =K(K+1)A/k.                 (COS8)

This tends to zero with delta at fixed eta and fixed structural data.

## 4. Exact sine-flow calculation

For a flight remaining within one lattice cell, put

                    y=tan(pi u/delta).

The identity `sin(2a)=2 tan(a)/(1+tan(a)^2)` gives exactly

    y'=-k chi_E(z)y       in the even strip,
    y'= k chi_O(z)y       in the odd strip.           (COS9)

These formulas also describe the limiting equilibria. Even lattice
points are stable for the first field and unstable but stationary for
the second; odd midpoints have the reverse roles. Smooth uniqueness
prevents crossing any such equilibrium while a given sign of the
field is active.

Consider first the leading cohort x_1=D. Exclude switch births for
which `D+2tau` lies within eta delta of an odd midpoint. At every other
birth,

                    |y(tau)| <= 1/eta.

After completing the even strip, COS7 and COS9 yield

    |y| <= eta^(-1) exp(-(K+1)A).

Any subsequent partial or complete odd-strip passage multiplies this
by at most `exp(K A)`. Between and after the strips, u is constant.
Consequently at every time after completion of the even strip,

    |y| <= eta^(-1) exp(-A)=1/100,
    dist(u,delta Z) < delta/20.                      (COS10)

Now consider the trailing cohort x_0=0. It starts at z=0 and can never
enter the leading strip. Exclude switch births for which `2tau` lies
within eta delta of an even point. At every remaining birth,

                    |y(tau)| >= pi eta.

After completing its odd strip, COS9 gives `|y|>=100 pi`; hence

    dist(u,delta(Z+1/2)) < delta/20.                  (COS11)

There are no further active strips for this flight. These inequalities
also hold when a birth is an exactly stable midpoint, using the
equilibrium directly rather than its infinite tangent coordinate.

The potential instability of the even lattice in the second strip is
therefore explicitly paid by the longer first exposure. It is not
silently treated as attraction in both strips.

## 5. Measure estimate and common-flow scope

On a time interval of length T, the excluded birth condition for either
cohort has Lebesgue measure at most

                         2 eta T+delta.              (COS12)

Indeed `x_i+2tau` runs through lattice cells at constant speed; the bad
fraction in every complete cell is 2 eta, and the two partial edge
cells contribute at most delta in time.

Also exclude the last s_delta units of switch time. Every remaining
leading trajectory has completed the even strip by T, and every
remaining trailing trajectory has completed the odd strip. COS10--11
place their final positions in the disjoint sets

    E_T={x: dist(x+T,delta Z)<delta/20},
    O_T={x: dist(x+T,delta(Z+1/2))<delta/20}.           (COS13)

Thus each conditional measure has a good part on one of these disjoint
sets and a bad part of mass at most

                     2 eta+delta/T+s_delta/T.

If two positive measures have mutually singular good parts, their
common submeasure has mass at most the sum of their bad masses. Hence

    ||mu_0 wedge mu_1||
           <=4 eta+2delta/T+2s_delta/T.              (COS14)

First choose eta small, then choose delta so that the strips are
disjoint and `(delta+s_delta)/T` is small. Equivalently, a diagonal
sequence with eta decreasing to zero and
`delta log(1/eta)/(rT)=o(eta)` proves COS2. The bounds on velocities,
the time horizon, the initial separation, and the switching rate have
not changed.

All deterministic coefficients here are smooth. In particular the
same-mode flow is a common order-preserving diffeomorphism at every
fixed stage. For one plus-to-minus switch, the endpoint derivative in
switch time is indeed

    D_x Phi_-(T,tau,x(tau))
                  [b_+(tau,x(tau))-b_-(tau,x(tau))]>0.          (COS15)

Its sign guarantees interval coverage, but its size can alternate so
strongly that the two conditional densities concentrate in disjoint
small lattice neighborhoods. Transforming endpoints by a common
minus-flow inverse does not change their overlap mass and therefore
does not remove this example.

## 6. What remains genuinely open

The full irreducible mode chain also has trajectories with two or more
switches. COS14 neither estimates their common mass nor excludes a
uniform comparison obtained from those histories, from all-time
occupation, or from a source-weighted selection. After a second switch
the trajectory no longer follows one of the two unswitched birth
curves used in COS4; the simple two-strip argument does not preserve a
color there. It must not be iterated without a new construction.

Moreover, this note supplies no native complementary fields whose
original ratio contacts generate COS6, and no bounded native source or
receiving-gap ledger. The bump-union source may therefore exclude this
geometry or pay the higher-switch comparison. The remaining useful
question is whether those full common histories and original positive
reserves enforce a comparison that the single channel does not.

## Provenance

- BPM32, `native_velocity_bump_ratio_positive_system.md`, blob
  `007a622276bde25c03554d27a083e2320602782a`: read in full; the original
  finite-mode system and its explicit remaining occupation step.
- ICG32, `native_independent_cone_grid_occupation_calibration.md`, blob
  `f71aa99d17c1cbe31f6bb63e836d624c4f0ba024`: the separate-drift grid
  calibration communicated by its author. No proof from that note is
  imported here; the single common smooth construction above is fully
  specified and checked directly.
- Root and receiving independently identified the monotone one-switch
  map and the possibility of a singular or highly uneven switch-time
  change of variables. COS5--14 give an explicit smooth realization of
  that particular limitation.
