"""Adaptive quadrature recheck of unmatched Cauchy residual; not rigorous."""
from pathlib import Path
import argparse,json,time
import numpy as np
from scipy.integrate import quad
import projective_exact_overlap_corrected_probe_20261026 as p
ap=argparse.ArgumentParser();ap.add_argument('source');args=ap.parse_args()
s=json.loads(Path(args.source).read_text());c=np.r_[1.,s['history'][-1]['coefficients']]
z=np.array(s['collocation']);outq=Path(args.source).with_name(Path(args.source).stem+'_product_q32.json')
q=json.loads(outq.read_text());controls=np.array(q['product_controls']);started=time.monotonic()

def second_at(zi,w):
    base=2*(1-zi*zi)/(1+zi*zi)**2
    u=(zi-p.centers)/p.widths
    second=base+np.dot(c[1:],np.exp(-u*u/2)*(u*u-1)/p.widths**2)
    if w<1e-5:return second*w*w
    logdiff=np.log1p((2*(1-zi*zi)*w*w+w**4)/(1+zi*zi)**2)
    du=(zi-p.centers);A=-w*w/(2*p.widths**2);B=du*w/p.widths**2
    if np.max(np.abs(B))<50:
        gd=2*np.exp(-u*u/2)*(np.expm1(A)+np.exp(A)*2*np.sinh(B/2)**2)
    else:
        gd=np.exp(-.5*((du+w)/p.widths)**2)+np.exp(-.5*((du-w)/p.widths)**2)-2*np.exp(-u*u/2)
    return float(logdiff+gd@c[1:])

res=[];err=[]
for zi in z:
    def fun(t):
        if t==0:return max(second_at(zi,1e-6)/1e-12,0)
        if t==1:return 0.
        w=t/(1-t)
        return max(second_at(zi,w),0)/(t*t)
    breaks=np.unique(np.r_[.01,.1,.5,.9,.99,.999,(np.abs(zi-p.centers))/(1+np.abs(zi-p.centers))])
    val,e=quad(fun,0,1,points=breaks[(breaks>0)&(breaks<1)],epsabs=2e-8,epsrel=2e-8,limit=600)
    res.append(val);err.append(e)
old=(np.maximum(p.second@c,0))@p.weights
gen=p.whole@c+controls+(s['contrast']-1)*np.array(res);weight=(1+z*z)**-.5
out={'status':'adaptive floating quadrature diagnostic; not an interval certificate','source':args.source,'adaptive_residual':res,'quadrature_estimated_errors':err,'max_residual_change':float(np.max(np.abs(np.array(res)-old))),'corrected_sampled_margin':float(-np.max(gen/weight)),'worst_z':float(z[np.argmax(gen/weight)]),'generators':gen.tolist(),'elapsed_seconds':time.monotonic()-started}
path=Path(args.source).with_name(Path(args.source).stem+'_residual_adaptive.json');path.write_text(json.dumps(out,indent=2));print(json.dumps({k:v for k,v in out.items() if k not in ['adaptive_residual','quadrature_estimated_errors','generators']}),flush=True)
