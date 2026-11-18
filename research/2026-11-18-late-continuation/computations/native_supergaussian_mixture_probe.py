"""Positive scale-mixture feasibility probe for the cap-limit source operator.
A finite grid and non-certified quadrature cannot prove feasibility on R^2.
"""
import json, math, numpy as np
from scipy.optimize import linprog
from native_supergaussian_clock_probe import radial_integral

def run_case(sigma,upper,p,b,n=float("inf")):
 Q=1+2/sigma; delta=b*b-1
 scales=np.geomspace(.05,50,20)
 radii=np.unique(np.r_[0,np.geomspace(.003,120,70)])
 angles=np.linspace(0,math.pi,43)
 points=np.array([(r*math.cos(a),r*math.sin(a)) for r in radii for a in angles])
 logs=np.empty((len(points),len(scales)))
 dens=np.empty_like(logs); resid=np.empty_like(logs)
 for j,L in enumerate(scales):
  pp=points/math.sqrt(L); rr=1+np.sum(pp*pp,axis=1)
  logs[:,j]=-math.log(L)-rr**(p/2)
 maxlog=np.max(logs,axis=1)
 for j,L in enumerate(scales):
  pp=points/math.sqrt(L); rr=1+np.sum(pp*pp,axis=1)
  active=(logs[:,j]-maxlog)>-300
  ii=np.zeros(len(points))
  ii[active]=radial_integral(pp[active],sigma,p,upper,1.,nw=1800,n=n)
  shape=-Q+p/2*rr**(p/2-1)*((Q+b)*pp[:,0]**2+(Q-b)*pp[:,1]**2)
  c=.5*(2/(L*delta))**(sigma/2)
  dens[:,j]=np.exp(np.maximum(-745,logs[:,j]-maxlog))
  resid[:,j]=dens[:,j]*(c*ii-shape)
 def feasible(gamma):
  mat=resid+gamma*dens
  rows=np.maximum(np.max(np.abs(mat),axis=1),1e-100)
  fit=linprog(np.zeros(len(scales)),A_ub=-mat/rows[:,None],b_ub=np.zeros(len(points)),A_eq=np.ones((1,len(scales))),b_eq=[1],bounds=[(1e-5,None)]*len(scales),method="highs",options={"dual_feasibility_tolerance":1e-10,"primal_feasibility_tolerance":1e-10})
  if fit.success:
   relative=(mat@fit.x)/np.maximum(dens@fit.x,1e-300)
   if relative.min() < -1e-5:
    fit.success=False
  return fit
 lo=0.;hi=30.; best=None
 for _ in range(16):
  md=(lo+hi)/2; fit=feasible(md)
  if fit.success:hi=md;best=fit
  else:lo=md
 weights=best.x if best is not None else np.zeros(len(scales))
 raw=resid@weights/np.maximum(dens@weights,1e-300)
 return dict(sigma=sigma,upper=upper,p=p,b=b,n="infinity",status="validated_grid_feasible" if best is not None else "no_validated_grid_feasible_solution_below_30",gamma_grid_feasible=float(hi) if best is not None else None,weights=weights.tolist(),scales=scales.tolist(),min_grid_residual=float(np.min(raw)) if best is not None else None,worst_point=points[int(np.argmin(raw))].tolist() if best is not None else None,scope="v3 explicit infeasibility status; positive component floors and relative residual validation; optimistic cap limit, finite grid only; not a rigorous upper bound or closure")

out=[]
for pars in [(1.5,1.,3.1,2.5),(1.5,3.,3.5,3.),(1.75,3.,2.8333333333333335,2.7)]:
 out.append(run_case(*pars))
 print(out[-1],flush=True)
with open("research/2026-11-18-late-continuation/computations/native_supergaussian_mixture_probe.json","w") as f:json.dump(out,f,indent=2)

