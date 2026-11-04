# Independent audit of sharp confinement and logarithmic separation

Date: 2026-11-04. Reviewer: /root.
Candidate: `core_sharp_confinement_logarithmic_separation.md`, Git blob
`a2c9f6ebbe18ccb00371ececc97d555bc5a2a7ac`.
Verdict: **NO_GAP_FOUND within SCL1--7's stated scope.**

The velocity increment in the scaled transport coordinates is a scalar
multiple of an isometric embedding. Its size is at most C L^(-1/sigma),
so stable scaling gives the uniform generator bound C/L. Transport
annihilates the barrier exactly. The conversion of the native gauge
to C L^(1/sigma) R is valid in both its x and v components. The
inequality A_H R^alpha <= A_H+C R^beta uses alpha A_H bounded;
without that hypothesis the barrier coefficient would depend on H.

The confinement coefficient can therefore be K alpha with structural
K. At fixed alpha,H, the original global polynomial exterior is
eventually dominated by this barrier on the slow native diagonal.
The preliminary active compact may depend on alpha; it is used only
to justify the maximum-envelope inequality. Integrating its lower
derivative bound from the original two anchors gives M_i>=m_i-C alpha,
which then confines the active set by Psi_H<=C(1+log L), independently
of alpha and n. This avoids circularly assuming the improved compact.

At each active global maximum all centered differences are nonpositive.
Even pairing turns the negative generator into the stable receiving
deficit, with the factor shown in SCL7. The finite-annulus Pucci passage
and maximum-gap exterior bound retain the essential-source and Borel
tail conventions. The terminal upper range and initial anchor bound
give the O(alpha A_H) integrated budget for the SUPREMUM of all active
receiving deficits, as in the strengthened NED proof.

SCL14 correctly retains the cost of prescribing a center neighborhood:
the stable weight on B_delta(c) is bounded below by C R_c^(-d-sigma),
and division by its volume contributes delta^(-d). The compensated
linear term has size O(alpha), so it causes no hidden singular-mark
loss. A small local approximation error transfers this finite-ball
average to the native field. No fixed individual center is declared
pure without selecting it by this average.

NET applies with A=C alpha(A_H+E_*) and B=A H^(-2/sigma). Its selected
Euler limits have the displayed speed and curvature bounds; the fixed
essential-tail radius also covers sqrt(D/B). In the common receiver
ball, even pairing bounds the mean deficit by C D+C R^sigma N.
Only negative curvature is needed for this upper bound, since the
positive part helps. Averaging a ball at the scale of the winning
velocities correctly removes an avoidable R^d factor.

For identical receiver velocities, the sharp native spatial modulus
has gauge |X_1-X_0|^(1/(1+sigma)). The lower maximum bounds and positive
barriers give SCL22 with the stated sign. Dividing SCL23 by alpha and
using Fatou is valid after the locally sharp excess is made o(alpha).
At a zero limiting separation the lower limit really is infinity:
(1-exp(-alpha a))/(alpha) is bounded below by a fixed multiple of
min(a,alpha^(-1)), and a tends to infinity. Uniform path compactness
is supplied by NET for fixed H and fixed center neighborhoods.

Thus the logarithmic integral and its small-separation level-set bound
are justified. The result excludes positive-time coincidence, but a
transversal collision has finite logarithmic integral. Varying H or
the centers retains every factor in SCL24. No meeting theorem, lower
common occupation component, or original-law core transfer has been
proved by this calculation.
