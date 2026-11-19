"""Zero-cross Lyapunov diagnostic for NSG31. Every result is grid-only."""
import json, math, numpy as np
from scipy.optimize import linprog
from native_supergaussian_clock_probe import radial_integral

def run():
 out=[]
 for sigma in (1.25,1.5,1.75,1.9):
  Q=1+2/sigma
  pc=sigma/(sigma-1)
  for p in (pc+.1,pc+.5,pc+1.5):
   radii=np.unique(np.r_[0,np.geomspace(.02,20,45)])
   angles=np.linspace(0,math.pi,41)
   pts=np.array([(r*math.cos(a),r*math.sin(a)) for r in radii for a in angles])
   rr=1+np.sum(pts*pts,axis=1)
   base=-Q+p/2*rr**(p/2-1)*Q*np.sum(pts*pts,axis=1)
   bc=p/2*rr**(p/2-1)*(pts[:,0]**2-pts[:,1]**2)
   for upper in (1.,3.,10.):
    for cap in (1.,1.00001):
     ii=radial_integral(pts,sigma,p,upper,cap,nw=2200)
     fit=linprog([0,0,1],A_ub=np.column_stack([bc,-ii,-np.ones(len(ii))]),b_ub=-base,bounds=[(Q+1e-5,None),(0,None),(None,None)],method="highs")
     if fit.success:
      b,c,gamma=fit.x
      worst=int(np.argmax(base+b*bc-c*ii))
      out.append(dict(sigma=sigma,p=p,upper=upper,cap=cap,b=float(b),physical_scale=float(c),gamma_grid=float(gamma),worst_output=pts[worst].tolist(),note="grid diagnostic; no certificate of an upper bound or all-profile impossibility"))
 with open("research/2026-11-18-late-continuation/computations/native_supergaussian_zero_cross_probe.json","w") as f:json.dump(out,f,indent=2)
 for sigma in (1.25,1.5,1.75,1.9):
  for upper in (1.,3.,10.):
   rr=[x for x in out if x["sigma"]==sigma and x["upper"]==upper]
   if rr:print(min(rr,key=lambda x:x["gamma_grid"]),flush=True)
if __name__=="__main__":run()

