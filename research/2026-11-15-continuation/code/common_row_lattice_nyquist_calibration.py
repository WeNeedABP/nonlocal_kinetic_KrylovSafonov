#!/usr/bin/env python3
"""Check the exact LAC finite-lattice identity, not a continuum claim."""
import importlib.util
import json
from pathlib import Path
import numpy as np

BASE = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location(
    "common_row_probe", BASE / "code/common_row_kinetic_discrimination_probe.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

rows = []
for level in (0, 1, 2):
    probe = module.Probe(level=level, contrast=16., min_substeps=4)
    rho, _ = probe.forward(probe.control())
    marginal = rho[0].sum(axis=-1)
    observed = float(np.dot((-1.)**np.arange(probe.nx), marginal))
    psi = float(probe.symbol[:, -1].sum())
    formula = (1+probe.ds*psi)**(probe.nt*probe.nsub//2)
    rows.append(dict(level=level, hv=probe.hv, delta=probe.dx,
        nt=probe.nt, nsub=probe.nsub, psi_pi=psi,
        exact_psi_pi=-np.pi/(2*probe.hv), nyquist_formula=formula,
        nyquist_observed=observed, difference=abs(formula-observed),
        baseline=probe.objective(rho)))
    assert abs(formula-observed) < 1.e-12

output = BASE / "results/common_row_exact_lattice_nyquist_calibration.json"
output.write_text(json.dumps(dict(
    scope="exact finite-grid identity, not a continuum lower bound",
    rows=rows), indent=2)+"\n")
print(json.dumps(rows, indent=2))
