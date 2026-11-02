# Diffuse even mixing destroys the free graph; the infinite-activity gap is exact

Date: 2026-11-02. Author: /root/entropy_dissipation.
Status: elementary actual-law lemmas and a precise remaining cutoff gate.
These results do not supply a uniform small-jump passage for the target.

## DEM1. Finite-activity scalar rows cannot sustain a whole graph

Consider a scalar kinetic law on [0,T] with X'=V and a predictable even
finite-activity velocity-jump row. Assume its total rate is bounded by M
uniformly in the history and state. Assume it contains a fixed nonzero
finite mark channel

    j(w)dw,   supported in a<=|w|<=b,   0<a<b<infinity,

with j integrable and positive on a set of positive Lebesgue measure.
The rest of the row may be arbitrarily measurable and adapted. No
continuity or source-receiver symmetry is imposed.

The law can be realized with the fixed channel plus a dominated proposal
process for the remaining finite rate, with total proposal intensity at
most M. Equivalently one can read the following estimate from the usual
finite-jump path likelihood. Conditional on any initial phase (x0,v0),
the event with exactly ONE accepted fixed-channel jump (tau,w) and no
other proposal has subprobability at least

    exp(-MT) j(w) d tau dw.                                  (DEM1)

The trajectory on this event is exactly free before and after the jump.
Evenness makes the finite-activity velocity drift zero; there is no
unrecorded compensation drift between jumps. At terminal time T,

    v=v0+w,    x=x0+v0 T+w(T-tau).

The map (tau,w) -> (x,v) has Jacobian absolute value |w|. Hence the
actual terminal phase law contains the nonzero Lebesgue-density component

    exp(-MT) j(v-v0)/|v-v0|
       1_{0<(x-x0-v0T)/(v-v0)<T} dx dv.                      (DEM2)

Restricting tau to any interior time interval gives the corresponding
restricted region. The formula is only a lower submeasure; extra jump
histories add a nonnegative measure and cannot remove it.

Mixing DEM2 over an arbitrary initial phase distribution retains a
nonzero absolutely continuous phase component. Every Borel velocity
graph {(x,v):v=u(x)} has two-dimensional Lebesgue measure zero.
Therefore the terminal law cannot be carried by such a graph. The
argument applies at every positive deterministic time after the start,
so a whole ordinary graph is impossible in this finite-activity class.

In particular, adding ANY positive constant-rate even diffuse finite
channel to IMS's two free Cantor streams destroys their whole graph
immediately. Smallness of the new rate does not preserve exact graph
support. This rules out that direct perturbation of the countertest.

## DEM2. Even two-point marks already create overlap from a nonatomic stream

The diffuse-mark Jacobian is not the only obstruction. Start with a
nonatomic spatial distribution mu and one initial velocity v0. Suppose
the finite row contains equal positive-rate atoms at +r and -r, r>0,
and still has total rate bounded by M.

After conditioning on one floor jump and no other proposal, the two
terminal velocity values v0+r and v0-r have spatial density submeasures,
in centered position y=x-v0T,

    q_+(y) >= c exp(-MT) mu((y-rT,y))/r,
    q_-(y) >= c exp(-MT) mu((y,y+rT))/r,                      (DEM3)

where c is the floor rate of each sign. These follow by integrating
the uniformly Lebesgue jump time and changing from tau to position.

Because mu is nonatomic and nonzero, there are distinct support points
a<b with b-a<rT. Choose disjoint small neighborhoods of a and b with
positive mu masses, and an open interval of y strictly between them
such that both neighborhoods fit in the intervals of DEM3. On that
interval q_+ and q_- are simultaneously strictly positive, with an
explicit positive lower bound in terms of the two neighborhood masses.

The same positions therefore carry two different velocities with
positive conditional probabilities. This excludes a graph even with
discrete marks. Here the two opposite signs supplied by evenness give
a direct overlap mechanism. A single atom at the initial position would
not give this particular one-jump overlap; the nonatomic premise is
essential to DEM2 as stated.

Applied to the free Cantor streams, their initial static subpopulation
already has the required nonatomic spatial law. Arbitrarily weak
two-point even mixing, when the remaining dynamics stay finite rate,
therefore destroys the whole graph as well.

## DEM3. Why symmetric microsteps do not preserve OMG's construction

The coarse asymmetric martingale update in OMG can be reproduced at
the level of its terminal distribution by a symmetric gambler's-ruin
walk: start at v_n, use symmetric small velocity steps, and stop when
the walk reaches v_(n+1) or w_n. The two hitting probabilities are
exactly the martingale interpolation probabilities q_n and 1-q_n.

If the velocity quadratic-variation rate is at most C, the stopped
square-martingale identity imposes the expected duration bound

    C E(duration)
       >= E|V_exit-v_n|^2
       =(v_n-v_(n+1))(w_n-v_n)

with the endpoint ordering chosen appropriately. In OMG the size of
this variance is of order |v_n|, not |v_n|^2, because the rare exit
has order-one size. One may make the amplitudes smaller than the
available stage durations, so bounded bracket density alone does not
forbid such a symmetric stochastic embedding.

What fails in the direct embedding is the deterministic-stream graph
description. Diffuse holding times and the two signs create receiving
position distributions of the form DEM3. The countably many deterministic
translations used to establish OMG's whole graph no longer describe the
law. One cannot keep that graph argument after replacing atomic-time
branching by an ordinary even Poisson mechanism.

This is a specific failure, not a proof that every possible infinite-
activity adapted construction must lose its graph.

## DEM4. The actual stable cutoff has exactly the missing probability loss

For a bounded-jump stable row of order sigma in (0,2), truncate jumps
below epsilon. The total remaining rate is bounded by

    M_epsilon <= C Lambda epsilon^(-sigma),

and a fixed annular channel remains. DEM1 therefore gives a genuine
nonzero phase-density component for EVERY truncated row, but its
explicit lower mass contains

    exp[-C Lambda T epsilon^(-sigma)].                         (DEM4)

This tends to zero as epsilon decreases. Nothing in DEM1--3 justifies
retaining a positive phase-density component in the original
infinite-activity limit. Weak limits of absolutely continuous
submeasures whose masses vanish give no contradiction to graph support.

The omitted small jumps have a uniform bracket bound

    E sup_(t<=T)|M_t^(<epsilon)|^2
       <= C Lambda T epsilon^(2-sigma),                        (DEM5)

by their even martingale structure and the elementary L2 maximal
inequality. That is an actual useful smallness statement. It does not
identify the terminal law under measurable feedback with a fixed
translation of the finite-jump law. Changing a floor mark or its time
can change all later accepted small marks through the original row.

Consequently one cannot combine DEM2 with DEM5 by a bare assertion
that a small perturbation preserves absolute continuity or a common
part. An arbitrarily small measurable perturbation of a diffuse random
variable can concentrate it on a grid. Even a mean-preserving
randomized rounding has this property, so conditional first-moment
preservation alone does not pay the missing interface. The kinetic
chronology and the exact even jump mechanism require an additional
argument.

The precise remaining action is to control the small-jump response
relative to the same two-variable source map, or to prove a source-
sensitive signed cancellation for EMD's tagged pressure term. The
finite-activity obstruction identifies why the original lower noise
is indispensable and why a direct diffuse-clock version of the
source-free geometric countertest has not been constructed.

Dependencies: elementary dominated Poisson realization and change of
variables; the explicit scalar bounded-jump even-row convention of the
repository. IMS and OMG supply only the calibration motivation.
No cutoff-independent Doeblin constant, target counterexample, or
unrestricted Holder estimate is asserted.
