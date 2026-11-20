# Duality and kinetic regularisation — 19 November 2026

**ACTIVE; OPEN_TARGET.** Fixed window: 14:59:36–21:59:36 UTC
(15:59:36–22:59:36 Europe/Zurich). The explicit new seven-hour authorization
replaces expired windows and inherited four-hour wording.

The complete [target](../../docs/research/TARGET.md) is unchanged and is
copied verbatim in the root [checkpoint](../../checkpoint.md). The branch
`research/2026-11-19-duality-regularisation` continues integrated main `e06c2ac`.

## Strongest established result

The [actual-law forecast power theorem](notes/challenge_actual_law_forecast_power_gap.md)
now gives a quantitative gap below an exact point-prior maximum for every
existing conservative kinetic law with predictable increment-even stable
rows. It permits q=2 and arbitrary initial laws without moments.
[Independent audit](audits/root_audit_actual_forecast_power_gap.md).

For observation scale h, set epsilon=h^(1/sigma). Observe
`(X+cV,V)` with independent Gaussian widths `h epsilon,epsilon`, apply the
fixed velocity Bessel potential J, and average the sharp perspective over
`c=hu`, with `omega(u)=(15/16)(1-u^2)^2` on [-1,1]. If Fbar is this
functional, F_delta its exact unit point value, and M the original mass,
then structural constants eta,nu>0 give

`1-Fbar_h(mu_t)/(M F_delta(h)) >= min{eta,nu t/(2h)}`.

The proof has three separately reviewed components:

1. [Original collision coercivity](notes/duality_forecast_average_collision_coercivity.md)
   bounds the full original collision by `[-nu C0 M+B Dbar]/h`.
2. [Forecast averaging](notes/root_forecast_averaged_power_ledger.md)
   bounds transport by `sqrt(10 M F_delta Dbar)/h`; the moving-scale
   forecast term has the analogous constant sqrt5.
3. [The same-history chain rule](notes/duality_actual_history_forecast_chain_rule.md)
   keeps the original jump compensator, including heavy tails. A separate
   killed-law argument retains the literal exit receiver and quantitative
   logarithmic source charge before removing the stop.

This is an observation nonconcentration theorem, not a full-phase density
estimate or a proof of the target Holder bound. Its conversion into a
spatial result remains the central task.

## Supporting results and obstructions

- [All-order positive Bessel matrix potential](notes/challenge_all_order_bessel_matrix_potential.md),
  [pair ledger](notes/challenge_physical_auxiliary_bessel_pair_ledger.md),
  and [reciprocal source estimate](notes/root_bessel_reciprocal_source_bound.md)
  preserve the exact original/observed mass distinction. Finite signed
  sources have an integrable logarithmic auxiliary charge.
- [Shift entropy](notes/challenge_bessel_shift_entropy_flux_coercivity.md)
  and [bounded conditional entropy](notes/challenge_bounded_conditional_entropy_budget.md)
  pay their specified score carriers. The physical covariance current is
  explicit; it cannot be discarded.
- [Thin-fiber coercivity](notes/duality_sharp_power_thin_fiber_collision.md)
  survives [small arbitrary contamination](notes/challenge_thin_bulk_collision_stability.md).
  [General source deficits](notes/duality_general_prior_collision_deficit_bound.md)
  and [near-maximality](notes/duality_near_maximum_collision_coercivity.md)
  lead to the forecast collision estimate above.
- [Polynomial-tail priors](notes/duality_polynomial_tail_small_power_obstruction.md)
  rigorously defeat universal collision-only small-power negativity at one
  fixed contrast. A [Gaussian focusing diagnostic](notes/challenge_gaussian_intermediate_focus_diagnostic.md)
  identifies a separate fixed-observation obstruction (see its review status).
  The [computations](computations/README.md) are exploratory and not proofs.
- [Fractional](notes/mollification_fractional_forecast_penalty.md),
  [bounded](notes/mollification_bounded_forecast_penalty.md), and
  [actual-velocity-centered](notes/mollification_actual_velocity_centered_own_envelopes.md)
  envelope penalties have exact full-tail ledgers.
  [Signed receiving reserves](notes/mollification_signed_receiving_reserve.md)
  and [whole near-focus receiver regions](notes/mollification_near_focus_shared_receivers.md)
  retain original profiles and avoid an artificial small-volume loss.

The [source/review index](SOURCE_INDEX.md) records exact hashes and pending
reviews. The [primary-source check](notes/mollification_primary_sources_and_earlier_routes.md)
explains which local Aleksandrov/Niebel mechanisms transfer and which do not.

## Next mathematical actions

Convert the actual-law gap at repeated scales into a spatial capacity,
projection, or native two-population estimate. Do not infer density merely
from a uniform nonmaximality constant. In parallel, use the audited
envelope identities to pay native normalization and rare-cohort losses on
the same original histories. Fixed-exponent contact compactness has a separate passing audit; it is
not an exponent-uniform receiving radius.

## Preservation

Previous navigation versions, all historical research, catalogs, and exact
superseded note versions are retained. [Execution metadata](provenance/execution.json)
keeps the fixed clock and branch. Connector commits preserve the complete
remote tree and update only task-owned paths with non-force ref updates.
