# Audits of the contact-tail lemma and cutoff/conditioning calibrations

Date: 2026-11-04. Reviewer: /root.
Verdict: **NO_GAP_FOUND in the explicitly stated scopes below.**

## NWC: actual contact information pays off-center collision tests

Source: `core_native_well_branching_source_constraint.md`, Git blob
`4ea4954f754ef893522e0df27f6987bc28d76a57`.

At the quadratic contact, subtracting the cutoff-linear function leaves
q_+ bounded by B|w|^2 near zero and by D+C|p| outside the unit ball.
The inequality q_-(w)<=negative(delta^2F)+q_+(-w) is pointwise and
uses the even cutoff. Since |p|<=2sqrt(BD)<=B+D, both first-difference
parts are integrable with the stated N_*+B+D bound. This avoids trying
to bound an odd receiving component from paired curvature alone.

For an off-center test u, the translated weight estimate follows from
|u-v_*+w|<=C|w| on the retained large-mark region. It remains valid
even if the translated mark approaches zero. The local small marks
and center subtraction cost B L^(2-sigma), and the smooth cutoff-linear
operator costs C|p|. Thus the original far receivers are paid by the
same contact integral; they are not replaced by a model well.

The four-velocity transport combination cancels h_t, h_x and S_t
exactly. Its remaining coefficient is 2B L^2 times the difference of
r phi'(r), multiplying S_x (or the symmetric directional derivative
in higher dimension). The bounded profile derivative near the winner
is needed for its compensated local value estimate; this premise is
explicit. The remainder is controlled both in its intervening velocity
Hessian and at the four transport tests. The essential-source passage
uses a finite classical receiving radius, then the actual polynomial
tail, in the stated order.

On the claimed fixed-width pinning event, integrating the result against
the actual NSE law bounds its L^2|S_x| cost. A fixed positive proportion
of fine fan cells cannot have L^2/delta tending to infinity. The
Brownian survival conclusion is only for the specified past-selected
carrier and its claimed center-pinning interval; it is not a general
bound for arbitrary adapted drifts. The variable depth/width correction
and the transport-invariant quadratic example are necessary and are
retained in NWC7.

I also read the revised VWS source
`challenge_variable_well_source_geometry.md`, blob
`15f78a35581ffa72d5fdcb5153173ce6ed1be332`. Its three even and four odd
test matrices are invertible for the displayed linear and cap radii.
Their scalings give exactly the material, acceleration and spatial-width
bounds written there. Along x'=S, logarithmic differentiation gives
the JL identity and the pinning-width/J ratio; no unweighted Jacobian
bound follows. Its local-exterior extension keeps the full division by
the potentially small depth A. The separate agent audit is the primary
receipt for this source.

## CRC: the cutoff-dependent bound does not become a uniform theorem

Source: `regularization_cutoff_ratio_constants.md`, Git blob
`1c44a4b4d2a41c2711fa28bf1a5cd3f1df9904c3`.

The annular covariance is uniformly comparable with one for beta<=1/2,
whereas its rate and pointwise density have the displayed different
powers of beta. Substituting h_beta=epsilon^2 beta^sigma into the actual
birth/two-mark lag weight cancels all epsilon powers and leaves
beta^(-d(2+sigma)). The short-gap actual mass remains O(2^(-k)); its
rate, flight duration and source-count factors cancel. Interpolation
therefore gives beta^(-d(2+sigma)theta), with summability precisely when
theta<1/d. The default theta=1/(2d) gives the exponent (2+sigma)/2.

Deleting compensated small marks on the retained filtration is a valid
martingale construction and preserves X'=V for the correspondingly
integrated position. Its L2 path error has order beta^(2-sigma).
The retained coefficient is evaluated on the old history, which is
allowed by the theorem. The examples of deteriorating exponents are
logical examples for the displayed estimate, not actual concentration
counterexamples. No lower bound on a true occupation norm is claimed.

## VCR: fine jump counts can encode a macroscopic event time

Source: `regularization_variable_inner_clock_revelation.md`, Git blob
`41ee570b761241e282fbfc22b36fdb0ee93a9911`.

The switching intensity 1+1_{t>tau} has a predictable version. For each
finite annulus, its compensated count is an actual square-integrable
martingale, with terminal variance at most 2Q_r. Doob gives 8/Q_r for
the squared normalized maximum. Choosing Q_r=n^4 makes the deviation
probabilities summable. Borel--Cantelli recovers the integrated intensity
uniformly in time, and rational-time reconstruction recovers tau whenever
it occurs before the endpoint. Thus the initially enlarged outer first
clock is indeed atomic, despite its former constant rate.

The inner martingale's second moment and kinetic displacement both
tend to zero like c^(2-sigma). This does not erase the path information
in its infinitely many small counts. The example violates AIC's fixed
compensator in the full filtration; it makes no statement that the
current spatial observation can recover the count statistic, and no
occupation or target counterexample follows.

## AIC and UDR source reconciliation

I read AIC (`2d72acc538d218f142cfab5edcd422703982bc2b`) and UDR
(`c39de81d9b53d3a623c93ee5c31221a9ac37a8d3`) in full, in addition to
their separate written audits. AIC uses joint deterministic-compensator
drivers, enlarged-filtration Campbell, a deterministic source-rate upper
bound, and only then independence of the future inner increments from
the unconditional source. It never applies BMK conditionally on a frozen
inner history. UDR's covariance-only overlap floor is obtained from a
compact CLOSED class of actual local diffusions. Its onset scale can
still depend on every finite-clock parameter. The two iterated limits
in its fidelity criterion cannot be replaced by a profile-dependent
diagonal cutoff.
