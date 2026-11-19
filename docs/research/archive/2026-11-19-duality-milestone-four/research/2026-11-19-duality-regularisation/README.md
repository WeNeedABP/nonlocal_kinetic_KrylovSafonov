# Duality and kinetic regularisation — 19 November 2026

**ACTIVE; OPEN_TARGET.** Fixed window: 14:59:36–21:59:36 UTC
(15:59:36–22:59:36 Europe/Zurich). The explicit new seven-hour authorization
replaces expired windows and inherited four-hour wording.
The complete [target](../../docs/research/TARGET.md) is unchanged and copied
verbatim in the [checkpoint](../../checkpoint.md). Work continues on
`research/2026-11-19-duality-regularisation` from integrated main `e06c2ac`.

## Strongest dual result

The [ordinary-position density-weighted gap](notes/duality_raw_position_density_weighted_gap.md)
holds for every existing conservative original law with predictable even
stable rows, arbitrary initial tails, every fixed p>=1, and no moments.
[Independent audit](audits/challenge_audit_raw_position_density_weighted_gap.md).
For `epsilon=h^(1/sigma)`, `delta=L h epsilon`, and
`rho=G_(delta^2)*Law(X_t)`, it gives

`D_p >= gamma_p F_delta integral rho^p`.

Here D_p is the rho^p-weighted deficit from the exact scalar point maximum,
maximized over arbitrary measurable posterior normal fields. The geometric
corollary gives a structural fraction of the rho^p mass with truncated
original-velocity spread in every direction at scale epsilon. Conditional
covariance has the corresponding lower bound when its second moment exists.

The proof combines the [adaptive original collision](notes/challenge_adaptive_normal_forecast_collision.md),
its [actual-history envelope chain rule](notes/duality_actual_adaptive_envelope_chain_rule.md),
the [density-weighted version](notes/duality_density_weighted_adaptive_deficit.md),
and the [individual moving-focus denominator estimate](notes/root_moving_forecast_density_power_bound.md).
Taking c(s)=t-s cancels free transport exactly and ends at c=0. No averaging
or noisy-forecast-to-current-position transfer is needed for this theorem.
The [point-deficit geometry](notes/root_directional_deficit_and_posterior_spread.md)
uses truncated distances, so it has no hidden moment assumption.

Historical NGB/KCS/MAL already contain noisy-position slab/covariance results.
The current contribution is the explicit actual-law weighted functional and
its relative source/normalization ledger, not a claim that noisy spread was
previously unknown. Every true signed source remains a separate exact term.

## Native contacts and kinetic regularisation

- [Small-floor barriers](notes/root_small_floor_barriers_and_two_colour_contact_compactness.md)
  choose their floor AFTER the old quantitative cone gap is fixed, avoiding
  a circular constant choice. [Original own-law witnesses](notes/mollification_original_law_small_height_witnesses.md)
  supply unconditional small-height contact confinement, uniform as alpha
  decreases, through one structural short horizon. It is not a rare-cohort bound.
- [Pure-forecast native sources](notes/mollification_native_unpenalized_forecast_source.md)
  remove the explicit velocity-penalty debit. [Constant-row refinements](notes/mollification_lower_tail_and_constant_row_sources.md)
  retain every receiver and make outer-tail charges proportional to actual
  height rather than to a cap. The original normalized source remains.
- [Concavity](notes/mollification_concave_metric_payment.md), the
  [full-phase extension](notes/mollification_full_phase_concave_metric.md), and
  the [inverse Gramian](notes/challenge_inverse_gramian_concave_metric.md)
  give an integrable critical logarithmic metric charge. In the zero terminal
  inverse-covariance case, both original contact coordinates converge to the
  actual center. The [terminal-law construction](notes/mollification_terminal_focal_single_law.md)
  is separately stated and reviewed; its declared continuity/source/stop
  scope must be checked before reuse.

## Retained results, obstructions, and next action

The earlier [forecast-average actual-law gap](notes/challenge_actual_law_forecast_power_gap.md),
[Bessel source bound](notes/root_bessel_reciprocal_source_bound.md), exact
[physical/auxiliary ledger](notes/challenge_physical_auxiliary_bessel_pair_ledger.md),
and [conditional entropy](notes/challenge_bounded_conditional_entropy_budget.md)
remain available with their matching audits. The
[reverse-carrier](notes/duality_relative_fisher_carrier_obstruction.md) and
[collision-only](notes/duality_polynomial_tail_small_power_obstruction.md)
obstructions remain material. [Numerical probes](computations/README.md)
are diagnostics, not proof certificates.

Next: derive the auxiliary spatial-heat/moment energy for the relative
current-X gap, retaining mixed currents, density weights and real exits;
or match the focusing contact law to a valid same-history communication
estimate. The inverse-Gramian metric does not pay the generally divergent
common-label Jensen debit. PRF/RWO require a nondegenerating forecast chart
and cannot simply be applied at its focus. The unrestricted target is open.

The [exact source/review index](SOURCE_INDEX.md) lists every current proof,
audit, preserved revision and its scope. Historical sources, previous
navigation and all numerical raw bytes remain preserved. The fixed clock
is in [execution metadata](provenance/execution.json); publication uses the
complete remote tree and non-force branch updates.
