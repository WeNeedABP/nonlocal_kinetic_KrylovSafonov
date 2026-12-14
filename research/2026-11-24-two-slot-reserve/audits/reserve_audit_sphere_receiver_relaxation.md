# Independent audit of the finite-mark sphere receiver relaxation

Date: 24 November 2026 UTC. Reviewer: `/root/two_slot_reserve`.

CANDIDATE_VERSION:
`research/2026-11-24-two-slot-reserve/notes/transfer_sphere_constrained_finite_receiver_relaxation.md`,
Git blob `686f4750a0178346e5fd32104fc5af9c8f5436e0`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE:
A separate collaborating agent read the whole frozen note and reconstructed
the finite-dimensional minimizations. The reviewer had independently
derived the spherical projection formula before reading this written
version; that prior shared derivation was not counted as an audit.
This is a written mathematical review, not formal verification.

SCOPE_CHECKED_AND_NOT_CHECKED:
Checked S1--S10 as finite-mark algebra for the actual QSE variables with
finite positive backprojections, and checked the declared native-energy
coefficient against GEL38 G14. This audit does not re-prove the complete
GEL actual-law construction, supply an unproved zero-slot limit, or infer
any Gaussian/stable coercivity or PDE regularity statement.

VERDICT: **NO_GAP_FOUND** in the stated finite-dimensional scope.

ISSUES:
None material in the displayed algebra. An identically vanished global
slot, if present in a later application, must use its actual QSL limiting
continuation; a finite B formula should not be assigned to an undefined
negative power by fiat. In the nonzero-slot class audited here all B are
finite and positive. The note correctly retains the distinction between
the relaxed norm minimizer and the true canonical constraint x<=u.

MOST_FRAGILE_STEP_RECONSTRUCTED:
With d=u-b, e=x-s, A=1+rho and r=b-s, direct expansion gives

    k|d-e|^2+rho k|d|^2
      =rho k|e|^2/A+kA|u-(b+e/A)|^2.

The target vector (rho b+r+x)/A is nonnegative, so projecting it
onto the nonnegative unit sphere has exactly the Euclidean radial
distance (|b+e/A|-1)^2, including its zero-vector case.

Including the tangent -2kr.(x-s), the unit-sphere expansion has
the u-independent constant k(2+|x|^2-|s|^2)+2rho k and the
u-dependent term -2k u.(x+r+rho b). Maximizing this scalar product
gives its norm, verifying S5 without an independent slot relaxation.

At zero mark, convexity of the fixed-output loss jointly in (u,x)
and stationarity at (b,s) show that the complete tangent-subtracted
quantity is nonnegative for every trial; the zero trial value is
therefore the actual infimum, not only an upper bound for it.

For S10 the first norm coefficient is 1+rho-delta>=rho>=1.
Given x, the perpendicular lower bounds u_j>=x_j all bind at the
maximizer: at u_perp=x_perp and u_i=sqrt(1-|x_perp|^2), the
corresponding KKT multiplier is
x_j[(1+rho-delta)/u_i-1]>=0. The declared constraint |x|<=1
ensures u_i>=x_i. Writing ell=1-u_i then gives
|u-b-(x-s)|^2=(delta-ell)^2 and |u-b|^2=2ell. Hence

    k(delta-ell)^2+2rho k ell-k delta^2
      =k ell^2+2k(rho-delta)ell>=0.

This verifies the extra canonical-domain refinement, including its
precise restrictions rho>=1 and 0<=delta<=s_i<=1.

SOURCE_AND_HYPOTHESIS_CHECKS:
QSE37 source `ffc8eb9089f566b50757e9585d72eb0c371b3139` and
QRR37 source `e978ef57c3ccae83717a14998134b4a37c7ddf36` were read
in full. The current retains the same original prior, old output
decision and actual receiving fields. GEL38 G14 was checked for
the history-energy substitution: multiplication by c rho k gives
exactly the Section 7 displayed cost. No positive receiving reserve
or material-energy payment is spent a second time in that substitution.

The radial term's small-response bounds S7--S9 follow directly by
squaring its norm, and their positive/shrinking sign cases have the
correct inequality directions. PLM38's local obstruction and the
later near-parallel finite-shift countertests are consistent with
this algebra: this note claims no coercivity from the radial term alone.
