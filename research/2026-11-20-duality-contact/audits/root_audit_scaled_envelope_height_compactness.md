# Independent audit of EHT35

20 November 2026. Reviewer: `/root`. Exact source reviewed:
`notes/original_scaled_envelope_height_compactness.md`, Git blob
`503304cdeba4d06b37e77bf1321ab7586672034a`. Inputs checked against the
complete ECR35, DCP35, RCH35, NIC35 and literal native height conventions.
**No substantive gap found in the stated auxiliary scope.** This written
review is not formal verification or a proof of the unrestricted target.

The normalized convexity argument gives a local phase Lipschitz bound only
after the pointwise `H/epsilon` bound has been established. Its constants
depend on the fixed curvature parameter and compact geometry, as stated.
The two lower bounds on the full velocity second difference are valid:
`delta^2 H>=-w^T Q_vv w` follows from convexity, and `delta^2 H>=-2H`
uses the GLOBAL nonnegativity of H. Integrating their minimum gives the
full-tail negative generator bound with powers summing to epsilon. The
positive generator part has the favorable sign in the lower material
inequality. Thus the one-sided time bound has the claimed direction.

The phase-continuity extension of the a.e. time-line inequality is valid.
The finite-net argument gives the displayed time-translation exponent
`1/(2d+1)`. Helly selection on a countable phase grid and the phase Lipschitz
bound then give strong `L1_time C_phase` convergence on each compact. This
is stronger than ordinary Lebesgue spacetime convergence and is exactly
what is needed to test changing carriers with bounded mass per time.

The lower-semicontinuous representative is the LEFT time trace in ECR's
forward convention, because `h+Ct` is nondecreasing. The joint liminf
claim follows by first choosing a fixed good time strictly to its left,
then passing the sequence limit, then approaching the target time. The
original calendar direction reverses the chosen trace. E14 follows from
this joint liminf property and compactness by continuous minorants; it
does not automatically approximate a chosen stopping time.

The monotonicity in c requires the COMMON obstacle/majorant explicitly
assumed in Section 6. It follows from the barycentric formula without
changing the original receiving field. The inequality
`h_n^c<=(1-f_n)/epsilon_n<=F_n/2` holds on original sources and passes to
the original limiting carrier by E13. Only then is monotone convergence
in c used. A c-dependent reference bound cannot replace this own-law
height bound.

In the finite-height segregation argument, the height and displacement
discarded masses are each at most one quarter at the chosen constants.
The selected contacts are genuine, at the same physical time. Keeping c
fixed before the native exponent tends to zero justifies the logarithmic
limit of the pair barrier. Choosing c afterwards makes the contact-pair
distance sufficiently small to contradict bounded heights. At an
exceptional time only this one finite c is needed; its left trace can be
approached by good times. No uniform-in-c time Lipschitz bound is invoked.

The surviving conclusion is a canonical pair of disjoint, extended-valued
finite-height regions with correct original-carrier traces. Neither a
density of that carrier nor communication between the two regions follows
from these estimates. In particular the contact or receiver law has not
been turned into an original kinetic path by this compactness argument.
