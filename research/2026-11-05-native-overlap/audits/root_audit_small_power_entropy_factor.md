# Audit of the small-power and Shannon normalization ledger

Date: 2026-11-05. Reviewer: `/root`.

CANDIDATE_VERSION: `notes/krylov_jump_small_power_entropy_factor_ledger.md`,
Git blob `833166041517a299f3d810c43cb90c184d5ee06b` (KSE).

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Separate-agent written reconstruction
after a root-requested endpoint-factor check. The reviewer read the
complete candidate and the exact HPR, PEA, OCL and FHD displayed
interfaces used for the factor count. KCR and UCD were separately
audited in this window. This is not formal verification or a new
unrestricted covariance rectangle.

SCOPE_CHECKED_AND_NOT_CHECKED: The count of small powers, the geometric
sum, the p=1 Gaussian posterior calculation, the concentration example,
and the stated sufficient mass-plus-O(p-1) estimate. The historical
proper-class rectangle is used only to check its recorded factors.
No statement is made that a different direct Shannon argument fails.

VERDICT: **NO_GAP_FOUND** in this bookkeeping and functional calibration.

## Reconstruction

Writing `delta=p-1`, HPR's physical power differentiation has factor
`p delta`. Completing the square in its posterior heat potential
leaves coercivity `2(2-p)/p`, whose limit is two. The combined physical
comparison therefore has one, not two, small delta factors. PEA's
finite-jump inequality likewise has an adverse term proportional to
delta and uniformly positive posterior coercivity. These statements
retain their local-diffusion and bounded-factorization hypotheses.

For KCR/UCD the age-weight sum is exactly

    (H/2)^{delta/(p sigma)} /
                          (1-2^{-delta/(p sigma)}).

At fixed positive H, multiplication by delta tends to
`sigma/log(2)`. The short-age density integrability denominators and
the interpolation/cone constants remain bounded on a sufficiently
small fixed interval of powers above one. Consequently a variable
power with `delta log(1/r)` bounded can bound the UNNORMALIZED power
debit at order one. This is not an entropy estimate.

The normalized power difference divides that physical comparison
by the very same delta. Subtracting conserved masses does not affect
the coefficient potential: at p=1 it is `int Q^2/P`, which varies
under common observation when the latent coefficient is not constant.
OCL's old-coefficient endpoint is also proportional to delta before
normalization and retains its covariance faces; dividing the complete
balance removes that endpoint factor rather than creating another one.

For the Gaussian example, conditioning `Z` on `Z+sqrt(2 theta)N`
gives conditional mean `Y/(1+2 theta)` and variance
`2 theta/(1+2 theta)`. The squared conditional cosine has expectation

    exp(-kappa^2) cosh(kappa^2/(1+2 theta)).

The cross term has the unchanged unconditional cosine mean
`exp(-kappa^2/2)`. This gives exactly KSE5, with strictly positive
loss when theta increases. It rules out treating the critical
potential as a conserved constant in this generic observation example.

Finally, `f_r=r^{-D} 1_[0,r^D]` has mass one, power
`r^{-D delta}` and entropy `D log(1/r)`. The two displayed varying
delta choices therefore supply bounded, or even mass-convergent,
power integrals while all mass concentrates on vanishing sets.
Conversely, `x log x <=(x^{1+delta}-x)/delta` proves that a uniform
mass-plus-`C delta` bound controls entropy on a finite reference space.
Neither this density example nor the Gaussian label example is
asserted to be an actual native OEG law.

SOURCE_AND_HYPOTHESIS_CHECKS: HPR
`21d444640e21f14562faea66169944a3793e6160`, HPR5--15; PEA
`6b070a27abe74cc07f319026ce1036ddfd7f0b54`, PEA2--5; OCL
`8001060d2abef3b0f6d9862c37370e3d6d745613`, OCL1--4; FHD
`ec46a9ed0df4367cf12839b3b3e9e1679e5eed1c`, FHD1--4. No theorem
from these proper classes is applied to an unrestricted jump law.

ISSUES: No material gap found. Direct payment of the critical
covariance loss or a normalized entropy estimate remains open.
