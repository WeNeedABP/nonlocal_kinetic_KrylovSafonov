"""Independently recompute finite-state residuals of saved probe profiles."""
from pathlib import Path
import json
import numpy as np
from scipy import sparse
from extremal_profile_policy_probe_20261025b import build,choose_policy

rows=[]
for path in sorted(Path('.').glob('extremal_profile_q*_20261025b.json')):
    report=json.loads(path.read_text());p=report['parameters']
    d,j,w,anchors,shape,_,_=build(p['nq'],p['n'],p['extent'],p['period'],p['sigma'])
    u=np.load(path.with_suffix('.npy')).ravel()
    k,r=choose_policy(u,d,j,w,p['lambda_'],p['Lambda'])
    a=d.copy()
    for ell,mat in enumerate(j):a+=sparse.diags(k[ell]*w[ell])@mat
    off=a-sparse.diags(a.diagonal())
    row_sum=np.asarray(a.sum(axis=1)).ravel()
    residual=abs(a@u)
    rows.append({'file':str(path),'max_extremal_residual':float(r.max()),
      'max_realized_residual':float(residual.max()),
      'projection_identity_error':float(abs(residual-r).max()),
      'min_k':float(k.min()),'max_k':float(k.max()),
      'minimum_offdiagonal':float(min(off.data.min(),0)),
      'maximum_row_sum':float(row_sum.max()),
      'anchor_error':float(max(abs(u[i]-value) for i,value in anchors.items())),
      'range_violation':float(max(abs(u).max()-1,0)),
      'temporal_range':float(np.ptp(u.reshape(shape),axis=0).max())})
out={'scope':'Floating point recomputation of finite-state generators, not interval certification or continuum validation.','runs':rows}
Path('extremal_profile_validation_20261025b.json').write_text(json.dumps(out,indent=2)+'\n')
for row in rows:print(json.dumps(row))
