# Duality and kinetic regularisation — 19 November 2026

**ACTIVE; OPEN_TARGET.** Fixed window: 14:59:36–21:59:36 UTC
(15:59:36–22:59:36 Europe/Zurich). The user's explicit new seven-hour
budget replaces expired historical windows and inherited four-hour wording.

The complete [target](../../docs/research/TARGET.md) is unchanged and is
copied verbatim in the root [checkpoint](../../checkpoint.md). This window
continues integrated main `e06c2ac8a80f0848d37235abcea25d49100bca60` on
`research/2026-11-19-duality-regularisation`.

## Current work and scope

The user requested adjoint duality with kinetic regularisation, informed by
Hörmander, Niebel's mollification and the local kinetic Aleksandrov estimate.
Earlier finite-rank entropy, two-slope smoothing, Bessel/Riesz potentials and
phase-singularity obstructions were checked before developing this continuation.
The primary-source applicability check is in
[the source note](notes/mollification_primary_sources_and_earlier_routes.md).

1. [Fractional forecast penalty](notes/mollification_fractional_forecast_penalty.md)
   extends the [quadratic calculation](notes/mollification_source_scaling_and_forecast_fibers.md).
   Its full-tail source is `C b^(sigma/p)` for `sigma<p<=2`; choosing p
   near sigma removes the quadratic certificate's order restriction.
   [Independent audit](audits/duality_audit_fractional_forecast_envelope.md).
   The [relative-cost note](notes/mollification_relative_contact_cost_and_forecast_coupling.md)
   keeps the stronger source/contact requirement on rare communicating populations.
2. [Critical-modulus graph exclusion](notes/duality_critical_modulus_adjoint_hyperplane_exclusion.md)
   gives zero adjoint occupation on velocity graphs with spatial modulus
   `o(r^(1/(1+sigma)))`, and an explicit logarithmic tube rate.
   [Independent audit](audits/challenge_audit_critical_modulus_graph.md).
   This does not furnish the requisite modulus for arbitrary envelope normals.
3. [All-order Bessel matrix potential](notes/challenge_all_order_bessel_matrix_potential.md)
   retains the exact original mass, positive finite-matrix flux, finite signed
   remainder and mixed transport term. [Independent audit](audits/duality_audit_all_order_bessel_potential.md) found no gap in the stated auxiliary identities.

## Active mathematical obligations

The Bessel representation is an equation for the pair `(mu,Psi_m*mu)`.
A local adjoint theorem cannot be invoked after replacing the first measure
by the second. A combined physical/auxiliary-time entropy must retain that
mismatch and pay its explicit transport sector.

For the forecast envelope, the original normalized barrier source remains
`A0/H`; contact errors must be small relative to actual common mass. Full
receiving fibers and true exits remain necessary. The improved penalty
calculation alone proves neither requirement.

## Persistence and exact versions

[Source index](SOURCE_INDEX.md) records exact note/audit hashes.
[Execution metadata](provenance/execution.json) retains the fixed clock,
base commit and branch. Original root navigation is preserved in
`provenance/*-before-run.md`; historical research is unchanged.
The local materialization is selective. GitHub writes preserve the complete
remote base tree and update only declared task-owned paths, without force.
