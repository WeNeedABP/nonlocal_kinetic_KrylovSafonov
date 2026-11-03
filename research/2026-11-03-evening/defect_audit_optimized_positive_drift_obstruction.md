# Independent audit of optimized-reference positive invisible drift

Date: 2026-11-03. Auditor: `/root/defect`.
Source: `comm_optimized_reference_positive_drift_obstruction.md`, frozen
Git blob `4366f9991eb387e06a4ecb99a30abff2e5238423`.
Verdict: **NO_GAP_FOUND in the stated auxiliary scope**. This is an
independent mathematical reconstruction, not formal verification.

## Reconstructed points

1. **One coherent full-row profile and its exact source.** On the entire
   support of each spatial cutoff, the original coefficient equals its
   assigned constant kappa. The generator in velocity does not move x,
   so this equality also applies to every receiver at that source.
   Consequently the original backward generator of OID8 is exactly the
   spatial transport-cutoff term plus the velocity-cutoff commutator
   displayed in OID9. For `sigma<1`, the latter is the ordinary absolutely
   convergent first-increment integral of
   `(chi_v(v+w)-chi_v(v)) U_base(v+w)`. Its bound uses only amplitude
   times `integral min(C|w|,2)nu`, not derivatives of the rapidly
   oscillating base profile. The compact velocity cutoff also bounds
   `v chi_v(v)` in the spatial transport term. Thus the claimed global
   `O(epsilon_N)` source is independent of every lacunary frequency.

2. **An actual original law and its own energy.** The multiplier
   `kappa(x)^(1/sigma)` is globally bounded and Lipschitz, and the driving
   stable small jumps have finite total absolute variation when
   `sigma<1`. Finite-jump approximation and a pathwise Gronwall estimate
   against that finite variation construct the stated SDE; finitely many
   large marks cause no explosion. Stable scaling gives exactly the
   row `kappa(X_t)nu_sigma`. The bounded profile and bounded drift make
   its compensated profile process a true bounded square-integrable
   martingale. Applying the full square identity gives the stated
   `O(epsilon_N^2)` expected jump bracket under this ORIGINAL law.
   No reference-law budget is transferred in this step.

3. **The majority Fourier calculation does not assume independent
   cosine phases.** Monotonicity gives `A_j>=0`. Superincreasing
   frequencies prevent a nonzero signed lower-frequency sum from
   vanishing, so its mean is the single-coordinate majority coefficient
   `b_N`. The Fourier support of `A_j` lies below `K_j`, whereas the
   nonconstant frequencies of `|cos K_j x|` are multiples of `2K_j`.
   This proves the precise `L1` increment and equal positive/negative
   masses in OID4. Frequencies divisible by m make the same averages
   exact on either fixed core interval of length `2pi/m`, for EVERY
   phase shift produced by the velocity.

4. **Uniformity over every deterministic rough additive reference.**
   The strict-order estimate
   `|psi_a(xi+eta)-psi_a(xi)|<=C|eta|^sigma` follows directly by
   integrating `min(|eta w|,2)` and holds for all measurable even
   reference amplitudes in the fixed interval. On the selected age
   band, central-cluster symbol and exponential errors are uniformly
   `O(rho_l R^(-sigma))`; lower clusters have that size, and higher
   clusters have an exponentially small multiplier. The absolute
   Fourier coefficient sum can be bounded before R and K_1 are
   chosen. Thus the cluster error is controlled uniformly before
   the reference is selected. The argument makes no unsupported
   Lipschitz claim at `sigma=1`.

5. **The reference expectation uses a genuine invariance.** For each
   deterministic additive reference independent of incoming X_0,
   conditioning on its entire noise path merely translates the uniform
   X_0 modulo the period. Therefore current X modulo that period is
   conditionally uniform even after the current velocity is fixed.
   The stable upper-bound moment estimate supplies a fixed safe-velocity
   event with probability at least one half. On that event and on a
   spatial core, all source cutoffs equal one and the full receiving
   cutoff error is `O(epsilon_N)`, since it only sees `|w|>=1`.

6. **Two cores force the positive work, while signed work cancels.**
   The SAME instantaneous symbol zeta appears at both cores. Their
   weighted absolute discrepancies are bounded below by the smaller
   exponential weight times `kappa_plus-kappa_minus`. First choosing
   R pays the Fourier error, then choosing K_1 pays the receiver-cutoff
   error and puts all selected bands inside the final quarter. Both
   choices precede the choice of reference. The identity
   `dtheta=rho_l dh` makes every disjoint band contribute
   `c epsilon_N b_N`, and their sum is bounded below for
   `epsilon_N=N^(-1/2)`. The signed total drift is still just the
   difference of two values in `[0,epsilon_N]`; this exact cancellation
   is retained by the source rather than mislabeled a signed defect.

## Scope retained

This is a prescribed-class optimized positive-debt obstruction for
`0<sigma<1`, one color, a single fixed smooth autonomous original row,
and common deterministic additive references. It does not permit a
reference selected from the random incoming position. It does not
supply normalized opposite anchors or the complete sharp-alpha modulus.
The reflected-time target-sign profile has small exact forcing, but its
rapid oscillations are at the transformed initial-time boundary. It is
not an interior Holder counterexample.

The new PEV note in this window separately shows that a uniform-phase
positive stable-semigroup calibration WITH sharp-alpha terminal modulus
and invariant wrong-color mass `O(alpha)` has vanishing absolute work.
That result is compatible with OID: OID does not supply those linked
normalizations, and its main lower quantity is positive drift of the
patched original profile under the reference law. Neither auxiliary
result closes the unrestricted normalized two-anchor comparison.
