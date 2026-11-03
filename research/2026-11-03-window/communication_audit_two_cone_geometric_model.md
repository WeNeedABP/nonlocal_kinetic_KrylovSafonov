# Audit: repeated diffuse two-cone births with singular descendants

Date: 2026-11-03. Auditor: /root/communication.
Verdict: NO_GAP_FOUND in the explicitly nonmartingale, predictable-routing
scope. The construction is not an original stable-row law.

Audited in full:
pairing_two_cone_fertility_geometric_countermodel.md,
955105c3edf959b24dbea591bf27056f69a9e8e4.

## ATF1. Rational routes and their exact scope

The rational time intervals give
2^(-n)/8<t_n-t_(n+1)<2^(-n)/2. With the displayed position errors,
the secant velocity bound is at most
(10/1024) epsilon 2^(-n), below the stated epsilon 2^(-n)/64.
The velocities tend to the prescribed POSTvelocity as t decreases
to the birth; the infinite routing vertices accumulate only there.
Their total variation is summable. The position is continuous and
has the exact integral-of-velocity relation. The local errors are
O(epsilon u) in velocity and O(epsilon u^2) in position.

Every positive-age route segment has rational slope and rational
intercept. This does not require its limiting birth position or
POSTvelocity to be rational. The countable rational choices are Borel.

For the optional unbiased position rounding, the expectation of
each p_n is the ballistic target. Linearity therefore gives the two
displayed birth-conditioned means. All the rounding coins being
available at birth would make later corrections predictable and
generally noncentered after that enlarged history is known. The note
explicitly distinguishes these means from a martingale property at
every later history; no martingale inference has been used.

## ATF2. The genuine clock and the spatial graph

The independent marked Poisson process retains compensator
lambda dt Gamma(dw) after adding the routing construction. The
routes only inspect the current birth data and independent routing
coins; they do not expose a future Poisson event. A future source
almost surely avoids the countable route vertices already determined.
The genuine source remains active after all previous births.

The base-16 two-digit Cantor law has the stated r^(1/4) interval
bound. Its difference set is null because its n-th digit approximants
need at most 3^n intervals of length C16^(-n). Independent addition
of that Cantor variable consequently preserves the Frostman bound
at EVERY deterministic time, regardless of the routing law.

For two unequal rational slopes, overlap of their translated Cantor
carriers forces t into one affine inverse image of C-C. The countable
union of these inverse images is null. Outside it, all eligible
carriers assign the same velocity even if same-slope intercepts
overlap. The stated Borel whole occupation graph follows. At source
POSTinstants and other exceptional times it is deliberately not
asserted.

## ATF3. Both actual currents and all faces

The same predictable incoming selection and the reflected mark law
give identical positive/negative birth measures, including retained
PREhistory and absolute mark. Stopping at the next source, fixed age
or buffer face retains original continuations. Routing remains in
the required velocity cones. The next source changes velocity by
at least two and therefore exits a fixed sufficiently small
neighborhood of the original POSTvelocity.

The usual AC path chain rule gives exactly
div J_+ = beta_+ - epsilon_+ and
div J_- = beta_- - epsilon_-.
Finite source counts and bounded stopped speeds pay current mass
and endpoint mass. No reversed-arm martingale statement is needed.

Domination of both time occupations by the common ordinary base
law is valid even without a bounded density: a base-null set has
zero path occupation almost surely, and each path is weighted by
only finitely many active source intervals. The ordinary graph
and separated velocities then give mutual singularity of the two
descendant occupations. Neither exit measure is removed.

## ATF4. Mathematical limitation retained

This is a correct countermodel to an implication using only the
listed cone, birth, graph, domination and normal-current geometry.
It has a genuine repeated diffuse even source, so it goes beyond
the one-way OWC calibration on that point. Its routing jumps are
predictable and not centered after the actual intermediate history;
they have no original absolutely continuous stable jump
characteristics or stable lower floor.

Those failures matter. The result is not a counterexample to a
same-field communication theorem which uses the original velocity
martingale at every history and its full stable compensator.

A separate possible strengthening via forward unbiased position
rounding is being investigated. It is not needed for this audit
and is not silently substituted for the frozen TFC construction.
