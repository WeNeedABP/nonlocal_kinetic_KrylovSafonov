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
    "geometry_fixed_source_log_cancellation_obstruction.md": ("WRITTEN; REVIEW PENDING", "Actual phase-singular fixed-source diagnostic testing unconditional conditional-source cancellation. Full phase-minus-conditional-velocity identity is not ruled out."),
    "update_index.py": ("EXECUTED UTILITY", "Generates exact Git-blob hashes for this run's research artifacts and refreshes current summary navigation."),
}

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
    "The current results pay all-order actual source/moment interfaces, compatible observed collision/covariance, "
    "fixed-scale source entropy, quantitative old-prior transfer, and exact raw counting-cohort entropy. "
    "The fixed-source unblurred spatial production and raw-label communication remain open.\n",
]
for rel in ["README.md", "checkpoint.md", "mathematical_research_goal.md", "execution_window_20261030_second_8h.md", "research/2026-10-30-second-window/SOURCE_INDEX.md"]:
    p = ROOT / rel
    header.append(f"FILE: {rel}\nSOURCE_HASH: {blob(p.read_bytes())}\nSUMMARY: Current authoritative procedure, target/checkpoint, execution record or source navigation; exact linked proofs retain their scopes.\nDEPENDENCIES_AND_OPEN_OBLIGATIONS: The same-law scalar forward identity and actual spatial communication remain open.\nREAD_NEXT: Current index and the exact proof/remaining-obligation sections.\n")
summary_path.write_text("\n".join(header) + "\n---\n\n" + old)
print(json.dumps({"indexed": len(entries), "index_hash": blob((RUN / "SOURCE_INDEX.md").read_bytes()), "target_status": "UNRESOLVED"}))
