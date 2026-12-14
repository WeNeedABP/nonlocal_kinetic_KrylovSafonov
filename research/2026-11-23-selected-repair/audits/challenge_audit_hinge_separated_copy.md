# Independent audit of HFC37: spatially separated hinge copy

Date: 23 November 2026. Auditor: `/root/proof_frontier`.
Candidate: `../notes/potential_joint_hinge_spatially_separated_copy.md`,
revised Git blob `d427ef2614fced6e9ac152cb292b7127efea15b5`.
Verdict: **NO_GAP_FOUND in the revised adaptive quotient, full-mark
far-copy bound and finite-copy identity**. Nearby-source copy and
the complete physical comparison remain open.

I read the full first frozen source
`8c4b375186a4752771707fde354e5cbf10338705`, independently checked its
calculations, and requested correction of the final paragraph's
restricted-marginal wording. I then read the revised paragraph and
verified both hashes. The old text is preserved byte for byte at
`../versions/potential_joint_hinge_spatially_separated_copy_8c4b3751.md`.
Sections 1--4 and their estimates were unchanged by the correction.

## Adaptive quotient with no inverse feature mass

For a fixed pair set E, use A=(A_0+A_1)/2 away from exact balance.
Along the interpolation of kernels, implicit differentiation of
the balanced first hinge masses gives |theta'|<=e/M. The threshold
derivatives exist almost everywhere; the positive auxiliary
feature masses make M positive. No uniform lower bound for M is
needed because it cancels in the quotient estimate.

Where the product of hinges contributes, their sum is the
decision-independent margin c_0+c_1 in (0,2]. Direct differentiation
therefore gives N_E<=2A^2, |partial_s N_E|<=2Ae,
|partial_s A|<=e/2, |partial_theta N_E|<=2AM, and
|partial_theta A|<=M/2. The quotient bounds are at most 3e and 3M.
Combining the two derivatives gives 6e; since P_0+P_1<=2 at each
source, integration yields the stated 12 times L1 kernel distance.
This proof works for arbitrary measurable fixed E and does not
divide by a lower bound for either filtered population.

## All variance marks and the physical position marginal

The actual boundary copy changes only the current physical
velocity covariance. Its physical position marginal is unchanged.
For the unnormalized USP kernel the weight is unchanged at this
boundary mark and k_b<=K_b. The one-slot far-pair marginal is bounded
by 4mu k_b, so Gaussian position tails give the same epsilon_N for
every variance mark. The elementary trial decision theta=0 bounds
the whole risk by one, justifying truncation of epsilon_N at one.

The adaptive L1 bound gives C min(b kappa^2,1). The positive copy
increment is thus bounded by min(epsilon_N,C s kappa^2), because
the capped variance b does not exceed its original mark s. Integrating
against the complete stable variance measure gives
C kappa^sigma epsilon_N^(1-sigma/2). This retains the small marks;
using only a far-pair probability without this minimum would leave
a divergent copy intensity.

With r_x^2<=h^(2+2/sigma)Q_N and kappa^sigma=h^(-1)g_N^(sigma/2),
split at Q_N=rho h^(-1-1/sigma). On its complement use the Gaussian
position exponent; on its tail use the exponential moment of Q_N
and a finite moment of g_N. This proves H13, including the factor
rho rather than rho^2 in the annealed exponent. Large ages are
covered by an enlarged constant. The stated fine-band restriction
for rho=exp(-C_L L) is necessary; no small whole-history debit follows.

## Literal adaptation and the corrected marginal statement

The finite-copy formula is the exact old-decision trial minus the
new optimum. Applying squared-hinge Bregman convexity at the new
decision and its Euler equation gives
D_b>=int mu k_b sum_i|P_i-P_i^b|^2. Its sign is favorable for
removed copy. This is the same copy already present in the exact
functional increment, so the warning against counting it twice is
correct.

The full HPE pair has exact marginals kP_i mu dy. Restriction to
E_near reduces them and yields only an inequality against the full
nonnegative source curvature. The first frozen final paragraph
called those restricted marginals exact; the revised text now states
the correct inequality explicitly. This correction preserves all
earlier estimates and does not supply the missing comparison of
nearby-source copy with the physical joint Bregman reserve.

No further correction is requested for the revised candidate.
