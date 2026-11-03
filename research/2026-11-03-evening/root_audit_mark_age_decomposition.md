# Independent reconstruction of the mark/age signed decomposition

Date: 3 November 2026. Reviewer: `/root`, separate from `/root/defect`.

CANDIDATE_VERSION: `defect_mark_age_signed_decomposition.md`, Git blob `c534307752188689af68655814934db98d7027b6`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Complete source read and independent reconstruction of MAD1--7, including the conditional Gaussian derivative estimate and all source/exit signs. Written mathematical scrutiny, not formal verification.

VERDICT: NO_GAP_FOUND in the displayed scopes.

## Reconstructed fragile steps

For the additive reference, U has drift (L_a-L_k)U under its own common-state hypothesis. Thus U(0)-Q_i U(T)=Q_i integral(L_k-L_a)U, with the sign in MAD3. The smoothing error e=u-U satisfies G_a e=(L_k-L_a)U and zero terminal value, hence its Duhamel formula has a minus sign. A history-only row cannot be evaluated on the reference law without additional data, and this restriction is retained.

Conditional stable subordination gives a genuinely Gaussian joint phase vector, since the increments of the subordinating Brownian motion over disjoint operational intervals are independent after fixing the subordinator. For any r0 in [0,1/4] and r1 in [3/4,1], the two linear forms (1-rj)xi+eta are uniformly independent. Integrating this uniform lower bound against the product of the two normalized subordinator increment measures proves covariance >=c min(Delta0,Delta1)I. This supplies the precise argument behind the source's separated-interval sentence. The inverse increment moment is finite by its Laplace integral. Scaling the initial-velocity derivative direction (h e,e) then gives h^(-2/sigma), without a hidden coefficient derivative.

The annulus has intensity proportional to 2^(-m sigma)h_j^(-1), while its physical-age interval has length h_j. At m<0 the second derivative bound contributes 2^(2m), and at m>=0 boundedness contributes one. Hence both mark-tail powers and the absence of j decay in MAD9 are correct. The stated test frequency establishes the natural-band size but is not silently reused as one common payoff at every scale.

On each finite even annulus, the half-second-increment integral equals the first-increment integral. The inverse-row Cauchy--Schwarz factor is bounded by C2^(-m sigma/2). First summing its squares over outer mark offsets and then using Cauchy--Schwarz over J age bands yields exactly C2^(-m0 sigma/2)sqrt(J E). The small-mark additive-test term is C J 2^(m0(2-sigma)). The separate error term involving u-U is a literal equality term and has not been estimated away.

For a source g, actual and reference Dynkin differ by P_i integral g-Q_i integral g. For a genuine stop, U0-u0 equals the original u drift plus the true U-u exit value minus the original source integral. This independently confirms MAD16--17. The same-time terminal payoff cannot remove an earlier overshooting exit face.

SCOPE_CHECKED_AND_NOT_CHECKED: checked full stable marks, arbitrary predictable original rows for the original-law formulas, the additional common-state classical hypothesis for the reference-occupation formulas, uniform reference derivative bounds, finite-band energy estimates, and exact source/exit bookkeeping. Not checked or claimed are control of the smoothing error, infinite-age summability, arbitrary Borel payoff convergence, or a solution of the unrestricted target.

SOURCE_AND_HYPOTHESIS_CHECKS: the new calculations are direct. The inherited original-law realization and communication reductions are context, not additional theorems proved by this review. The source's derivative/whole-space assumptions and its common-state restriction remain necessary for its stated Dynkin applications.

