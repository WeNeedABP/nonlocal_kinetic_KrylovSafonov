"""Broader finite profile diagnostic, with the VCB-compatible logarithmic tail."""
from pathlib import Path
import json
import numpy as np
import projective_capture_profile_probe_20261026 as p

p.z=np.unique(np.r_[np.linspace(-16,16,97),[-96,-64,-40,-24,24,40,64,96]])
p.centers=np.r_[np.linspace(-12,12,25),[-16,-8,0,8,16],[-32,0,32]]
p.widths=np.r_[np.full(25,2.0),np.full(5,8.0),np.full(3,24.0)]
p.nb=len(p.centers)
def values(x):
    x=np.asarray(x)
    return np.concatenate([(.5*np.log1p(x**4))[...,None],
        np.exp(-.5*((x[...,None]-p.centers)/p.widths)**2)],axis=-1)
def deriv(x):
    x=np.asarray(x);g=np.exp(-.5*((x[...,None]-p.centers)/p.widths)**2)
    return np.concatenate([(2*x**3/(1+x**4))[...,None],
        -g*(x[...,None]-p.centers)/p.widths**2],axis=-1)
p.values=values;p.deriv=deriv
base=values(p.z)
p.second=values(p.z[:,None]+p.w)+values(p.z[:,None]-p.w)-2*base[:,None,:]
p.transport=p.z[:,None]*(-p.z[:,None]/p.m)*deriv(p.z);p.transport[:,0]+=p.z
p.whole=p.transport.copy()
p.targets=np.array([-32,-24,-16,-10,-6,-3,-1,0,1,3,6,10,16,24,32])
p.corrections=np.zeros((len(p.z),len(p.targets)+1,p.nb+1))
mass=np.sum(p.dtq*np.minimum(abs(p.tq)**(-1-p.sigma),abs(p.tq+1)**(-1-p.sigma)))
for i,z in enumerate(p.z):
    for j,target in enumerate(p.targets):
        D=z-target
        if abs(D)<.2:continue
        p.corrections[i,j]=p.lam*abs(D)**(-p.sigma)*mass/2*(values(target)+values(2*z-target)-2*values(z))
if __name__=='__main__':
    rows=[];out=Path(__file__).with_suffix('.json')
    for contrast in [1.,1.2,2.]:
        rows.append(p.solve(contrast,iterations=6))
        out.write_text(json.dumps({'status':'finite diagnostic only; no continuum certificate',
            'profile_base':'0.5 log(1+z^4)','z':p.z.tolist(),'centers':p.centers.tolist(),
            'widths':p.widths.tolist(),'targets':p.targets.tolist(),'results':rows},indent=2))
    print(out,flush=True)
