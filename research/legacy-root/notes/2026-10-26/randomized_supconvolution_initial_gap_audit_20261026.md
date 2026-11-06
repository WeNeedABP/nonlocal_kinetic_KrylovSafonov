# Independent check of the randomized sup-convolution interface

Date: 2026-10-26. Reviewer: `/root/flatness_all_dimensions`.

CANDIDATE_VERSION: `randomized_supconvolution_initial_gap_20261026.md`,
frozen Git blob `cfb12a91501c5d59f4fb829db85651df94a35c53`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Separate actual LLM worker with
inherited parent context. The entire candidate was read. RSG1--2 were
independently reconstructed; the complete KJS source had already been
read in the reviewer's contact-envelope investigation, and ONC's
displayed low-gap optional interface was checked directly. This is
not formal verification or a fresh-context expert review.

SCOPE_CHECKED_AND_NOT_CHECKED: The snapshot randomized-envelope
diagnostic, the backward-generator sign, and the degenerate shear's
pure-velocity curvature claim. No complete ONC proof, no actual
small-source counterexample, and no impossibility theorem for a
solution-specific regularization is reviewed here.

VERDICT: NO_GAP_FOUND in the stated RSG1--2 scope.

The separated bump supports make the source kernel uniformly bounded
there, so Gamma_K(g_n)(0)<=C integral g_n^2. Disjoint bump widths with
total length tending to zero therefore give the stated small source
value, full receiving mean, and actual source energy. At every center
in J a unit bump lies within the chosen mesh distance, giving
S_a g_n(c)>=1-Ca/n^2 uniformly in the center. For every fixed law
with finite a almost surely, bounded convergence proves the limit.
The version with prescribed thresholds A_n follows by choosing the
mesh first and then the widths; it also covers centers selected after
the function is known. That statement requires its displayed curvature
threshold hypothesis and does not cover an unconstrained adaptive
penalty based on the full function.

Semiconvexity follows from S_a g(c)+a c^2 being a supremum of affine
functions of c. Thus delta_w^2 S_a g>=-2a|w|^2. If a symmetric small
residual is deleted, A_deleted=A_full-L_residual, and this LOWER
second-difference bound is exactly what controls A_deleted from above
by A_full+C a epsilon^(2-sigma).

For the backward physical test the generator is A=L-T. KJS2.3 gives
T G<=L_pulled G+h at its stated genuine contact, so rearrangement
gives A_pulled G>=-h. This is a LOWER drift bound. A nonnegative
low-gap optional estimate requires an UPPER drift bound instead.
There is no sign conversion from the absolute bound on h that
would supply the missing inequality. Inf-convolution has the opposite
PDE direction but only the opposite curvature control. Thus both
conditions cannot be silently imported from the respective one-sided
regularizations.

Finally, for g(t,y,w)=h(y-(t-t0)w), substitution into the degenerate
sheared supremum gives exactly h(x-(t-t0)v), attained at w=v. At a
fixed nonzero time offset its pure velocity curvature is
(t-t0)^2 h'', with no bound determined by the velocity penalty.
The saved full KJS construction gains pure-velocity semiconvexity
from its additional spatial penalty, which moves the physical input
position. The distinction is exact.

The source explicitly restricts the bump construction to a snapshot.
Making it stationary would generally require a large PDE source near
the receiving peaks. The review does not upgrade it to a target
counterexample or exclude an integrated actual-PDE contact estimate.
