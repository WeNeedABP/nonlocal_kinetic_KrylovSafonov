# nonlocal_kinetic_KrylovSafonov

**The unrestricted exact problem remains unresolved.** It asks for structural Euclidean interior Holder regularity for bounded classical kinetic solutions with arbitrary measurable, increment-even stable kernels. Increment evenness is not source-receiver symmetry. The complete authoritative target is [launch_message.txt](launch_message.txt), retained exactly in [checkpoint.md](checkpoint.md).

## Read first

Use the [checkpoint](checkpoint.md), [historical index](SUMMARY.md), [continuation result map](research/2026-10-28-continuation/README.md), and [exact source/audit index](research/2026-10-28-continuation/SOURCE_INDEX.md). The procedure is [mathematical_research_goal.md](mathematical_research_goal.md). The current fixed window is **28 October 2026, 15:32:15–23:32:15 UTC**; [execution remains active](execution_window_20261028_8h_b.md). Branch `research/continuation-2026-10-28b` preserves concurrent main at `334618b` and all historical sources.

## Strongest supported results

The inherited exact-target regimes are [near-local](near_local_exact_target_corollary_20261026b.md), [small contrast](small_contrast_holder.md), [stationary d=1](stationary_holder.md), and [affine-phase solutions](research/2026-10-28-window/label_rigidity_affine_phase_holder.md). Their extra hypotheses remain essential.

New independently audited coefficient classes give the exact estimate:

- [Position-independent kernels](research/2026-10-28-continuation/position_independent_exact_holder.md), all dimensions, orders and contrasts, using [finite-jump Fourier smoothing](research/2026-10-28-continuation/coupling_nonlocal_doblin_fourier.md).
- [One affine spacetime argument](research/2026-10-28-continuation/affine_scalar_exact_holder.md), `kappa(a t+b.x,v,w)`, uniformly in a,b. This includes every autonomous d=1 kernel with a time-dependent solution.
- [Normal matrix focal coordinates](research/2026-10-28-continuation/normal_focal_kernel_exact_holder.md), `kappa(t,x+(S-tI)v,w)`, uniformly in real normal S, all dimensions/orders. There is no separate velocity argument. A fixed similarity-condition bound is also allowed with corresponding constant dependence.
- [Quadratic moving phases](research/2026-10-28-continuation/quadratic_scalar_phase_exact_holder.md), sigma=2s>=1 and bounded curvature, with the precise accelerated-velocity independence stated there.
- [Angular/Hilbert logarithmic windows](research/2026-10-28-continuation/row_angular_hilbert_window_holder.md), with constants additionally depending on the fixed approximation budgets.

These are qualitative estimates. Their written audits check class-preserving original classical realizations, marked-channel removal and limiting-law interfaces; they are not formal verification. The Fourier arguments use Markov structure before the limit and retain smooth spatial marginals afterward without assuming a Markov limit or phase density.

For unrestricted actual laws, [terminal projection concentration](research/2026-10-28-continuation/source_power_terminal_projection_concentration.md) now gives a structural positive power small-ball bound in every linear phase projection. Its [capacity consequences](research/2026-10-28-continuation/source_spacetime_and_crossing_capacity.md) give spacetime occupation energy above dimension one and a positive-dimensional bound for distinguished crossing times. Neither implies crossing-time absolute continuity. Actual supercritical [phase-path energy](research/2026-10-28-continuation/source_pathwise_phase_energy.md) and subcritical [curve/radial geometry](research/2026-10-28-continuation/source_subcritical_tangent_parameter_gap.md) retain their separate time-erased scopes.

## Bottleneck and failed shortcuts

[LSP](limiting_spatial_label_partition_20261027a.md) reduces failure to a nontrivial initial tag readable from position almost everywhere along an actual stable kinetic law. **Excluding that arbitrary Borel tag remains the central obligation.**

The [combined Hencl diagnostic](research/2026-10-28-continuation/source_hencl_logarithmic_bv_construction.md) has segregated subcritical-Lp occupations, full spatial support, BV crossing paths and the all-subcouplings logarithmic budget. Even [pure jumps and diffuse mean jump times](research/2026-10-28-continuation/rank_hencl_pure_jump_compensator_obstruction.md) can be retained. Its predictable compensator is atomic; it is not an actual stable law. [Periodic martingale rigidity](research/2026-10-28-continuation/rank_periodic_integrated_martingale_rigidity.md) excludes martingale repairs of those particular marginals.

Actual stable laws can have [purely singular phase occupation with smooth spatial marginals](research/2026-10-28-continuation/row_autonomous_velocity_singularity_smooth_space.md). [Compact-prior information budgets](research/2026-10-28-continuation/row_compact_velocity_no_power_interpolation.md) give no automatic power gain. Raw coefficient complexity, direct transverse alignment and generic density/rank shortcuts have explicit obstructions in the result map.

Next: pay the actual source at a distinguished crossing or a positive-horizon communication estimate; test the [hinge/Minty boundary lift](research/2026-10-28-continuation/counter_minty_airy_reparametrization.md) and [quantile contact defect](research/2026-10-28-continuation/source_quantile_defect_contact_budget.md). These last routes assume a whole velocity graph and additional occupation premises, which LSP alone does not supply. The earlier 24 declined binary archive pieces remain [parked](numeric_archive_upload_status_20261027a.md).
