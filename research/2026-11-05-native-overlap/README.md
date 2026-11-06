# Native finite-height overlap continuation — 5 November 2026

**Exact target unresolved.** This directory continues the saved investigation
from main commit `8a4de38661f3fbb25ac5ae613f63a1bc90751685`. The authoritative
statement remains [the original launch](../../launch_message.txt), copied
verbatim in [the active checkpoint](../../checkpoint.md).

The new authorized window starts **2026-11-05 20:48:53 UTC**, with fixed
deadline **2026-11-06 06:48:53 UTC**. It is a 10-hour wall-clock cap including
orientation; no claim is made that this duration has already elapsed.

## Results and ongoing work

| Item | Precise status | Evidence |
|---|---|---|
| Merged time–phase barrier (MTP) | Audited auxiliary lemma. The same positive native limits have source `C/(2+t)`, retaining original rows and receivers. The fixed-horizon limiting cumulative source is logarithmic. | [Proof](notes/native_overlap_merged_time_phase_barrier.md); [root independent reconstruction](audits/root_audit_merged_time_phase_barrier.md). |
| Logarithmic near-collision budget (LNC) | Audited auxiliary lemma. The actual fixed-radius NET/RTP receiving ledger controls `int log^+(1/|X_0-X_1|)dt`. Isolated crossings remain possible. | [Proof](notes/root_logarithmic_near_collision_budget.md); [independent audit](audits/receiving_geometry_audit_logarithmic_near_collision.md). |
| Simultaneous minimum fibers (GMT) | Audited auxiliary lemma. Common-time minima have the original receiver budget; the full limiting defect measure retains singular downward losses. | [Proof](notes/native_overlap_global_minimum_time_budget.md); [root audit](audits/root_audit_global_minimum_time_budget.md). |
| Scaled power confinement (SPC) | Audited auxiliary barrier. Natural-scale minimum confinement initially retains a logarithmic factor. | [Proof](notes/native_overlap_scaled_power_confinement.md); [root audit](audits/root_audit_scaled_power_confinement.md). |
| Good blocks and relative envelopes (GBR) | Audited auxiliary lemma. Arbitrarily late fixed blocks have bounded minimum defect and bounded actual selected-path height above the minima. | [Proof](notes/receiving_geometry_good_blocks_relative_envelopes.md); [independent audit](audits/native_overlap_audit_good_blocks_relative_envelopes.md). |
| Coercive minimum location (CML) | Audited auxiliary lemma. The negative barrier transport pays the minima's natural-scale positions and velocities at common good times, and supplies one common receiving ball. | [Proof](notes/receiving_geometry_coercive_minimum_location.md); [root audit](audits/root_audit_coercive_minimum_location.md). |
| Mass dilation and exact separation (MDS) | Audited auxiliary lemma. Subtracting the exact scalar barrier gives an arbitrarily small upper growth coefficient for shifted minima; retained barrier credit strengthens physical separation. The kinetic rescaling debit remains. | [Proof](notes/native_overlap_mass_dilation_exact_separation.md); [root audit](audits/root_audit_mass_dilation_exact_separation.md). |
| Fixed coarse observation (KJC) | Audited family-specific upper bound. Adding one fixed freely transported Gaussian velocity observation makes the entire KJN family’s logarithmic loss uniformly summable; the exact shell resonance is retained. | [Proof](notes/krylov_jump_fixed_coarse_observation_bound.md); [root reconstruction](audits/root_audit_fixed_coarse_observation_bound.md). |
| Actual-law covariance challenge (KJN) | Audited method obstruction. Actual full-tail laws with one common smooth density defeat the specified fine-Gaussian covariance telescope. No coarse-observation or target counterexample follows. | [Proof](notes/krylov_jump_actual_forward_null_telescope_obstruction.md); [independent audit](audits/kjn_independent_audit.md). |
| Exact-time finite projection density (NFD), with tilted plane reach (TPR) | Audited source-sensitive propagation. Every positive-time finite projection is dense; uniform radius-r approximation costs height O(r^(-(d+sigma))). No fixed finite-level interior or overlap follows. | [NFD](notes/receiving_geometry_dense_finite_spatial_projections.md), [audit](audits/root_audit_dense_finite_spatial_projections.md); [TPR](notes/native_overlap_tilted_minimum_plane_reach.md), [audit](audits/receiving_pressure_audit_tilted_plane_reach.md). |
| Brownian autonomous smoothing and proximal wall (BMS/PWS) | Audited proper-class smoothing and obstruction. Brownian time integration smooths a strictly increasing scalar autonomous graph. Spatial feedback can preserve disjoint occupations with full finite fibers and all-moment budgets; the wall violates the original source at incoming receivers. | [BMS](notes/native_overlap_brownian_autonomous_monotone_smoothing.md), [audit](audits/receiving_pressure_audit_brownian_monotone_smoothing.md); [PWS](notes/native_overlap_proximal_wall_source_obstruction.md), [audit](audits/receiving_pressure_audit_proximal_wall.md). |
| Gibbs pressure and Gaussian-center cofactors (GSP/GCF) | Audited exact identities. Signed means convert to positive center weights plus true center faces; the third flux reconstructs an unpaid transformed center drift. Essential source caps do not automatically hold on one prescribed contact path. | [GSP](notes/receiving_geometry_gibbs_spacetime_pressure_ledger.md), [audit](audits/native_overlap_audit_gibbs_pressure_and_free_transport.md); [GCF](notes/receiving_geometry_gibbs_center_cofactor_balance.md), [audit](audits/kjn_audit_gibbs_center_cofactor_balance.md). |
| Free-transport Gibbs calibration (FGR) | Audited. Instantaneous Gibbs expansion can be arbitrarily large with zero receiving transport gap and bounded source. The integrated signed Jacobian remains small. | [Proof](notes/receiving_geometry_free_transport_gibbs_rate_calibration.md); [audit](audits/native_overlap_audit_gibbs_pressure_and_free_transport.md). |
| Coarse fractional criterion and upper-core cost (KCR/UCD) | Audited sufficient criterion, including an actual singular-phase proper class. Literal OEG laws satisfy it at fixed core radius with polynomial cost r^(-d(sigma+2)(p-1)); the uniform core limit is unpaid. | [KCR](notes/krylov_jump_coarse_fractional_smoothing_criterion.md), [audit](audits/root_audit_coarse_fractional_smoothing_criterion.md); [UCD](notes/krylov_jump_upper_core_density_cost.md), [audit](audits/root_audit_phase_gain_and_upper_core_density.md). |
| Kinetic curve and small-power tests (KPG/KCT/KSE) | Audited interface tests. Kinematics, ordinary projection concentration and Fourier decay do not pay the coarse telescope without actual forward dynamics. Varying p towards one does not give entropy or uniform integrability from the recorded bounds. | [KPG](notes/krylov_jump_phase_gain_calibration.md), [audit](audits/root_audit_phase_gain_and_upper_core_density.md); [KCT](notes/krylov_jump_coarse_kinetic_curve_obstruction.md), [audit](audits/root_audit_coarse_curve_telescope.md); [KSE](notes/krylov_jump_small_power_entropy_factor_ledger.md), [audit](audits/root_audit_small_power_entropy_factor.md). |

