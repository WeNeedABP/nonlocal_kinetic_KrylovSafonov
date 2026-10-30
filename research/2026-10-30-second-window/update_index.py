"""Refresh this run's concise source index and publication manifest."""
from pathlib import Path
import hashlib
import json

ROOT = Path(__file__).resolve().parents[2]
RUN = ROOT / "research/2026-10-30-second-window"

def blob(data):
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()

summaries = {
    "initial_checkpoint.md": ("HISTORICAL", "Exact previous-window checkpoint preserved before this run; its expired timing is not the current authorization."),
    "initial_overview.md": ("HISTORICAL", "Previous root overview preserved before updating the active window."),
    "age_local_velocity_moments.md": ("CHECKED", "Actual upper-stable even laws have local spacetime |v|^p moments for p<1+sigma with the stated initial/source moments; exact local second moment for sigma>1. No zero-blur variance rate."),
    "age_local_moment_threshold.md": ("CHECKED", "Additive stable isolated impulses show the local moment threshold p=1+sigma is sharp, including Gaussian initial velocity. Not a target counterexample."),
    "flux_velocity_observation_covariance.md": ("CHECKED", "Retained finite-variance velocity observation pays the transport covariance without original velocity moments. Keeping the observed velocity is essential."),
    "flux_dominated_source_positive_potential.md": ("CHECKED", "In d=1 a Bessel-plus-stable-tail probability potential has scalar-positive collision and a signed source dominated by the same phase potential. Exact modified transport retained; observation variance is infinite."),
    "flux_potential_reaction_counterdiagnostic.md": ("CHECKED", "For sigma<1 coefficient bounds and zero reaction mass admit a static singular auxiliary system. It is not an original stable law; exact source functional is required."),
    "flux_fresh_source_observation_tradeoff.md": ("CHECKED", "Finite-variance receiver observation source domination and the exact source-cap/noise-variance tradeoff; not a general obstruction to signed source estimates."),
    "geometry_bounded_source_uniform_prior.md": ("CHECKED", "Exact 2-W population has globally bounded positive Gaussian self-source, total birth mass<=1, and fixed-factor equivalence to original prior. Nonzero initial data and recent-history row distinction retained."),
    "geometry_recent_entropy_production_lower_bound.md": ("CHECKED CONDITIONAL", "Singular source forces superlogarithmic signed age-integrated commutator plus spatial boundary flux. An at-most-logarithmic upper bound remains missing."),
    "root_coherent_birth_path_entropy.md": ("CHECKED", "One weighted Brownian path observation yields both relative-entropy comparisons to the scalar law for 1<H<1+1/sigma and preserves initial velocity. Positive-age smoothing remains."),
    "geometry_audit_coherent_birth_path_entropy.md": ("SCOPED INDEPENDENT AUDIT", "Independent reconstruction of the entire-path entropy theorem, cutoff and zero-age Brownian-shift conditions; no raw path or label conclusion."),
    "root_audit_local_moments_and_observed_covariance.md": ("SCOPED INDEPENDENT AUDIT", "Reconstructs local moments including the extended range and sharp threshold, and retained-velocity covariance; exact frozen versions listed."),
    "root_audit_uniform_source_and_positive_potential.md": ("SCOPED INDEPENDENT AUDIT", "Reconstructs 2-W source, common-color scope, stable-tail potential and static reaction diagnostic."),
    "root_audit_entropy_production.md": ("SCOPED INDEPENDENT AUDIT", "Reconstructs entropy convergence, order of limits and superlogarithmic production with retained boundary flux."),
    "root_critical_logarithmic_path_observation.md": ("CHECKED", "General coherent path comparison and sharp first logarithmic threshold for this observation protocol; additive laws have mutually singular observed paths at/below threshold, also after bounded-jump conditioning. Not a target disproof."),
    "age_audit_critical_logarithmic_observation.md": ("SCOPED INDEPENDENT AUDIT", "Reconstructs the critical path comparison, four-time independent filters, stable-tail Hellinger endpoint, and bounded-jump corollary at the exact listed Git blobs."),
    "geometry_global_moment_source_reduction.md": ("CHECKED", "Actual bounded-jump source reduction retains the spatial bit, global moments, bounded self-source, postbirth coverage and a variable full-rank receiving matrix; pays EPD spatial exhaustion at every order."),
    "age_short_cohort_transport_debit.md": ("CHECKED", "For sigma>1 centered linear tests pay short-cohort local second moments, improving the transport covariance coefficient. Spatial Fisher information remains unpaid."),
    "age_logarithmic_transport_covariance.md": ("CHECKED", "GMS exponential original velocity moments give an O(log^2(1/h)) recent-cohort covariance debit through any common observation; no zero-blur gradient payment."),
    "flux_observed_collision_entropy_bound.md": ("CHECKED", "Signed different-row collision cost C R^(-sigma) with no entropy or age-cap factor; retains common-row dissipation, smooth truncated logarithm and favorable observation-scale sign."),
    "flux_observed_birth_entropy_bound.md": ("CHECKED", "Fixed-scale receiving-source entropy from base domination and logarithmic moments; exact Shannon conditional-velocity subtraction retains signed source and avoids undefined divergent differences."),
    "age_finite_variance_observation_scale.md": ("CHECKED", "Explicit rational probability observation has finite variance, bounded log scores and a positive independent-increment scale evolution, making VOC/OCE compatible."),
    "flux_audit_finite_variance_scale.md": ("SCOPED INDEPENDENT AUDIT", "Reconstructs the rational observation's positive scale generator, variance, construction from zero scale and simultaneous covariance/collision scope."),
    "flux_isotropic_observation_marked_channel.md": ("CHECKED", "All-dimensional isotropic rational observation with positive radial scale generator, exact stable-dominated finite jump channel and compact GMS matched alternative."),
    "age_audit_isotropic_observation.md": ("SCOPED INDEPENDENT AUDIT", "Reconstructs radial constants, second moment, positive scale generator, stable channel domination and conditional common additive component."),
    "geometry_quantitative_old_birth_coverage.md": ("CHECKED", "Actual lower jump intensity gives stretched-exponential inverse old-cohort densities; entropy changes to a fixed old prior cost only additive log(D+C). Fixed positive age is essential."),
    "age_averaged_count_source.md": ("CHECKED", "Averaged actual counting source has uniformly comparable population, exponential qA moment, uniform matched-scale source entropy and exact raw recent-cohort entropy. Changing source scale remains explicit."),
    "root_averaged_source_exact_cohort_entropy.md": ("CHECKED", "Independent exact averaged-source/cohort reconstruction and raw entropy C+log(1+1/(qh)); path-space fixed-rate lower bound. A changing-source diagonal does not close fixed-source RSE."),
    "age_audit_exact_counting_entropy.md": ("SCOPED INDEPENDENT AUDIT", "Reconstructs exact recent weights, conditional expectation, raw upper entropy and fixed-rate path-space lower bound; no lower bound after arbitrary observation."),
    "root_audit_source_moments_and_observed_entropy.md": ("SCOPED INDEPENDENT AUDIT", "Complete reconstruction of GMS/SCD/LTC/OCE/OBE/FOT/FVO, with QOC/ACS/IMO extension; freezes exact sources and unblurred spatial obligations."),
    "geometry_fixed_source_log_cancellation_obstruction.md": ("CHECKED DIAGNOSTIC", "Actual phase-singular fixed-source law forces divergent separate conditional-source production; the full conditional subtraction remains possible and the target is not refuted."),
    "root_hyperplane_source_entropy_cancellation.md": ("CHECKED", "Hyperplane source ratio cancels the velocity-scale logarithm; uniform full positive birth entropy and a fixed-age base-observation passage, without a joint-scale rate."),
    "flux_audit_hyperplane_source_cancellation.md": ("SCOPED INDEPENDENT AUDIT", "Reconstructs hyperplane tail cancellation, bounded normal-density log integral, whole-prior source bound and ordered observation limit."),
    "geometry_recent_coverage_on_retained_source_set.md": ("CHECKED", "Actual lower annular jump activity gives positive recent coverage on a fixed retained all-mark source set, as spacetime measures; no quantitative lower bound or transverse-source extension."),
    "age_audit_recent_source_coverage.md": ("SCOPED INDEPENDENT AUDIT", "Reconstructs the left-density, predictable count and fixed-cohort coverage argument with its spacetime scope."),
    "geometry_compact_source_entropy_vanishing.md": ("CHECKED", "Compact Lusin hyperplane graph gives recent carrier mass tending to zero; a uniform small exponential envelope makes positive birth entropy vanish and the full source logarithm tend to minus infinity."),
    "age_audit_compact_source_entropy.md": ("SCOPED INDEPENDENT AUDIT", "Reconstructs compact graph escape, small exponential moments, exact source entropy signs and fixed-parameter observation passage."),
    "age_transverse_source_linear_escape.md": ("CHECKED", "One fixed actual bounded transverse source has a uniform receiving matrix and recent carrier mass at most C h; logarithmic and small-power birth costs divided by age are integrable."),
    "geometry_audit_transverse_source_escape.md": ("SCOPED INDEPENDENT AUDIT", "Reconstructs actual transverse source, compact normal continuity, stable maximal estimate and occupancy rather than hitting-time argument."),
    "root_small_power_collision_and_age_damping.md": ("CHECKED", "A fixed structural p>1 absorbs different-row observed collision into inverse-age damping; transverse source and weighted zero-age trace are paid, spatial transport remains."),
    "geometry_audit_small_power_collision.md": ("SCOPED INDEPENDENT AUDIT", "Reconstructs centered small-power estimates, common-row sign, damping and source passage; includes an integrated Holder tail refinement."),
    "geometry_weighted_power_production_requirement.md": ("CHECKED CONDITIONAL", "Exact ordered production gate: I(b)/b^(p/2) tends to infinity for a singular transverse source; the sufficient bounded upper estimate remains open."),
    "age_conditional_entropy_positive_current.md": ("CHECKED", "Positive conditional-entropy kinetic current plus an integrably small observation error; Gaussian error cancels exactly, but no singular trace sign is inferred."),
    "flux_audit_conditional_entropy_current.md": ("SCOPED INDEPENDENT AUDIT", "Reconstructs the current algebra, cap/variance bound, exact Gaussian cancellation and IMO Stein correction."),
    "age_negative_conditional_current_trace.md": ("CHECKED DIAGNOSTIC", "Explicit finite free-flight entropy current has a negative singular trace despite agreeing old/recent conditional velocities on that carrier; no stable lower bound or target counterexample."),
    "flux_small_mark_matrix_entropy_reduction.md": ("CHECKED", "Actual small marks reduce to elliptic finite posterior matrices with a centered fourth-order pointwise error; exact IMO current remains and no HZS rectangle follows automatically."),
    "age_power_coefficient_heat_potentials.md": ("CHECKED", "Recent and old relative-power coefficient heat potentials, their unequal small-power coercivities, and exact physical diffusion formula; spatial Fisher information remains unpaid."),
    "age_old_coefficient_linear_heat_identity.md": ("CHECKED AUXILIARY IDENTITY", "Linear old-coefficient potential retains an O(p-1) endpoint and O((p-1)^2) Fisher term; signed finite directions and actual covariance faces retained, no corner bound."),
    "flux_gaussian_small_heavy_observation.md": ("CHECKED", "Gaussian plus small infinitely divisible polynomial tail has proved global kernel/score bounds, absorbable collision and shifted Taylor costs, integrable fixed transverse source, and small heavy-current remainder."),
    "flux_kinetic_ou_observation_exact_current.md": ("CHECKED", "Positive finite-variance full-phase OU observation has global polynomial scores and an exact standard kinetic current; its unavoidable joint position blur has no proved source budget."),
    "geometry_audit_kinetic_ou_observation.md": ("SCOPED INDEPENDENT AUDIT", "Reconstructs stationary OU kernel tails, Fourier regularity, positive lower core, dilation factors and exact current signs; joint source estimate remains open."),
    "flux_actual_finite_activity_joint_source_obstruction.md": ("CHECKED DIAGNOSTIC", "Actual even compound-Poisson source has zero raw carrier mass but divergent source entropy under product/GHO/KOU joint blur. Lacks stable lower bound; not a target counterexample."),
    "root_audit_singular_source_and_power_interfaces.md": ("SCOPED INDEPENDENT AUDIT", "Frozen independent reconstruction of phase diagnostic, recent coverage, compact and transverse source, entropy current/trace, power collision, small marks and heat potentials."),
    "root_audit_gaussian_bridge_and_power_requirement.md": ("SCOPED INDEPENDENT AUDIT", "Reconstructs Gaussian-heavy kernel/source/current and corrected shifted Taylor remainder, linear covariance potentials, exact weighted power gate and actual joint-source obstruction."),
    "update_index.py": ("EXECUTED UTILITY", "Generates exact Git-blob hashes for this run's research artifacts and refreshes current summary navigation."),
}

