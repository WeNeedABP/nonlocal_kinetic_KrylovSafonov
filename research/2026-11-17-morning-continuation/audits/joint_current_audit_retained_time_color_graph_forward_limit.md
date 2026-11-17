# Independent audit of the retained-time color graph and common forward row

Date: 2026-11-17 UTC. Auditor: `/root/joint_current`.
Candidate: CWG27 version 2,
`notes/root_retained_time_color_graph_and_common_forward_limit.md`,
Git blob `365eddd66c37b4ff1eb362b1ef2024ded4e13b89`.

**Audit result: NO_GAP_FOUND in the written auxiliary compactness and
forward-equation reduction.** The absent communication theorem remains
absent. This audit is not formal verification and does not certify the
original Holder target.

The version-1 review requested one scope clarification: positive total
birth mass alone does not imply two positive limiting color masses.
Version 2 now separates the abstract graph theorem from its nontrivial
two-color use and explicitly retains both per-color lower bounds in
the native window. The earlier version is preserved separately.

## 1. Hypotheses, actual records, and time compactness

The cohort is an ordinary conservative family on one fixed physical
interval J. All original births have already occurred. A continuous
birth window is explicitly mixed with its actual positive birth measure
BEFORE the observation, and the total mass is normalized once. The
current observation reveals physical time and noisy projected position;
it does not reveal an uncontrolled continuous S fiber.

For fixed positive Student width, the actual identity X'=V and uniform
first velocity moment give the claimed time Lipschitz bound for each
colored output density. The bit is immutable, so it remains the same
factor when comparing two physical times. Kernel derivative bounds give
output equicontinuity. Uniform spatial tightness and the independent
noise give uniform output-tail tightness, hence local Arzela--Ascoli
convergence upgrades to strong global L1 on J times output space.
The same bounds are uniform over each compact positive width interval.

I checked the full phase-extraction assertion separately. A compact smooth
phase test has bounded transport contribution. Its paired natural jump
integrand is O(|w|^2) at small marks, using bounded logarithmic first and
second derivatives of g and the test's first and second derivatives.
This bound is uniform in the prelimit row and the phase point. At large
velocity outside the test support, receiving velocities in that support
give the cancellation of g(V)^(-1) against the stable mark tail; the
remaining integral is uniformly bounded. The bounded-velocity tail is
integrable as well. Thus the claimed global generator bound holds.

The weak forward equations consequently give uniform time continuity
against a countable compact smooth test family. Together with uniform
phase tightness this produces narrowly convergent colored phase laws
with physical time retained, and no loss of mass. Their projected
Student convolutions are exactly the density limits above. No process
identification after projection is used.

## 2. The full width budget and graph conclusion

The pointwise function F(a,b)=ab/(a+b), extended by zero at the origin,
has both nonnegative partial derivatives bounded by one. Therefore its
integrated value is continuous under the strong L1 convergence of the
two output densities. The fixed finite z-band limits of CWG5 pass, and
nonnegative monotone convergence then retains the entire infinite
logarithmic-width integral.

The zero-noise Brier risk here is the risk conditional on BOTH current
physical time and projected position. For each width, conditional Jensen
at that same time gives the noisy-risk lower bound by this raw risk.
This argument uses no endpoint regularity and no density of the physical
law. A positive integrated raw risk would contradict the finite integral
over an infinite z interval. It is therefore zero.

The Radon--Nikodym color posterior of the limiting projected spacetime
measure is consequently binary almost everywhere. A Borel version gives
the claimed graph theta(t,PX). The graph is an occupation-measure
statement, not an all-time pointwise property and not a spatial density
claim. The proof correctly allows mutually singular dense color supports.

## 3. Colored row fluxes and full receiving tails

