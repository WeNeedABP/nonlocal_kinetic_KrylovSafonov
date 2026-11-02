"""Numerical calibration for AAP2; the theorem uses the exact ODE proof.

This finite-grid diagnostic is not a sign certificate.  It records the
probe that suggested the translated Gaussian angular barrier.  Requires
NumPy and SciPy.  Output is JSON for reproducibility.
"""
import json
import numpy as np
from scipy.special import dawsn

z = np.linspace(-100.0, 100.0, 200001)
dawson = np.sqrt(2.0) * dawsn(z / np.sqrt(2.0))
local_generator = 1.0 - z * dawson
rows = []
for shift in (0.5, 0.75, 1.0, 1.2):
    u = z - shift
    transport = u * (1.0 - u * dawson) / 3.0
    positive = transport > 1e-9
    negative = transport < -1e-9
    lower = max(0.0, float(np.max(-local_generator[positive] / transport[positive])))
    upper = float(np.min(local_generator[negative] / -transport[negative]))
    rows.append({"shift": shift, "sampled_b_lower": lower, "sampled_b_upper": upper})
print(json.dumps({"scope": "sigma=2 logarithmic limit; finite grid only", "grid": [-100, 100, 200001], "rows": rows}, indent=2))
