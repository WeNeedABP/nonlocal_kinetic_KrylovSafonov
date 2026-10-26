"""Finite diagnostic for skew cyclic permutations of common-floor jump bins."""
from pathlib import Path
import json
import numpy as np
from projective_wide_profile_probe_20261026 import p,values

options=[(N,float(target)) for N in [2,3,5,9] for target in p.targets]
cc=np.zeros((len(p.z),len(options)+1,p.nb+1))
for j,(N,target) in enumerate(options):
    # Base interval length1/2; its integer translates do not overlap.
    t=-(N-1)/2+np.linspace(-.25,.25,81)
    t=(t[:-1]+t[1:])/2
    mass=np.sum(.5/len(t)*np.maximum(abs(t),abs(t+N-1))**(-1-p.sigma))
    for i,z in enumerate(p.z):
        D=z-target
        if abs(D)<.2:continue
        rate=p.lam*abs(D)**(-p.sigma)*mass
        cc[i,j]=rate*((N-1)*values(target)+values(z+(N-1)*D)-N*values(z))
p.corrections=cc
rows=[];out=Path(__file__).with_suffix('.json')
for contrast in [1.,1.2,2.]:
    rows.append(p.solve(contrast,iterations=6))
    out.write_text(json.dumps({'status':'finite diagnostic only; no continuum certificate',
        'profile_base':'0.5 log(1+z^4)','source_grid':'projective_wide_profile_probe_20261026.py',
        'cycle_options':options,'results':rows},indent=2))
print(out,flush=True)
