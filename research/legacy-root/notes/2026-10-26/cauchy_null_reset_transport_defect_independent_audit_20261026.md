# Independent audit of the instantaneous Cauchy-null transport defect

Date: 2026-10-26. Reviewer: `/root/quantitative_coupling`.
Complete source reviewed: `cauchy_null_reset_transport_defect_20261026.md`,
frozen `73eadb520069248979c5b0efea6e7bcf2d981e66`.
Verdict: **NO_GAP_FOUND in CND1--3's conditional identity.**

The reviewer did not propose or write this product-reset calculation.
SWO and RCC, which fix its backward transport and primitive conventions,
were read completely in the preceding work.

CND1 is explicitly conditional on the stated probability density; no
existence claim about that Cauchy-null density is used. On a fixed
neighborhood of the compact receiving interval, its C1 bound makes the
removed principal-value integral O(epsilon): subtract p(u), whose
integral against the odd cutoff kernel is zero, and bound the remaining
difference by C|v-u|. The removed mass is also O(epsilon). The exact
first-moment identity follows from v=u+(v-u), giving
1-b_epsilon+u K_epsilon with the displayed signs. Cancellation of the
receiving collision term is therefore valid for each fixed admitted
classical field, without uniformity in an uncontrolled collision norm.

For backward trajectories X'=-V, the spatial conservation law is
partial_r mu=partial_x j. Preparing nu=mu p differentiates to
p partial_x j, whereas its own backward transport is partial_x(v mu p).
Their difference is exactly partial_x[p(j-v mu)]. Pairing this
distribution with F_epsilon changes the sign on its x derivative.
The elementary primitive derivative is partial_x A_Delta g=D_Delta g,
including negative oriented Delta. Thus the v-current part gives
(1-b_epsilon+u K_epsilon)mu and the original current gives -K_epsilon j,
as claimed.

The uniform O(epsilon) bounds, bounded receiving support, and finite
total variations of mu and j justify the principal-value limit directly
against bounded D_Delta g. The resulting sign is positive and its
integrand is exactly the unweighted same-clock spatial action. Compact
test cutoffs and retained exit sources need their ordinary additional
distributional terms; the candidate explicitly keeps this qualification.
The displayed D is the transport component of the preparation defect,
not an assertion that the prepared family solves the full kinetic
collision equation.

Consequently instantaneous velocity-product cancellation cannot delete
the desired action: its transport mismatch restores that action at
leading order. The source correctly leaves positive-age controlled
reset mechanisms and actual-time estimates open, and claims neither
a target counterexample nor a universal obstruction to those methods.
No repair requested.
