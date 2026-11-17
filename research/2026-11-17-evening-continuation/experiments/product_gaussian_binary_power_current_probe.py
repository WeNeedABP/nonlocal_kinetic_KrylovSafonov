"""Exploratory quadrature; not a proof or a native counterexample.

Worst atomwise [1,10] coefficient for the physical Gaussian heat current
of the degree-one binary power P [u(1-u)]**p. Gaussian variance is one.
Run from repository root. Writes its complete small result as JSON.
"""
import json
from pathlib import Path
import numpy as np
from scipy.special import logsumexp

rng = np.random.default_rng(281117)
ps = [.01, .02, .05, .1, .2, .4]
best = {str(p): {"minus_current_over_p_entropy": -float("inf")} for p in ps}

def evaluate(zs, ws):
    lo = min(float(z.min()) for z in zs)-12
    hi = max(float(z.max()) for z in zs)+12
    size = min(24001, max(1201, int((hi-lo)/.035)+1))
    y = np.linspace(lo, hi, size)
    logs = [np.log(w)[None, :]-.5*(y[:, None]-z[None, :])**2
            -.5*np.log(2*np.pi) for z,w in zip(zs,ws)]
    logpi = [logsumexp(t, axis=1) for t in logs]
    logtot = np.logaddexp(*logpi)
    logv, logu = logpi[0]-logtot, logpi[1]-logtot
    u, v = np.exp(logu), np.exp(logv)
    atompost = [np.exp(t-l[:,None]) for t,l in zip(logs,logpi)]
    atomquad = [(y[:,None]-z[None,:])**2-1 for z in zs]
    ans = {}
    for p in ps:
        logR = logtot + p*(logu+logv)
        scale = float(logR.max())
        R = np.exp(logR-scale)
        norm = np.trapezoid(R,y)
        bis = [(1-p)*v+p*u, (1-p)*u+p*v]
        cs = [np.trapezoid(R[:,None]*b[:,None]*ap*aq,y,axis=0)/norm
              for b,ap,aq in zip(bis,atompost,atomquad)]
        coeff = np.concatenate(cs)
        J = float(np.sum(np.where(coeff>=0,coeff,10*coeff)))
        ans[str(p)] = -J/p
    return ans

for trial in range(600):
    sizes = rng.integers(1,6,size=2)
    scale = 10**rng.uniform(-1,1.7)
    zs = [np.sort(rng.normal(size=n)*scale) for n in sizes]
    logs = [rng.normal(size=n)*rng.uniform(0,7) for n in sizes]
    raw = np.exp(np.concatenate(logs)-max(float(a.max()) for a in logs))
    raw /= raw.sum()
    ws = [raw[:sizes[0]],raw[sizes[0]:]]
    scores = evaluate(zs,ws)
    for p,score in scores.items():
        if score > best[p]["minus_current_over_p_entropy"]:
            best[p] = {"minus_current_over_p_entropy":score,"trial":trial,
                       "means":[z.tolist() for z in zs],
                       "masses":[w.tolist() for w in ws]}

output = {"scope":"Random finite-prior quadrature only; no theorem or native family",
          "seed":281117,"trials":600,"lambda":1,"Lambda":10,
          "gaussian_variance":1,"results":best}
path = Path("research/2026-11-17-evening-continuation/outputs/product_gaussian_binary_power_current_probe.json")
path.write_text(json.dumps(output,indent=2)+"\n")
print(json.dumps({p:v["minus_current_over_p_entropy"] for p,v in best.items()}))
