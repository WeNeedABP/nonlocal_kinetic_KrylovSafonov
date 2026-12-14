# Independent audit of the small-gray static obstruction

Date: 24 November 2026 UTC. Reviewer: /root.
CANDIDATE_VERSION:
notes/challenge_small_gray_patch_two_slot_obstruction.md
Git blob c17cb33cc55572bf46cd5b5d91807fcb00663e10.

REVIEW_MODE_AND_ACTUAL_PROVENANCE:
Independent-author written reconstruction in the root continuing context.
Not a fresh-context whole-target review or formal verification.

SCOPE_CHECKED_AND_NOT_CHECKED:
The static two-slot counterexample, the exact canonical source, all physical
receivers and stable tails, positive-gap spectators, parameter diagonal, and
the necessary scale of an instantaneous gray correction.
Not checked or claimed: realization by an original native zero-birth law,
the original classical PDE solution hypotheses, or a refutation of the target.

VERDICT: NO_GAP_FOUND.

MOST_FRAGILE_STEP_RECONSTRUCTED:
The separation step does not assume independent Gaussian sectors. For fixed
p,k,G,R the variational cross error is bounded uniformly in all source values
by sums of int P_b^(1-p)P_c^p. Each equal-covariance Gaussian cross affinity
has factor exp(-(1-p)|z_b-z_c|^2/2), hence decays as transverse separation
increases. Strict convexity of the finite source optimization identifies the
unique limiting source values. At an active receiving line, the source's own
positive atom provides the lower colored Gaussian. Direct completion of
squares gives the negative-power bound (8):
exp(-(1-p)|z_l-z_j|^2/2+(1-p)h L.(z_l-z_j)/p).
The physical coordinate differences stay bounded while transverse separations
diverge. The same bound with Gaussian derivative polynomials gives local C2
convergence. Inactive slots require only J, since their source and material
price vanish on those lines. Local C2 controls the stable singularity;
the globally bounded full Euler test and price control all tails. This is
uniform in the bounded row, without a continuity assumption on that row.

SOURCE_AND_HYPOTHESIS_CHECKS:
Read the complete MRS37 proof (blob
63f163affbac696f8a199e5fdafab0bc5359dc3a), QSE37 and QPW37.
Reconstructed the rare-source optimum s=1/(1+a_p), chi=k*a_p, and the
Fisher limit pV/G -> A_1^2 D_A/(1+D_A)^2. The raw current derivative
bound is weighted by rare mass 1/k, canceling its O(k) test amplitude.
Integrating min(h^2/p,|h|,1) gives exactly the three I_sigma orders.

For the good block, the shared physical Gaussian factor makes both ratios
independent of the physical coordinate. Its physical Fisher and plateau
current are zero, while the transverse two-color affinity gives a strictly
positive gap. Its true compact collar costs CkR^(-sigma), which is paid by
choosing R finite after p. The later transverse separation is also finite.

The parameter interval a<b<1-beta+a*beta is nonempty for a<1.
For sigma>1 the additional restriction a*beta>sigma-1 makes the rare
current negligible; this is compatible with a<1 because sigma<2.
The mass error ratio is p^(1-beta-b+a*beta), tending to zero.

ISSUES AND RETAINED LIMITS:
No material gap found within the stated static scope. The examples vary their
collars and transverse geometry with p. They are not declared to satisfy the
native classical-stage order or original temporal source/chain constraints.
The optional local computation agrees with SVH38's exact variance formula.

CONSEQUENCE:
A uniform proof of the old two-slot estimate cannot use only prior bounds,
two large cohort masses, a positive gap and vanishing gray mass. The
law-restricted QPW premise remains open. The required gray correction scale
is a necessary scale for this family, not a sufficient general estimate.
