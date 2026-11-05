"""Recreate the diagnostic figure from the saved finite-chain arrays."""
from pathlib import Path
import json
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

root = Path(__file__).resolve().parent
names = [
    "fibre_occupation_probe_sigma1_dv05_20261027a",
    "fibre_occupation_probe_s1_dv025_baseline_20261027a",
    "fibre_occupation_probe_s1_dv0125_baseline_20261027a",
]
fig, axes = plt.subplots(2, 3, figsize=(12, 7), sharex=True, sharey=True,
                         constrained_layout=True)
for j, name in enumerate(names):
    data = np.load(root / (name + ".npz"))
    meta = json.loads((root / (name + ".json")).read_text())
    x, t = data["x"], data["times"]
    dx, dt = meta["grid"]["dx"], meta["grid"]["dt"]
    extent = [x[0]-dx/2, x[-1]+dx/2, t[0], t[-1]+dt]
    density = data["projected"] / dx
    im = axes[0, j].imshow(np.log1p(density), extent=extent, origin="lower",
                           aspect="auto", cmap="magma", vmin=0, vmax=3.5,
                           interpolation="nearest")
    axes[1, j].imshow(data["reward"].astype(float), extent=extent,
                      origin="lower", aspect="auto", cmap="Greys",
                      interpolation="nearest", vmin=0, vmax=1)
    axes[0, j].set_title(r"$\Delta v="+str(meta["config"]["dv"])+"$" +
                         "\noccupation = " + f"{meta['final_value']:.4f}")
    axes[1, j].set_xlabel("position x")
    for ax in axes[:, j]:
        ax.set_xlim(-1.3, 1.3)
        ax.set_ylim(0, 1)
axes[0, 0].set_ylabel("time t\nprojected density")
axes[1, 0].set_ylabel("time t\nselected reward set")
fig.colorbar(im, ax=axes[0, :].tolist(), label="log(1 + mass / spatial cell width)",
             shrink=.85)
fig.suptitle("Finite-chain occupation diagnostic: refinement at order 1\n"
             "Initial position 0, velocity uniform on [-1,1]; target volume approximately 0.05")
fig.savefig(root / "fibre_occupation_initial_diagnostic_20261027a.png", dpi=160)
