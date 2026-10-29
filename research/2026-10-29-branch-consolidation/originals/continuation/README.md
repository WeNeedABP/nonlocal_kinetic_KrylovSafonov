# nonlocal_kinetic_KrylovSafonov

**The unrestricted exact problem remains unresolved.** It asks for structural Euclidean interior Holder regularity for bounded classical kinetic solutions with arbitrary measurable, increment-even stable kernels. Increment evenness is not source-receiver symmetry. The complete authoritative target is [launch_message.txt](launch_message.txt), retained exactly in [checkpoint.md](checkpoint.md).

## Read first

Use the [checkpoint](checkpoint.md), [historical index](SUMMARY.md), [continuation result map](research/2026-10-28-continuation/README.md), and [exact source/audit index](research/2026-10-28-continuation/SOURCE_INDEX.md). The procedure is [mathematical_research_goal.md](mathematical_research_goal.md). The completed fixed window was **28 October 2026, 15:32:15–23:32:15 UTC**; [completed execution record](execution_window_20261028_8h_b.md). Branch `research/continuation-2026-10-28b` preserves concurrent main at `334618b` and all historical sources.

## Strongest supported results

The inherited exact-target regimes are [near-local](near_local_exact_target_corollary_20261026b.md), [small contrast](small_contrast_holder.md), [stationary d=1](stationary_holder.md), and [affine-phase solutions](research/2026-10-28-window/label_rigidity_affine_phase_holder.md). Their extra hypotheses remain essential.

New independently audited coefficient classes give the exact estimate:

- [Position-independent kernels](research/2026-10-28-continuation/position_independent_exact_holder.md), all dimensions, orders and contrasts, using [finite-jump Fourier smoothing](research/2026-10-28-continuation/coupling_nonlocal_doblin_fourier.md).
- [One affine spacetime argument](research/2026-10-28-continuation/affine_scalar_exact_holder.md), `kappa(a t+b.x,v,w)`, uniformly in a,b. This includes every autonomous d=1 kernel with a time-dependent solution.
- [Normal matrix focal coordinates](research/2026-10-28-continuation/normal_focal_kernel_exact_holder.md), `kappa(t,x+(S-tI)v,w)`, uniformly in real normal S, all dimensions/orders. There is no separate velocity argument. A fixed similarity-condition bound is also allowed with corresponding constant dependence.
- [Lagrangian linear phase coordinates](research/2026-10-28-continuation/lagrangian_phase_kernel_exact_holder.md), `kappa(t,C(x-tv)+Dv,w)`, uniformly over full-row-rank pairs satisfying `CD^T=DC^T`.
- [Accelerated autonomous kernels](research/2026-10-28-continuation/quadratic_phase_uniform_exact_holder.md), `kappa(x1+a t+q t^2/2,v+q t e1,w)`, all dimensions/orders and uniformly over all a,q. The full accelerated velocity is allowed. [Root reconstruction](research/2026-10-28-continuation/quadratic_uniform_root_audit.md) and separate audits pay transformed drift and large-parameter confinement.
- [Controlled transverse acceleration](research/2026-10-28-continuation/vector_acceleration_scale_envelope_holder.md), with an exact all-order parameter envelope and constants depending on its bound. [Porous temporal pasting](research/2026-10-28-continuation/late_porous_temporal_pasting_exact_holder.md) also permits infinitely many affine-phase pieces with a fixed porosity bound.
- [Bounded-degree algebraic interfaces](research/2026-10-28-continuation/late_algebraic_phase_pasting_exact_holder.md): arbitrary affine-phase kernels on components separated by a polynomial in (t,x,v), with constants depending on its fixed total degree. [Independent audit](research/2026-10-28-continuation/algebraic_phase_pasting_independent_audit.md) and [root reconstruction](research/2026-10-28-continuation/algebraic_phase_pasting_root_audit.md) retain the exact raw killed law.
- [Angular/Hilbert logarithmic windows](research/2026-10-28-continuation/row_angular_hilbert_window_holder.md), with constants additionally depending on the fixed approximation budgets.

