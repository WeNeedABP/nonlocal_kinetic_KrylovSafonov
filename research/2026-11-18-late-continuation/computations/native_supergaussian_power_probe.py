"""Cap-limit power diagnostic; cap=1 is optimistic, not a live positive-slack theorem."""
import json, math, numpy as np
from scipy.optimize import linprog
from native_supergaussian_clock_probe import radial_integral

out=[]
for sigma in (1.5,1.75,1.9):
 Q=1+2/sigma; pc=sigma/(sigma-1)
 for p in (pc+.1,pc+.5,pc+1.5):
  radii=np.unique(np.r_[0,np.geomspace(.025,25,40)])
  angles=np.linspace(0,math.pi,31)
  pts=np.array([(r*math.cos(a),r*math.sin(a)) for r in radii for a in angles])
  rr=1+np.sum(pts*pts,axis=1)
  base=-Q+p/2*rr**(p/2-1)*Q*np.sum(pts*pts,axis=1)
  bc=p/2*rr**(p/2-1)*(pts[:,0]**2-pts[:,1]**2)
  for upper in (3.,10.):
   for n in (2,4,16,64,float("inf")):
    ii=radial_integral(pts,sigma,p,upper,1.,nw=2200,n=n)
    fit=linprog([0,0,1],A_ub=np.column_stack([bc,-ii,-np.ones(len(ii))]),b_ub=-base,bounds=[(Q+1e-5,None),(0,None),(None,None)],method="highs")
    if fit.success:
     b,c,g=fit.x
     out.append(dict(sigma=sigma,p=p,upper=upper,n=n if np.isfinite(n) else "infinity",b=float(b),physical_scale=float(c),gamma_grid=float(g),note="optimistic exact cap; grid only"))
with open("research/2026-11-18-late-continuation/computations/native_supergaussian_power_probe.json","w") as f:json.dump(out,f,indent=2)
for sigma in (1.5,1.75,1.9):
 for upper in (3.,10.):
  rr=[x for x in out if x["sigma"]==sigma and x["upper"]==upper]
  if rr:print(min(rr,key=lambda x:x["gamma_grid"]),flush=True)

