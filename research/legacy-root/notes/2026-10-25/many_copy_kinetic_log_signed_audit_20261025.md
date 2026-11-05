# Whole audit of the explicit many-copy kinetic logarithm

CANDIDATE_VERSION: `many_copy_kinetic_log_signed_20261025.md`, Git blob
`65d95b4e07ab47168283d2e1c898eb79aba8719a`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Written 2026-10-25 by
`/root/compactness_rigidity`. The complete frozen source was read and
every displayed assertion reconstructed. Before reading this source,
the reviewer developed a closely related implicit kinetic radius in
`many_copy_kinetic_log_radius_20261025.md`; both authors knew the
many-copy velocity-logarithm mechanism, and the parent discussed the
good-block and negative-logarithm estimates with them. Accordingly this
is a whole written review with disclosed shared mathematical provenance,
not a blind or formally verified independent discovery.

SCOPE_CHECKED_AND_NOT_CHECKED: Checked MKL1--MKL5: the pointwise
full-generator inequality in every d and sigma in (0,2), its positive
power consequence for 0<alpha<sigma, the conditional stopped-Dynkin
statement with explicit endpoint requirements, and the retained-annulus
restriction for truncated kernels. No construction of an actual law,
uniform endpoint moments, spatial-rank membership bound, projected
uniform integrability, or Holder estimate is included in this verdict.

VERDICT: NO_GAP_FOUND in that scope.

ISSUES: No repair was needed. The required particle count depends on
lambda itself when absorbing unit-speed transport, as the source
explicitly states. The occupation conclusion is conditional on justified
Dynkin/localization and its endpoint moments; the source does not
silently promote pointwise positivity to an unconditional occupation
theorem.

MOST_FRAGILE_STEP_RECONSTRUCTED:

1. A jump in one physical velocity acts in the centered velocity vector
   by Pe_i w, of length a_N|w|. Its inner product with U is U_i dot w.
   There are fewer than eight indices violating
   `|U_i|^2<=a_N^2 rho^2/4`, since `a_N^2>=1/2`. For a good index,
   the product of the two receiving squared radii is at least rho^4.
   The function `ell -> log(exp(p ell)+B)` is increasing and convex.
   Jensen followed by monotonicity therefore gives a nonnegative
   centered increment of Phi for every jump. This retains the full
   sign with B=epsilon^(2p)+xi^2 and p=1+sigma.

2. On `4R<=a_N|w|<=5R`, both receiving velocity norms exceed 3R.
   The receiving gauge dominates its velocity norm, so each increment
   of Phi is at least log3. The factor 1/2 in the even generator gives
   exactly the source's
   `g=|sphere| log3 int_4^5 t^(-1-sigma)dt`. Rescaling w accounts for
   `(a_N/R)^sigma`, with no hidden factor depending on N.

3. For fixed B, direct differentiation gives

       grad_U Phi = rho^(2p-2) U / R^(2p).

   Its Hessian is bounded by C_p/R^2: each radial term is bounded by
   a constant times either `rho^(2p-2)/R^(2p)` or
   `rho^(4p-2)/R^(4p)`, both at most C/R^2. The gauge itself has
   gradient norm `(rho/R)^(2p-1)<=1`. Thus it stays above 3R/4 along
   a segment of length R/4, and the small-jump centered difference
   has the claimed uniform quadratic bound. Since 2p>2, the Hessian
   extends continuously at rho=0.

4. In the intermediate radial range, the reverse triangle inequality
   gives `R_new/R>=|t-b_0|`, with b_0=rho/R in [0,1]. The negative
   part of each logarithmic increment is therefore at most
   `[-log|t-b_0|]_+`. Its integral over [1/4,4] is uniformly finite
   for all b_0; the stable radial weight is bounded on that interval.
   This bound is independent of the direction of w and hence survives
   angular integration in every d. For a_N|w|>=4R both increments
   are positive. Together with the small-jump estimate this proves
   a uniform negative cost for every bad block. Multiplying its
   negative part by Lambda has the correct lower-bound direction.

5. Centered transport gives Y'=U and leaves U fixed. Differentiating
   Phi gives `(Y dot U)/(p R^(2p))`. The elementary bounds
   `xi<=R^p` and `rho<=R` yield the exact `R^(-sigma)/p` estimate.
   The positive contribution of N minus at most eight good indices
   absorbs both the bad blocks and this transport cost for a
   structural N. No velocity-dominant tail or singular spatial
   derivative remains.

6. Convexity of the exponential gives, at each finite receiving jump,
   `exp(alpha Phi_new)-exp(alpha Phi)
      >=alpha exp(alpha Phi)(Phi_new-Phi)`.
   Applying it to centered differences and using the ordinary
   transport chain rule proves MKL5.1. For epsilon>0 the small-jump
   Taylor remainders are integrable; the large-jump power is integrable
   because alpha<sigma. This checks the full-generator inequality,
   including its coefficient and sign. Stopped Dynkin then gives the
   displayed conditional endpoint inequality. The initial value at a
   coincident block is epsilon^alpha, as stated.

7. Under upper jump truncation, `5R<=a_N J` retains the complete
   positive annulus. Good-block signs at every other retained jump
   remain nonnegative, and the previous bound on each bad block's
   negative part remains valid. The source correctly requires that
   this condition be maintained by stopping/localization and does not
   discard boundary or overshoot terms.

SOURCE_AND_HYPOTHESIS_CHECKS: The proof is self-contained elementary
calculus and uses only one-block-at-a-time jumps, increment evenness,
and the displayed two-sided stable bounds. The pointwise statement
does not require independent coefficients or independent particles.
There is no source-to-receiver or pair symmetry assumption. The
singular center of a logarithm is handled by an actual integrable
radial bound, not by an unproved selected-neighbor inverse moment.
The additional rank-membership issue remains explicitly open.
