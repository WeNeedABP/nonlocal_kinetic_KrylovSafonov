# Duality and kinetic regularisation — 20 November 2026

**ACTIVE_WINDOW; OPEN_TARGET.** Fixed deadline: 12:42:21 UTC, 13:42:21 CET.
The complete [target](../../docs/research/TARGET.md) is unchanged.
[Checkpoint](../../checkpoint.md) · [Exact source/review index](SOURCE_INDEX.md).

## Current finite-flux and triangular-observer chain

1. [RFD34](notes/root_receiver_differentiable_positive_flux_gauge.md)
   constructs an explicit positive PMG matrix gauge with first receiver
   derivative and logarithmic derivative modulus. The full Riesz range
   was already established by PMP; this is a regularity refinement.
   [SFG34](notes/root_finite_mass_smooth_positive_flux_gauge.md) gives a
   finite version for every d and sigma, with a positive physical tail,
   uniform Besov translations and original-source commutators.
2. [TCM34](notes/mollification_two_carrier_colour_entropy_and_zero_defect_test.md)
   identifies the exact two-carrier quadratic colour balance. It exhibits
   a zero-velocity-source example where phase observation still creates
   a nonzero physical/potential ratio mismatch. The mismatch cannot
   simply be deleted or paid by the native velocity source alone.
3. [SDP34](notes/mollification_stable_dyadic_pearson_and_potential_mismatch.md)
   supplies fixed-prior gradient/Hessian budgets from actual dyadic
   Pearson drops. A higher soft cutoff gives full-tail relative
   comparison of the potential and a stable observer.
   [DPW34](notes/root_weighted_dyadic_colour_and_inner_flux_absorption.md)
   converts those drops into coarse colour overlap plus delta times
   the age bulk, retaining the favorable fine strip. It bounds BOTH
   signed finite-flux covariance terms.
4. [TDP34](notes/mollification_triangular_observer_dyadic_relative_estimates.md)
   proves the same estimates for the previous TAF32 triangular observer
   by factoring a genuine constant-weight stable slope interval.
   [TQB34](notes/root_triangular_quadratic_balance_and_inner_absorption.md)
   then gives the complete original-law balance and absorbs the two
   inner errors at varrho^(4-2sigma) much smaller than delta.
   It retains the common vertical action, own-observer amplitude
   action, physical tail and every face/source term. Since the entropy
   contains no flux radius, this particular argument has no flux-profile
   derivative; other moving-coefficient potentials still do.
5. [QFF34](notes/root_quadratic_colour_native_fine_face.md) gives quadratic
   fine overlap C/m, rather than the Hellinger C/sqrt(m), and a
   one-Lipschitz population transfer. The native slow-power diagonal
   permits c_w B<1 for this face.
   [QFC34](notes/duality_quadratic_finite_common_action_and_heat_gain.md)
   retains a complete finite common-Gaussian action with an asymptotically
   full frozen quadratic heat reserve.

## Complementary checked tools

- [RGC34](notes/mollification_receiver_gradient_native_source_commutator.md)
  pays the receiving matrix-current commutator by the original source.
  [RCP34, native reduction](notes/challenge_native_initial_flux_covariance_source_reduction.md)
  separates its small native initial covariance from the remaining
  coefficient/colour mixing after observation.
- [WGA34](notes/duality_weighted_gaussian_small_flux_approximation.md)
  supplies a weighted Gaussian matrix approximation and the exact
  source-side covariance scale ODE. [UFT34](notes/root_fixed_observer_finite_tail_density_power.md)
  controls the actual uncoloured finite-tail density-power tangent.
  Both keep their critical inverse-age debits; neither gives a generic
  adjoint phase Lq theorem.
- [NCC34](notes/mollification_noisy_coefficient_colour_covariance_gradient.md)
  and [RCP34, moving covariance](notes/duality_relative_moving_covariance_scale_potential.md)
  provide overlap-relative two-solution coefficient budgets. The latter
  retains its actual O(epsilon M/h) profile source.
- [BVT34](notes/duality_bridge_variation_and_signed_matrix_transfer.md),
  [BVE34](notes/duality_nonterminal_intrinsic_energy_source_transfer.md)
  and [EOT34](notes/mollification_early_operational_tag_source_lift.md)
  strengthen actual operational/source transfers on their exact
  Gaussian-clock carriers.

## Earlier Gaussian-clock chain and parked shortcuts

The [passive strict-future rectangle](notes/duality_passive_strict_future_rectangle.md)
and its [marginal-law derivation](notes/mollification_strict_future_clock_marginal_rectangle.md)
remain checked. Incoming heat cancels exactly. VSB/FFD, JKT/JGA/SET/PFT,
FRC/NWR and EBI/ICT/CWT pay their declared sources, tags, clock variance
and terminal region; the complementary matrix history stays open.
The full-row physical-variance chart and fixed-variance candidate chart
retain both branches and their actual entrance/profile terms.

Generic phase Lq is ruled out by saved adjoint examples. Raw passive
Gaussian action cannot be moved through spatial observation for free.
Exponential finite action does not uniformly pay frozen heat (EFH34).
Broad velocity noise does not create a positive local kinetic matrix
(BVG34); the fixed-floor variants were already parked in earlier work.
TAF32's same-mark coefficient-square obstruction SDC32 remains valid.

## Exact next action and publication

Keep TQB34's signed tail and the same positive observer-amplitude action
together; test a native source-relative or coefficient-colour potential
before taking absolute values. In parallel settle the actual physical
time/terminal/exit faces on the quadratic experiment. A small binary
entropy degree is not the native height-power parameter, and its fine
face cannot borrow the latter's parameter separation.

Milestone 4: 02ea85ecebc54c554c0c2616e199220a2a5ece8f, 08:30:47 UTC;
tree a5827403e20b89974d9461bccd5af8a45287b79e, 9,867 leaves.
All six repository gates, complete-tree preservation and historical-tip
ancestry were verified. Later work is local until the next expected-head
publication succeeds. Exact published navigation and revised source
bytes are archived before replacement.
