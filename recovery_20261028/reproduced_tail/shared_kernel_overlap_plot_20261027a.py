"""Reproduce the shared-kernel diagnostic figure and exact run index."""
from pathlib import Path
import json
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
rows = []
for path in sorted(ROOT.glob("shared_overlap*.json")):
    run = json.loads(path.read_text())
    if not {"config", "final", "grid", "history"}.issubset(run):
        continue
    hist = run["history"]
    rows.append({
        "file": path.name, "config": run["config"], "grid": run["grid"],
        "baseline": run["baseline"], "final": run["final"],
        "wall_seconds": run["wall_seconds"],
        "iterations_completed": len(hist),
        "maximum_forward_backward_error": max(
            (r.get("forward_backward_error", 0.) for r in hist), default=0.),
        "minimum_fixed_decoder_policy_gain": min(
            (r.get("policy_gain_with_fixed_decoder", 0.) for r in hist), default=0.),
        "minimum_decoder_gain": min(
            (r.get("decoder_gain", 0.) for r in hist), default=0.),
    })
(ROOT / "shared_kernel_overlap_summary_20261027a.json").write_text(
    json.dumps({"scope": "Finite atomic Markov-chain diagnostic; no continuum certificate.",
                "runs": rows}, indent=2) + "\n")

stem = "shared_overlap_sigma1_dv025_survival_20261027a"
data = np.load(ROOT / (stem + ".npz"))
run = json.loads((ROOT / (stem + ".json")).read_text())
times, positions = data["times"], data["positions"]
post, base = data["projected"], data["initial_projected"]
dx = run["grid"]["dx"]
obs = times >= run["config"]["tmin"] - 1e-12
ix = np.abs(positions) <= 2.5
plt.rcParams.update({"font.size": 10, "axes.spines.top": False,
                     "axes.spines.right": False, "figure.facecolor": "white"})
fig, axes = plt.subplots(2, 2, figsize=(12.5, 8.0), constrained_layout=True)
for ax, laws, title in [(axes[0, 0], base, "Constant lower-rate baseline"),
                        (axes[0, 1], post, "Optimized shared kernel")]:
    density = laws[:, obs, :][:, :, ix] / dx
    total = density.sum(axis=0)
    contrast = (density[1] - density[0]) / np.maximum(total, 1e-30)
    rgba = plt.get_cmap("coolwarm")((contrast + 1.) / 2.)
    rgba[..., 3] = np.minimum(total / 0.4, 1.)
    ax.imshow(rgba, origin="lower", aspect="auto",
              extent=[positions[ix][0], positions[ix][-1],
                      times[obs][0], times[obs][-1] + run["grid"]["dt"]])
    ax.set(xlabel="Position", ylabel="Elapsed time", title=title)
    ax.set_facecolor("#f4f5f7")
    ax.text(.02, .97, "Blue: first start   Red: second start\nOpacity: total spatial density",
            transform=ax.transAxes, va="top", fontsize=8,
            bbox={"facecolor": "white", "alpha": .85, "edgecolor": "none"})

ax = axes[1, 0]
for laws, label, color in [(base, "Baseline", "#6b7280"),
                           (post, "Optimized", "#176b87")]:
    common = np.minimum(laws[0], laws[1]).sum(axis=1)
    mean_mass = laws.sum(axis=(0, 2)) / 2
    ax.plot(times[obs], (common / np.maximum(mean_mass, 1e-30))[obs],
            label=label, color=color, linewidth=2)
ax.set(xlabel="Elapsed time", ylabel="Common mass / mean surviving mass",
       title="Overlap at each observation time", ylim=(0, 1))
ax.grid(alpha=.2)
ax.legend(frameon=False)

ax = axes[1, 1]
for i, color in [(0, "#3567ab"), (1, "#bd414a")]:
    ax.plot(positions[ix], base[i, -1, ix] / dx, color=color, alpha=.5,
            linestyle="--", label=f"Start {i + 1}: baseline")
    ax.plot(positions[ix], post[i, -1, ix] / dx, color=color,
            label=f"Start {i + 1}: optimized")
ax.set(xlabel="Position", ylabel="Spatial mass density",
       title=f"Last retained slice, t = {times[-1]:.3f}")
ax.grid(alpha=.2)
ax.legend(frameon=False, fontsize=8)
fig.suptitle("One kernel acting on two populations: finite-chain overlap diagnostic\n"
             "Order 1 · ellipticity 0.25–2 · velocity mesh 0.25 · velocity boundary ±6",
             fontsize=14)
fig.savefig(ROOT / "shared_kernel_overlap_diagnostic_20261027a.png", dpi=170)
print(json.dumps({"runs": len(rows), "figure": "shared_kernel_overlap_diagnostic_20261027a.png",
                  "maximum_duality_error": max(r["maximum_forward_backward_error"] for r in rows)}))
