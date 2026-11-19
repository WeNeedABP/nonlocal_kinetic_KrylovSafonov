# Independent audit of PRF32: polynomial overlap from two genuine resets

Date: 19 November 2026 UTC. Auditor: `/root/alternative`.

Candidate read completely: `notes/receiving_two_reset_polynomial_spatial_overlap.md`, version 1.1, blob **2fe7af6a15423793a9d6baa98e517cdb3e1b04d3**. Full dependencies NDF, WFM32, SHF32 and SFS32 were read in this window; this auditor authored WFM32/SFS32 and previously reconstructed NDF's Fourier and tube estimates.

**Verdict: NO_GAP_FOUND in the actual finite-interlacing law class stated in PRF1, including two different forecast rows. The instantaneous overlap exponent is `d+2 sigma+2`; ordinary time integration adds one. No native source-defect upper bound is established.**

## 1. The selected histories belong to the original conservative laws

The first broad channel has rate of order `delta^sigma`; its one-event probability on a strip of length delta is of order `delta^(1+sigma)`. The second paired target-reset channel is genuinely even, has constant proposal rate of order `delta^(d+sigma)`, and its positive-sign event has probability of order `delta^(d+sigma+1)`. Their product gives the stated exponent, with the fixed eta powers absorbed into the structural constant.

The finite state-independent envelopes lie below a fixed fraction of the original lower row at EVERY mark. Restricting their subtraction to the additive core and performing the corresponding finite subtraction/restoration outside it gives an explicit even residual row with uniform full stable bounds. Adding the reserved channels restores the same unique finite-interlacing law. The permitted deterministic time-dependent additive core is exactly what the bounded forecast chart produces. No uniqueness of an arbitrary limiting weak solution is used.

Conditioning on the independent proposal schedule leaves the residual row between forced events, including after the selected second event until its proposal strip ends. The proof correctly uses that residual law rather than asserting that an unmodified original generator survives conditioning. Its state remains velocity-only, which is essential for the later independence from position.

## 2. Relative errors and the common macroscopic reference

For every allowed pair of scheduled times, `d12` is comparable to delta and `d12 L` lies in a fixed positive compact interval. The displayed density `a0 d12^d r(a_i+s2 y_i+d12 w)` integrates to the SAME fixed mass a0, is bounded by the actual first-mark density, and transforms the ideal position to the SAME probability density r for all initial points in the prescribed compact. This is a measurable extraction from actual histories, not an anticipative feedback row.

Uniform even-row maximal estimates apply conditionally on each deterministic imposed first mark. Subtracting that jump leaves two residual increments with the stated stable bound, hence a position error with beta moment `C delta^(beta(1+1/sigma))`. The second gate has a margin of order L, so its conditional failure probability is `C delta L^(-sigma)`. Both bounds are relative to the selected schedule and fixed-mass first-mark cohort. Neither estimate divides an unconditional error by the small event probability.

## 3. Smoothing, terminal weighting, and overlap

NDF's bounded spatial derivative and the centered beta-moment bound give the normalized translation estimate by splitting a ball and its complement. The optimization exponent is exactly `zeta=beta/(d+beta)`. This requires no global L1 density-gradient bound and no terminal velocity density. Since zeta is below beta, the pre-reset error moment gives the relative translation error `C eta^((1+1/sigma)zeta)`.

Following an accepted genuine reset, the fresh future law depends on the scheduled time and reset velocity but not the prior position. Thus the translation comparison is valid even though the position error and ideal reference are correlated. Artificial future continuations of failed gates are explicitly removed at their relative probability cost. The reference ideal position remains independent of scheduled time and reset velocity, so convolution with each row's small future displacement is close to the same smooth density r. Different rows are allowed throughout this comparison.

Terminal velocity and position restrictions are also made inside the selected cohort. Their relative losses tend to zero with h, so a fixed fraction of the rare component survives in one fixed terminal compact. This justifies the positive WFM velocity weight without subtracting an unconditioned velocity-tail probability from a rare overlap. Taking eta first and then h0 gives a common positive spatial component with all gate, translation, terminal restriction and subprobability losses accounted for.

## 4. Exact source consequence and limits of the result

On the fixed nondegenerating forecast chart, clock and spatial-coordinate changes preserve common mass up to the stated structural constants. Weighted densities are measurable by WFM, so their pointwise minimum provides a time-retaining submeasure and integration adds one power of T.

Inserting this into WFM's same-history stopped inequality gives PRF18 with the stated box-loss coefficient: adding the box term and using `(m-y)_+ + y >= m` produces `c T^(d+2 sigma+3)`. The defect is the actual single/separate NET source debt, not a source estimate transferred from another row. The proposed PRF19 upper gate would be sufficient in the stated native order, but is not proved by this communication estimate, by initial continuity, or by an order-T source bound.

The result sharpens QFM32's sufficient quantitative communication bound. It does not contradict that earlier bound, supply favorable native heights conditional on the rare cohort, or resolve the unrestricted target.
