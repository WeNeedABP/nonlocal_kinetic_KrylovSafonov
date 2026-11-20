# Independent audit: conditional log-action and inverse-likelihood overlap

Date: 19 November 2026 UTC. Reviewer: `/root/kinetic_mollification`.

CANDIDATE_VERSION: `../notes/duality_conditional_log_action_inverse_overlap.md`,
Git blob `a4622146b1d5ee453cf5344b82a9c39ba67feadc`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: read the complete candidate, reconstructed
its scalar log-dissipation inequality, actual inverse-likelihood drift,
conditional change of measure, repeated level-hitting estimate, tail
summation and endpoint transfer. The previously audited RS source
`5769a666ea8dd0ae5c56fc226b76b6c9ae0417be` supplies actual preterminal
equivalence and bounded likelihood jump ratios. No general BMO theorem
or unproved inverse-linear exponent has been used.

SCOPE_CHECKED_AND_NOT_CHECKED: L1--L16 under their explicit global
positive-source or correctly augmented stopped-source premises. This
audit does not establish native parameter compatibility, a terminal
density, or an overlap between different post-observation feedback rows.

VERDICT: **NO_GAP_FOUND in the stated scope.** Mathematical review, not
formal verification.

## 1. Conditional action is genuinely under the actual law

For `D=rho_++rho_--2>-2`, convexity of `r-1-log r` gives the displayed
lower bound `D-2log(1+D/2)`. This is comparable below to D^2 on
`|D|<=1` and has a positive lower bound on the two remaining regions.
The relative selector then gives L4. The evenness of the actual row,
not source--receiver symmetry, identifies the two receiving terms
when integrating.

The exact log chain rule has the NEGATIVE nonnegative remainder L3.
Bounded positive V on a fixed preterminal interval permits conditional
Dynkin from every stopping restart. Thus L6 is a uniform conditional
future bound, which is stronger than an entrance expectation. The
nonnegative dissipation permits the stated annular/Fatou passage.

## 2. The inverse likelihood and its logarithm

With `R=dP/dQ`, its jump factor is `r=b/q`. Under Q the logarithm's
compensator is `log r-(r-1)`, which proves the sign in L7. Bounded
positive r makes the logarithmic martingale square integrable under
the conditional square-action bound. Therefore its conditional mean
is zero and L8 follows with the correct path measure.

The two identities L9 hold at arbitrary bounded stopping times because
R is a strictly positive TRUE Q-martingale and because the compensated
log integral is integrable. The candidate explicitly uses RS's finite
deterministic preterminal action only to justify this equivalence; it
does not insert that coarser bound into the improved constants.

## 3. Conditional reverse Holder is proved without a hidden measure swap

Put `X=R_(t*)/R_tau`. From `E_Q X=1` and `E_Q log X>=-K0`, the bound
`log_+ X<=X` yields `E_Q log_- X<=K0+1`. Consequently the conditional
probability of `X<c0`, with `c0=exp[-2(K0+1)]`, is at most one half.
Conditional Doob gives probability at most one quarter for a future
fourfold rise of R/R_tau. Their complementary intersection has Q-mass
at least one quarter and terminal likelihood at least c0. Conditional
Bayes therefore gives P-mass at least c0/4 for no future rise. This is
exactly L12, on the same sigma field and with the same terminal density.

Every level time is a stopping time for both equivalent laws. Applying
L12 at successive times gives the geometric tail under P in L13.
A first passage can overshoot its target only by a jump, whose factor
is at most J; a continuous crossing hits its target exactly. Thus the
upper bounds B^n at the nth hit and `4B^N` for the running maximum are
valid even with infinitely many compensated small jumps. On a compact
interval a positive cadlag likelihood is bounded above, so infinitely
many fourfold rises cannot occur on one path.

For `q0=1-eta` and `s=q0^(-1/2)`, the tail sum is

    E_P s^N <=1+(s-1)q0/(1-s q0)
             =eta/(1-sqrt(q0))=1+sqrt(q0)<=2.

This checks the improved constant `C_R=2*4^delta`. The last conditional
Bayes identity converts `E_P X^delta` into `E_Q X^(1+delta)`, exactly
as required. The exponent is exponentially small in K0; no assertion
of order 1/K0 is present.

## 4. Endpoint inversion and literal common continuation

Conditional expectation of R under the actual law given its endpoint
is the endpoint density `dP_end/dQ_end=1/r_i`. Convex Jensen therefore
proves L14 with the exponent 1+delta, and changing endpoint measure
gives the displayed inverse-delta moment under P_end.

If both reference endpoint laws dominate `beta0 nu0`, Markov's
inequality removes at most one quarter of nu0 for each small-density
set. On their common complement both actual laws dominate the same
measure `beta0 r0 nu0`; its mass is at least `beta0 r0/2`. This proves
L16 with the exact power and factor. The two endpoint densities need
not have any pointwise lower bound on the removed sets.

A common component propagates through a SAME actual transition kernel.
It does not propagate through different own-envelope rows. If source
stopping were used, the alive flag would be part of the endpoint to
which the lower comparison must apply; the candidate explicitly retains
that obligation. The separate fixed-height guard candidate can supply
a global source, but is not presumed by this abstract audit.

ISSUES: no material issue found. The result is a genuine inverse
comparison from conditional actual log action, with honest and possibly
very poor constants. The remaining source/common-mass inequality is
still quantitative and separate.
