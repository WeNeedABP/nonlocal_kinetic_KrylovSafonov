"""Exploratory local-limit occupation-profile shooting, not a proof.

For sigma=2, solve the maximal local Bellman equation for a degree -1
potential U(y,v)=y^{-1/3}phi(v/y^{1/3}), y>0:
max_{a in [1/contrast,1]} a phi'' - eta/3 (phi+eta phi') = 0.
Normalize outgoing eta phi(eta)->1. Record incoming coefficient
(-eta)phi(eta). A positive hyperplane Green potential with transport
jump -delta(y) needs incoming coefficient strictly greater than one.

Finite shooting, asymptotic truncation and floating-point error are not
certified. No continuum theorem or nonlocal conclusion follows.
"""
import json, math, time
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp

def shoot(contrast,L=30.0,tol=1e-10):
    low=1.0/contrast
    phi=1/L-2/L**4+20/L**7-320/L**10
    der=-1/L**2+8/L**5-140/L**8+3200/L**11
    def rhs(x,y):
        b=x*(y[0]+x*y[1])/3.0
        return [y[1], b/(1.0 if b>=0 else low)]
    start=time.perf_counter()
    sol=solve_ivp(rhs,(L,-L),(phi,der),method="Radau",
                  rtol=tol,atol=tol*1e-3,dense_output=True)
    grid=np.linspace(-L,L,12001)
    values=sol.sol(grid)
    incoming=float(L*values[0,0]/(1+2/L**3+20/L**6+320/L**9))
    b=grid*(values[0]+grid*values[1])/3
    switches=grid[:-1][np.signbit(b[:-1])!=np.signbit(b[1:])]
    return {"contrast":contrast,"L":L,"rtol":tol,"success":bool(sol.success),
      "message":sol.message,"incoming":incoming,"jump_difference":incoming-1,
      "minimum_phi_sampled":float(values[0].min()),
      "switch_locations_sampled":switches.tolist(),"steps":int(sol.t.size),
      "nfev":int(sol.nfev),"wall_seconds":time.perf_counter()-start}

if __name__=="__main__":
    rows=[]
    for ratio in [1,1.2,1.5,2,3,4,6,8,12,16,32,64,128,256]:
        result=shoot(ratio)
        rows.append(result)
        print(json.dumps(result),flush=True)
    for ratio in [1,2,4,16,64]:
        result=shoot(ratio,L=50,tol=2e-11)
        rows.append(result)
        print(json.dumps(result),flush=True)
    Path(__file__).with_name("trace_local_occupation_profile_probe_results.json").write_text(
       json.dumps({"scope":"exploratory local sigma=2 Bellman profile only","rows":rows},indent=2)+"\n")