| Time-dependent Brownian convex overlap (TMO/BCO/BTA) | Audited proper-class common-component theorems, all dimensions. Deterministic time-dependent proximal receiver profiles need only a time-integrated L1 seed; a positive Monge–Ampere remainder controls large-seed times. Evolving-position feedback remains open. | [TMO](notes/root_time_dependent_monotone_overlap.md), [audit](audits/native_overlap_audit_time_dependent_monotone_overlap.md); [BCO](notes/root_multidimensional_brownian_monotone_overlap.md), [audit](audits/kjn_audit_multidimensional_brownian_monotone_overlap.md); [BTA](notes/root_brownian_overlap_time_integrated_receiver_seed.md), [audit](audits/native_overlap_audit_time_integrated_receiver_brownian_overlap.md). |
| Native Gaussian Bregman work (NBG) | Audited actual selected-scheme curvature budget. Retaining the convex center remainder gives uniform positive work on the same diagonal and weak work-measure limits. No rough occupation-times-Hessian identification. | [Proof](notes/root_native_gaussian_bregman_budget.md); [audit](audits/receiving_pressure_audit_gaussian_bregman_budget.md). |
| Legendre receiver seed and fan debit (GSE) | Audited native seed geometry and necessary signed debit. Two actual-source ballistic fans arrive at common endpoints; complementarity forces positive collision-and-mixed-covariance debit. Its upper payment is open. | [Proof](notes/receiving_geometry_legendre_seed_and_fan_debit.md); [audit](audits/root_audit_legendre_seed_and_fan_debit.md). |
| Actual noisy-observation posterior (NVP) | Audited conditional/submeasure posterior slab concentration, pair energies and covariance tails at natural kinetic scales, including full fixed-coarse KCR observation. The scale vanishes with spatial blur; exact-position conditioning remains open. | [Proof](notes/krylov_actual_natural_observation_posterior.md); [audit](audits/root_audit_actual_natural_observation_posterior.md). |