summaries.update({'age_positive_matrix_covariance_flux.md': ('CHECKED AUXILIARY IDENTITY', 'Positive matrix covariance flux, favorable lower Loewner faces, finite upper-face bound and exact kinetic covariance drift; no raw corner or assembled rectangle.'), 'age_hao_zhang_primary_rectangle_reconstruction.md': ('CHECKED PRIMARY RECONSTRUCTION', 'Exact local-Brownian amplitude rectangle, fixed-label difference telescope, physical traces and absolute fine edge reconstructed from the primary source; nonlocal extension not asserted.'), 'age_gaussian_relative_amplitude_edge_obstruction.md': ('CHECKED DIAGNOSTIC', 'Compact rare/common mixture defeats even the amplitude-averaged relative Gaussian edge; velocity-only heavy tails do not repair full-phase comparison.'), 'age_smaller_lag_relative_power_absorption.md': ('CHECKED CONDITIONAL LEMMA', 'Smaller-lag data processing and the fixed-age cap close an E(epsilon)<=I+q E(c epsilon) recursion, if a complete physical rectangle supplies it.'), 'flux_sheared_observation_entropy_limit.md': ('CHECKED DIAGNOSTIC', 'Freely sheared coarse noise can reveal latent velocity in the fine limit; fixed-background approximate-identity entropy convergence remains valid.'), 'flux_fine_scale_rectangle_hardy_debit.md': ('CHECKED BOOKKEEPING', 'Shrinking the Taylor cutoff pays its delta²/tau error but leaves tail and changing-label Hardy terms; fixed coarse velocity UI would still suffice for source contradiction.'), 'geometry_relative_power_transport_covariance.md': ('CHECKED', 'Higher observation moments improve the relative-power transport coefficient to R² h^(-2p/q)H; retained spatial Fisher/source limit remains unpaid.'), 'root_scale_dependent_matrix_telescope_obstruction.md': ('CHECKED DIAGNOSTIC', 'One full elliptic shell row has bounded normalized matrix derivative but a divergent amplitude-difference telescope with bounded fine entropy. Static prior, not actual occupation.'), 'root_all_dimensional_gaussian_tilt_clock.md': ('CHECKED', 'Bounded Gaussian-tilt martingale bridges and scalar clock-tail transport represent every full stable row in all dimensions; finite-cutoff inverse replicas. SLC separately pays actual infinite activity.'), 'clock_same_law_infinite_activity_lift.md': ('CHECKED ACTUAL-LAW THEOREM', 'Progressive marking, causal conditional disintegration and exact Palm insertion give infinite-activity replicas preserving complete original canonical laws; no common-position smoothing.'), 'root_common_clock_joint_kernel_and_energy.md': ('CHECKED', 'Explicit full Nd-dimensional stable density bounds, heterogeneous same-law clock coupling and conditional velocity pair energies; physical-position conditioning remains separate.'), 'geometry_kinetic_replica_inverse_energy.md': ('CHECKED', 'Smooth all-order kinetic inverse potential, quantitative bridge annulus and exact transport absorption; actual extension supplied separately by SLC, no spatial UI.'), 'geometry_full_replica_spatial_crossing.md': ('CHECKED', 'Full-dimensional radial corrector pays all-position convex crossing integral and conditional spatial pair energy; exponent is insufficient for Lebesgue UI.'), 'clock_operational_bridge_and_endpoint_bounds.md': ('CHECKED', 'Actual jumps filled by uniformly elliptic operational martingale bridges; determinant Gaussian barrier yields physical endpoint concentration and exact base Palm identity, without kinetic-time substitution.'), 'geometry_bounded_pressure_flux_and_killing_obstruction.md': ('CHECKED DIAGNOSTIC', 'Bounded support pays third pressure flux, but actual hard killing produces unbounded positive determinant-entropy reaction; zero-heat trace remains unpaid.'), 'geometry_projective_matrix_positive_reaction.md': ('CHECKED', 'Globally bounded projective matrix and flux retain exact affine-hyperplane detection and positive full-rank collision reaction with bounded loss; no singular trace restriction.'), 'geometry_projective_matrix_scaling_current.md': ('AUTHOR DERIVATION; AUDIT PENDING', 'Scale-resolved projective moment current and r^(-sigma) source/loss, with integrable center identities; complete determinant trace remains open.'), 'geometry_weighted_replica_spatial_crossing.md': ('AUTHOR DERIVATION; AUDIT PENDING', 'Weighted inverse-spread extension of full-replica crossing; inspect exact source and dimension restrictions before use.'), 'geometry_singular_crossing_and_kinetic_potential.md': ('AUTHOR DERIVATION; AUDIT PENDING', 'New singular spatial-test/kinetic-potential diagnostic; inspect exact statement and scope before use.'), 'age_audit_sheared_observation_limit.md': ('SCOPED INDEPENDENT AUDIT', 'Frozen-source independent mathematical reconstruction; the exact reviewed hashes, verdict and scope are listed in the file.'), 'geometry_audit_gaussian_tilt_clock.md': ('SCOPED INDEPENDENT AUDIT', 'Frozen-source independent mathematical reconstruction; the exact reviewed hashes, verdict and scope are listed in the file.'), 'geometry_audit_joint_clock_kernel_and_spatial_crossing.md': ('SCOPED INDEPENDENT AUDIT', 'Frozen-source independent mathematical reconstruction; the exact reviewed hashes, verdict and scope are listed in the file.'), 'flux_audit_scale_matrix_telescope.md': ('SCOPED INDEPENDENT AUDIT', 'Frozen-source independent mathematical reconstruction; the exact reviewed hashes, verdict and scope are listed in the file.'), 'geometry_audit_same_law_clock_lift.md': ('SCOPED INDEPENDENT AUDIT', 'Frozen-source independent mathematical reconstruction; the exact reviewed hashes, verdict and scope are listed in the file.'), 'root_audit_projective_reaction_and_pressure_killing.md': ('SCOPED INDEPENDENT AUDIT', 'Frozen-source independent mathematical reconstruction; the exact reviewed hashes, verdict and scope are listed in the file.'), 'root_audit_actual_clock_and_kinetic_energy.md': ('SCOPED INDEPENDENT AUDIT', 'Frozen-source independent mathematical reconstruction; the exact reviewed hashes, verdict and scope are listed in the file.'), 'root_audit_covariance_rectangle_and_relative_edges.md': ('SCOPED INDEPENDENT AUDIT', 'Frozen-source independent mathematical reconstruction; the exact reviewed hashes, verdict and scope are listed in the file.'), 'flux_audit_gaussian_relative_amplitude.md': ('SCOPED INDEPENDENT AUDIT', 'Frozen-source independent mathematical reconstruction; the exact reviewed hashes, verdict and scope are listed in the file.'), 'flux_audit_smaller_lag_absorption.md': ('SCOPED INDEPENDENT AUDIT', 'Frozen-source independent mathematical reconstruction; the exact reviewed hashes, verdict and scope are listed in the file.')})