On compact phase/time sets and compact mark annuli, the fluxes q_n times
the actual colored occupation/mark product measures have uniform finite
mass and uniform upper/lower domination. Weak limits preserve those
measure inequalities. Their Radon--Nikodym densities q_i therefore have
the same structural bounds relative to each OWN limiting colored
occupation. Reflection invariance in w passes to the flux measures,
so even Borel versions of q_i can be chosen. They are correctly kept
separate at this stage.

For passage of the forward equation, pair +/-w before removing small
marks. The uniform O(|w|^2) bound yields the exact O(r^(2-sigma)) debit.
For large marks, first restrict to bounded V; there the ground factor
g(V+w) gives a uniform integrable tail. The complement in V is paid by
the global test-generator bound and uniform phase tightness. This order
restores every receiving mark without assigning an unproved global tail
bound to an individual conditional row. The time-continuous extraction
also passes the endpoint test values.

The graph supports of the two colored occupations are disjoint in the
current projected position/time variables. Selecting q_0 or q_1 on
these Borel sets therefore gives ONE measurable full-dimensional q,
with the same evenness and ellipticity, which agrees with each colored
row on the exact occupation where its forward equation is used. No
pre-graph equality of different posterior row limits is required.
Null-set extensions can be chosen even and inside [lambda,Lambda].

Finally the fixed eta reset minorant follows algebraically from the
same positive lower bound on q and the fixed natural ground profile.
It is a component of the resulting full generator. This passage does
not claim convergence of marked path laws, existence of a particular
Markov selection, or uniqueness for the limiting Borel martingale
problem. The candidate explicitly confines itself to the forward
equation, which is the justified conclusion.

## 4. Native mixture and limit order

I read CND27 version 2 in full and checked the exact PFF/NLA use points.
The decoder theta_alpha(t,PX) is COMMON across the original birth
records. Applying its classifier directly under their declared mixture
preserves the nonnegative integrated error and the sharp modulus. This
does yield the all-z budget for the mixture; it does not rely on the
incorrect inequality comparing mixture Bayes risk to the average of
fiber Bayes risks.

The chosen fixed birth window must lie in the FPC7/NLA strip where both
colors have structural lower mass. Version 2 now states this explicitly.
Restriction of nonnegative native errors precedes the single structural
normalization. The original small spatial tail and full natural velocity
moments give the stated tightness. All births precede J, so no unlisted
moving-source term occurs in its time continuity estimates.

The fixed-D, fixed-alpha classical/true-exit passage precedes the
vanishing-defect extraction. Choosing the remaining classical errors
smaller than alpha^2 is sufficient for the displayed PFF width range
M_alpha<=c/alpha. Finite width bands are passed first, then the band
length increases. Continuous revealed S fibers and future-dependent
weights are explicitly excluded unless their separate compactness is
proved. These restrictions are necessary and correctly retained.

## 5. Exact remaining obligation

The result reduces the native configuration, under its stated interface,
to two positive-mass spatially segregated colored forward solutions of
one full natural generator with increment-even original multiplier and
an actual reset component. Excluding that configuration is a separate
theorem. Neither reachability of open sets, positive-noise covariance,
nor ordinary phase weak convergence supplies it. No such inference is
contained in this audited candidate.

Provenance checked: CWG27 v2 at the exact hash above; PFF26 v1
`de00abb3341dcbd4479ec8f2f1173e73bf87e4e5`; CND27 v2
`929f7ebcc6d3a08ad7717d2ee37833c478fc3635`; BAM27 v1
`411ff2a60d1f636cd59959d7b51bb281222bd43a`; NML v2
`4e3c82f3e99140dcb5623cce6f500514d923e758`; NLA v2
`a0b78dd9cf86ae5c47327a3028c7754b878fd8e9`; FPC
`df7c59b45683c4dee3b570780eceb1469e283adc`. The native antecedents
remain explicit load-bearing inputs; the new compactness, width, and
colored-flux arguments were reconstructed independently above.

Fixed project window: 2026-11-17 08:04:46--18:04:46 UTC.
