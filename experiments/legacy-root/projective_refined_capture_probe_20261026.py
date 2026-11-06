"""Finite diagnostic using a synchronously coupled common stable floor.

The two half-rate shifted overlap channels produce relative jumps +/-D;
their marginal removal is .5(q_D(w)+q_D(w-D)) <= lambda nu(w).
Remaining floor jumps are synchronous. Only the original excess kernels
are independent and contribute the upper Pucci positive-part term.
"""
from pathlib import Path
import json
import numpy as np
import projective_capture_profile_probe_20261026 as p

p.whole=p.transport.copy()
cc=np.zeros((len(p.z),len(p.targets)+1,p.nb+1))
overlap_mass=np.sum(p.dtq*np.minimum(abs(p.tq)**(-1-p.sigma),abs(p.tq+1)**(-1-p.sigma)))
for i,z in enumerate(p.z):
    for j,target in enumerate(p.targets):
        D=z-target
        if abs(D)<.2: continue
        rate=p.lam*abs(D)**(-p.sigma)*overlap_mass/2
        cc[i,j]=rate*(p.values(target)+p.values(2*z-target)-2*p.values(z))
p.corrections=cc
out=Path(__file__).with_suffix('.json')
rows=[]
for contrast in [1.,1.2,2.,5.]:
    rows.append(p.solve(contrast,iterations=8))
    out.write_text(json.dumps({'status':'finite collocation diagnostic only; no continuum certificate',
        'coupling':'synchronous floor plus two half-rate shifted-overlap channels',
        'source_grid':'projective_capture_profile_probe_20261026.py',
        'results':rows},indent=2))
print(out,flush=True)