| Common native profile and center label geometry (NUP/NCL/NCS) | Audited actual scheme. One positive profile retains Gamma(W)/alpha and Bregman work; sharp finite-height separation bounds center-label BV. Actual fresh-Gaussian conditional color variance has vanishing time integral, without a conditional center density. | [NUP](notes/native_overlap_union_profile_energy_ledger.md), [audit](audits/root_audit_union_profile_energy_ledger.md); [NCL](notes/root_native_center_label_variation.md), [audit](audits/native_overlap_audit_center_label_variation.md); [NCS](notes/root_native_center_step_color_variance.md), [audit](audits/native_overlap_audit_center_step_color_variance.md). |
| Strong current-color time compactness (NTC) | Audited actual-law logarithmic lag modulus and strong L1 tightness. The retained limit is binary; rapid time mixing is controlled. Genuine changes and initial-label retention remain open. | [Proof](notes/native_overlap_temporal_color_compactness.md); [audit](audits/root_audit_temporal_color_compactness.md). |
| Stopped work moments and scalar ordered fan (NWM/SOP) | Audited conditional restart/factorial/exponential work bounds and identical realized/compensator limits; compatible actual scalar Euler ordering. Neither controls endpoint feedback amplification or common image. | [NWM](notes/receiving_geometry_stopped_bregman_work_moments.md), [audit](audits/root_audit_stopped_bregman_work_moments.md); [SOP](notes/native_overlap_scalar_ordered_proximal_fan.md), [audit](audits/root_audit_scalar_ordered_proximal_fan.md). |
| Entropy sublevel localization and signed face test (ESC/GAV) | Audited pointwise confinement of covariance, mean and inverse center. Absolute spacetime center-face variation can nevertheless diverge under bounded actual sources for sigma<1/2; signed total remains bounded. | [ESC](notes/receiving_geometry_entropy_sublevel_center_compactness.md), [audit](audits/root_audit_entropy_sublevel_center_compactness.md); [GAV](notes/receiving_geometry_spacetime_center_face_variation.md), [audit](audits/root_audit_spacetime_center_face_variation.md). |
| Refined posterior and exact projected/phase costs (NVR/NPI/NFI) | Audited stronger conditional exponents, projected Lp cost rho^(-2d(p-1)), entropy coefficient 2d and legitimate fine-phase coefficient 3d. These bounds still do not satisfy KCR or replace FHB's adverse information. | [NVR](notes/krylov_actual_short_history_posterior_refinement.md), [NPI](notes/krylov_actual_matched_scale_projected_integrability.md), [NFI](notes/krylov_actual_projected_gain_entropy_interface.md); [NPI audit](audits/root_audit_matched_scale_projected_integrability.md), [refinement/interface audit](audits/root_audit_posterior_refinement_and_entropy_interface.md). |

## Current bottleneck

Prove a source-controlled **finite-height spatial overlap** of the two native
lower-contact projections. The inherited FLR/CFE/FCE chain supplies separated
finite sublevels, actual receiving fibers, and separate contacts. MTP improves
the source cost; it does not fill the spatial gap.

NFD now excludes open spatial walls. The next concrete action is to use the
full native source at off-contact receivers across a near-collision region,
or to pay the finite-center face and drift in GCF. Repeated isolated crossings
and dense finite projections alone do not force interaction. NBG now adds an actual adaptive-curvature budget, while GSE identifies the
precise positive signed debit that needs an upper bound. The actual-law
alternative tests the matched-scale NVP covariance tail in PWI and KCR,
retaining its deterioration as spatial blur vanishes.

Published milestones are `b93ceaa`, `959cde9`, `73db292` and `d697a3e`; the
complete milestone-two tree catalog was published as `6d33790`. The fifth
audited mathematical milestone is being published on this same branch.
This is continuing research, not an end-of-window handoff.

## Preserved limits and provenance

Do not infer coverage from endpoint tubes, assign a selected budget to every
convexified path, or pass to infinitely accurate steering with divergent
height. ODS's exponential deleted-tail potential survives the new logarithmic
source estimate. Historical paths remain unchanged. Exact starting navigation
is preserved in `initial_README.md`, `initial_SUMMARY.md`, and
`initial_checkpoint.md`; the new short source index records reviewed versions.