entries = []
for p in sorted(RUN.iterdir()):
    if not p.is_file() or p.name in {"SOURCE_INDEX.md", "manifest.json"}:
        continue
    status, summary = summaries.get(p.name, ("WRITTEN; STATUS IN SOURCE", "New current-run artifact; inspect its exact statement, source dependencies and review status."))
    entries.append({"path": str(p.relative_to(ROOT)), "sha": blob(p.read_bytes()), "bytes": p.stat().st_size, "status": status, "summary": summary})

parts = [
    "# Source and result index — second 30 October 2026 window\n",
    "Target v1 remains UNRESOLVED. Fixed window: 2026-10-30T14:32:40Z to 22:32:40Z. "
    "Exact target: ../../launch_message.txt and ../../checkpoint.md. "
    "CHECKED denotes the indicated written mathematical reconstruction, not formal verification. "
    "Hashes identify the exact current source bytes; frozen audit hashes may refer to an earlier explicitly retained review scope.\n",
]
for e in entries:
    parts.append(f"FILE: {e['path']}\nSOURCE_HASH: {e['sha']}\nSTATUS: {e['status']}\nSUMMARY: {e['summary']}\nDEPENDENCIES_AND_OPEN_OBLIGATIONS: Exact source and audit govern; unrestricted spatial communication and same-law scalar-forward closure remain open.\nREAD_NEXT: Statement, proof, scope and final remaining-obligation section.\n")
