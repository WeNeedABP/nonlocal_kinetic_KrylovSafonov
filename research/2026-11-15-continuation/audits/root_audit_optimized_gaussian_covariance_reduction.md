# Audit of the optimized Gaussian current reduction

Date: 2026-11-15 UTC. Reviewer: `/root`.

**CANDIDATE_VERSION:** OGC version 1,
`../notes/lag_optimized_gaussian_current_cancels_the_constant_core_but_retains_spatial_covariance.md`,
Git blob `19af158e6c82c6628b7865235bf3d174c91ade3b`.

**REVIEW_MODE_AND_ACTUAL_PROVENANCE:** independent-agent written-proof
review of `/root/lag_flux`'s complete derivation by `/root`. The review
recomputed the Gaussian score identity, covariance coefficients,
small-row expansion, and localized transport product rule.

**VERDICT:** CHECKED / NO_GAP_FOUND in the stated identities and scoped
reduction. No improved native current bound is claimed or established.

Gaussian integration by parts of `R Bgrad p_N` gives
`E[R Bgrad p_N.B^T Sigma^-1 G]=-E|Bgrad p_N|^2` because the second
derivative of p_N is still in the projection space. Multiplying Bgrad
p_N by the observable linear score likewise remains in that space.
Subtracting that zero normal-equation term gives OGC3 with the POSITIVE
latent-score sign. Direct inversion gives c_X in OGC4; its heat-weighted
coefficient is of order `tau^-2`, while the velocity coefficient has
order `tau^-1`. No small coefficient has been gained by this rewriting.

For the full posterior, differentiation of the Gaussian convolution
gives its conditional covariance with the latent score. The alternative
Gaussian-score formula controls the global gradient square by
`d kappa M_t(1)`. LHP's corrected second moments and Cauchy--Schwarz
then justify the full latent-score product. This argument does not
infer derivative convergence of polynomial projections from L2 density.
For finite polynomials the stated fiberwise identities remain correct;
the note explicitly declines unjustified separate integration of hidden
X and V pieces over all histories.

Expanding the actual reverse small-generator loss gives

    J_sm = -D_g + C_q + C_g.

The canonical natural drift is combined with the compensated marks
before using original evenness. The constant original lambda part
acts by an observable polynomial (or an observable function for the
full posterior), so it cancels by the appropriate normal equations.
The remaining q term is its true marked conditional covariance. The
ground term has `|g(v+w)/g(v)-1|<=C|w|` and is bounded by
`epsilon D_g+C_epsilon E`; `int_(|w|<=1)|w|^2 nu(dw)` is finite.
The retained receiving square is therefore spent exactly once.

In OGC15 the explicit derivative of the ballistic center cancels its
physical transport, but the separately inserted hidden X^o factor
contributes `-R V^o.Bgrad p_N`. The derivative of Bgrad contributes
`R X^o.grad_f p_N`, and the two explicit coefficient derivatives
remain because X^o is hidden. A large physical jump leaves corrected
centers fixed and appends its actual history; this gives the displayed
old-minus-incoming trace. The literal birth is subtracted in reverse
time. Both new terms are signed and cannot inherit the squared-risk
history/source inequalities. The identity is correctly retained only
under its stated finite localization.

The accepted remaining obligation is exactly OGC14: improve the
integrated bound for the marked coefficient covariance PLUS the
positive changing-noise heat using the retained actual receiving form
and the native work. The variational cancellations alone do not supply
that estimate or remove the source/history faces.

Dependencies: CGN `6de0be396a2b338be2c3f16453d5b474eeb911c4` and
LHP v3 `47f27f763fd1cfae249dba6c43cf58dc963b0416`.

Fixed research window: 2026-11-15 14:37:22 UTC through
2026-11-16 00:37:22 UTC.
