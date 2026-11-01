# Audit of the actual pair crossing trace

Date: 2026-11-01. Auditor: `/root/direct_route`.
Source: `carrier_packing_actual_pair_crossing_trace.md`, blob
`3463705e49d653eba0b25f20d79f5cef673aab17`.
Outcome: **PASS for PCT1--5 at their stated scope.** Uniform bounded
mass of the pair trace is proved; domination by one-particle source
occupation is correctly left open.

A bounded smooth strictly increasing psi_B equal to the identity on
[-B,B] exists by integrating a positive smooth integrable derivative
equal to one there. Its generator drift is uniformly bounded by the
symmetric second-difference estimate on small marks and its bounded
oscillation on large marks. Its transformed jump quadratic variation
has finite expected rate by the same stable split. Thus the bounded
transformed difference Y has the asserted square-integrable
martingale and bounded-variation decomposition, without a moment
of the original velocities.

For the buy-low/sell-high upcrossing strategy, every completed cycle
gains at least c. An unfinished holding has loss at worst M_B because
the purchase value was nonpositive and Y remains above -M_B. The
martingale gain has zero expectation after finite-crossing stopping,
and the drift gain is bounded by total variation. Monotone passage
therefore proves the displayed O(1/c) expected upcrossing bound.

Each positive-derivative interior crossing of a spatial level has
values below that level just before it and above just after it.
Between two such crossings there must be a net decrease, hence a
time with W<0. Strict monotonicity of psi_B makes Y<0 at that time;
at each counted bounded-velocity crossing Y=W>c. This constructs an
upcrossing between successive counted events and proves N_z(c)<=
1+U_c(Y). Endpoints and nondifferentiability times do not affect the
almost-everywhere-level area formula.

The area formula divides the original W_+^p time weight by |D'|,
leaving W_+^(p-1) at positive crossings. The dyadic intervals
(B2^(-n),2B2^(-n)] cover all positive relative speeds at most 2B.
Their expected contributions sum as c_n^(p-1)+C c_n^(p-2), which
converges for p>2. The resulting bound is uniform in the spatial
level and gives PCT1 after integrating over its interval.

The source is right to distinguish the finite weak limit in time
from an L1 time density or a source-occupation-continuous trace.
Inserting an arbitrary Borel source indicator only decreases the
bound; it supplies no smallness in its ordinary occupation mass.
No representative at a random crossing has been substituted for a
dt-almost-everywhere representative in this audit.