(RUN / "SOURCE_INDEX.md").write_text("\n".join(parts))

manifest = {
    "repository": "lukasniebel/nonlocal_kinetic_KrylovSafonov",
    "branch": "main",
    "recovered_head": "6dfe5ae886692242db39612787ae69063262c6ec",
    "observed_start": "2026-10-30T14:32:40Z",
    "fixed_deadline": "2026-10-30T22:32:40Z",
    "target_status": "UNRESOLVED",
    "entries": entries,
}
(RUN / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")

summary_path = ROOT / "SUMMARY.md"
old = summary_path.read_text()
marker = "# Completed continuation — 30 October 2026"
if marker in old:
    old = old[old.index(marker):]
header = [
    "# Active second continuation — 30 October 2026\n",
    "NEW fixed eight-hour window: **2026-10-30T14:32:40Z to 22:32:40Z**. "
    "The unrestricted target remains **UNRESOLVED**. Read [checkpoint.md](checkpoint.md), "
    "[current source/result index](research/2026-10-30-second-window/SOURCE_INDEX.md), and the "
    "[execution record](execution_window_20261030_second_8h.md). "
    "The current results include an exact same-law infinite-activity Gaussian-tilt clock, actual replica "
    "and operational-bridge nonconcentration estimates, fixed transverse-source entropy and power damping, "
    "and precisely audited covariance/relative-edge interfaces. WPP states the unblurred transport gate; "
    "bounded positive matrix production and projected clock averaging remain under investigation. "
    "The unrestricted spatial production and raw-label communication remain open.\n",
]
for rel in ["README.md", "checkpoint.md", "mathematical_research_goal.md", "execution_window_20261030_second_8h.md", "research/2026-10-30-second-window/SOURCE_INDEX.md"]:
    p = ROOT / rel
    header.append(f"FILE: {rel}\nSOURCE_HASH: {blob(p.read_bytes())}\nSUMMARY: Current authoritative procedure, target/checkpoint, execution record or source navigation; exact linked proofs retain their scopes.\nDEPENDENCIES_AND_OPEN_OBLIGATIONS: The same-law scalar forward identity and actual spatial communication remain open.\nREAD_NEXT: Current index and the exact proof/remaining-obligation sections.\n")
summary_path.write_text("\n".join(header) + "\n---\n\n" + old)
print(json.dumps({"indexed": len(entries), "index_hash": blob((RUN / "SOURCE_INDEX.md").read_bytes()), "target_status": "UNRESOLVED"}))