The additional [source-receiver symmetric regime](research/2026-10-28-continuation/source_receiver_symmetric_known_regime.md) is already covered by the cited Imbert–Silvestre theorem; in particular this includes kernels independent of velocity. It is not a new result of this investigation.

These are qualitative estimates. Their written audits check class-preserving original classical realizations, marked-channel removal and limiting-law interfaces; they are not formal verification. The Fourier arguments use Markov structure before the limit and retain smooth spatial marginals afterward without assuming a Markov limit or phase density.

For unrestricted actual laws, [terminal projection concentration](research/2026-10-28-continuation/source_power_terminal_projection_concentration.md), [spacetime/crossing capacity](research/2026-10-28-continuation/source_spacetime_and_crossing_capacity.md), and [spacetime Fourier decay](research/2026-10-28-continuation/general_closure_spacetime_fourier_decay.md) are proved with scoped audits. None supplies the missing density or crossing-trace estimate.

## Bottleneck and failed shortcuts

[LSP](limiting_spatial_label_partition_20261027a.md) reduces failure to a nontrivial initial tag readable from position almost everywhere along an actual stable kinetic law. **Excluding that arbitrary Borel tag remains the central obligation.**

The [combined Hencl diagnostic](research/2026-10-28-continuation/source_hencl_logarithmic_bv_construction.md) has segregated subcritical-Lp occupations, full spatial support, BV crossing paths and the all-subcouplings logarithmic budget. Even [pure jumps and diffuse mean jump times](research/2026-10-28-continuation/rank_hencl_pure_jump_compensator_obstruction.md) can be retained. Its predictable compensator is atomic; it is not an actual stable law. [Periodic martingale rigidity](research/2026-10-28-continuation/rank_periodic_integrated_martingale_rigidity.md) excludes martingale repairs of those particular marginals.

Actual stable laws can have [purely singular phase occupation with smooth spatial marginals](research/2026-10-28-continuation/row_autonomous_velocity_singularity_smooth_space.md). [Compact-prior information budgets](research/2026-10-28-continuation/row_compact_velocity_no_power_interpolation.md) give no automatic power gain. Raw coefficient complexity, direct transverse alignment and generic density/rank shortcuts have explicit obstructions in the result map.

[Singular phase pencils](research/2026-10-28-continuation/phase_pencil_exact_lower_dimension_embedding.md) contain the unrestricted lower-dimensional problem exactly. The [nonnormal focal reduction](research/2026-10-28-continuation/phase_pencil_nonnormal_full_target_reduction.md) pays the original Borel-kernel interface through a uniform-estimate reduction to individually Lipschitz amplitudes. Extending the focal theorem to these matrices is therefore a substantive open problem. Unrestricted [transverse acceleration](research/2026-10-28-continuation/phase_perpendicular_acceleration_full_target_reduction.md) likewise contains the complete lower-dimensional target.

Next: pay a selected-crossing trace or positive-horizon communication estimate; for the conditional hinge route, prove a [finite real tangential lift](research/2026-10-28-continuation/minty_boundary_nonbinary_tangential_lift.md). A separate [controlled log-radius criterion](research/2026-10-28-continuation/coupling_pair_strict_log_power_equivalence.md) is now equivalent to a smooth power generator barrier, but no arbitrary-contrast profile or singular-rate coupling construction is supplied. [Full Airy geometry with uniform all-threshold inverse gaps still fails weak Sard](research/2026-10-28-continuation/entropy_uniform_threshold_quarter_exponent.md) for each prescribed exponent below1/4, so actual source production must enter. These last routes assume a whole velocity graph and additional occupation premises, which LSP alone does not supply. The earlier 24 declined binary archive pieces remain [parked](numeric_archive_upload_status_20261027a.md).

The eight-hour window ended at23:32:15UTC. The [final handoff](research/2026-10-28-continuation/FINAL_HANDOFF.md) records the strongest results, remaining obligations and next executable action. Final source calculations identify positive finite or continuous defects; they do not prove those defects vanish.
