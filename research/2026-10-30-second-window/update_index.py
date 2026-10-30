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
    "flux_fresh_source_observation_tradeoff.md": ("WRITTEN; REVIEW PENDING", "Finite-variance receiver observation source domination and its source-cap/noise-variance tradeoff. Read exact scope before use."),
    "geometry_bounded_source_uniform_prior.md": ("CHECKED", "Exact 2-W population has globally bounded positive Gaussian self-source, total birth mass<=1, and fixed-factor equivalence to original prior. Nonzero initial data and recent-history row distinction retained."),
    "geometry_recent_entropy_production_lower_bound.md": ("CHECKED CONDITIONAL", "Singular source forces superlogarithmic signed age-integrated commutator plus spatial boundary flux. An at-most-logarithmic upper bound remains missing."),
    "root_coherent_birth_path_entropy.md": ("CHECKED", "One weighted Brownian path observation yields both relative-entropy comparisons to the scalar law for 1<H<1+1/sigma and preserves initial velocity. Positive-age smoothing remains."),
    "geometry_audit_coherent_birth_path_entropy.md": ("SCOPED INDEPENDENT AUDIT", "Independent reconstruction of the entire-path entropy theorem, cutoff and zero-age Brownian-shift conditions; no raw path or label conclusion."),
    "root_audit_local_moments_and_observed_covariance.md": ("SCOPED INDEPENDENT AUDIT", "Reconstructs local moments including the extended range and sharp threshold, and retained-velocity covariance; exact frozen versions listed."),
    "root_audit_uniform_source_and_positive_potential.md": ("SCOPED INDEPENDENT AUDIT", "Reconstructs 2-W source, common-color scope, stable-tail potential and static reaction diagnostic."),
    "root_audit_entropy_production.md": ("SCOPED INDEPENDENT AUDIT", "Reconstructs entropy convergence, order of limits and superlogarithmic production with retained boundary flux."),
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
    "The current results pay a fixed bounded self-source, sharp local velocity moments, "
    "coherent observed-path entropy, and exact source/production identities; no raw-label communication is asserted.\n",
]
for rel in ["README.md", "checkpoint.md", "mathematical_research_goal.md", "execution_window_20261030_second_8h.md", "research/2026-10-30-second-window/SOURCE_INDEX.md"]:
    p = ROOT / rel
    header.append(f"FILE: {rel}\nSOURCE_HASH: {blob(p.read_bytes())}\nSUMMARY: Current authoritative procedure, target/checkpoint, execution record or source navigation; exact linked proofs retain their scopes.\nDEPENDENCIES_AND_OPEN_OBLIGATIONS: The same-law scalar forward identity and actual spatial communication remain open.\nREAD_NEXT: Current index and the exact proof/remaining-obligation sections.\n")
summary_path.write_text("\n".join(header) + "\n---\n\n" + old)
print(json.dumps({"indexed": len(entries), "index_hash": blob((RUN / "SOURCE_INDEX.md").read_bytes()), "target_status": "UNRESOLVED"}))
