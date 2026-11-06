"""Recheck representative plans using product-bin quadrature; not rigorous."""
from pathlib import Path
import argparse,json,time
import numpy as np
from numpy.polynomial.legendre import leggauss
import projective_exact_overlap_corrected_probe_20261026 as p
ap=argparse.ArgumentParser();ap.add_argument('source');ap.add_argument('--order',type=int,default=12);args=ap.parse_args()
s=json.loads(Path(args.source).read_text());c=np.r_[1.,s['history'][-1]['coefficients']]
edges=np.array(s['edges']);sigma=s['sigma'];z=np.array(s['collocation']);nside=len(edges)-1
left=np.r_[-edges[:0:-1],edges[:-1]];right=np.r_[-edges[-2::-1],edges[1:]]
x,w=leggauss(args.order);u=(x+1)/2;w=w/2
positive=(edges[:-1,None]**(-sigma)*(1-u)+edges[1:,None]**(-sigma)*u)**(-1/sigma)
samples=np.r_[-positive[::-1,::-1],positive]
controls=[];corrections=[];started=time.monotonic()
for i,(zi,plan) in enumerate(zip(z,s['final_plans'])):
    oldctrl=s['final_sampled_generators'][i]-float(p.whole[i]@c)-(s['contrast']-1)*np.dot(p.weights,np.maximum(p.second[i]@c,0))
    if 'exact_control_index' in plan:ctrl=oldctrl
    else:
        ctrl=0.
        for a,b,mass in zip(plan['rows'],plan['cols'],plan['mass']):
            if a==b:continue
            vv=p.values(zi+samples[a,:,None]-samples[b,None,:])@c-float(p.values(zi)@c)
            ctrl+=mass*float(w@vv@w)
    controls.append(ctrl);corrections.append(ctrl-oldctrl)
base=p.whole@c+(s['contrast']-1)*np.einsum('j,ij->i',p.weights,np.maximum(p.second@c,0))
gen=base+controls;weight=(1+z*z)**(-sigma/2)
out={'status':'product quadrature diagnostic; no interval enclosure','source':args.source,'order':args.order,'max_absolute_control_correction':float(np.max(np.abs(corrections))),'sampled_margin':float(-np.max(gen/weight)),'worst_z':float(z[np.argmax(gen/weight)]),'product_controls':controls,'control_corrections':corrections,'generators':gen.tolist(),'elapsed_seconds':time.monotonic()-started}
path=Path(args.source).with_name(Path(args.source).stem+f'_product_q{args.order}.json');path.write_text(json.dumps(out,indent=2));print(json.dumps({k:v for k,v in out.items() if k not in ['product_controls','control_corrections','generators']}),flush=True)
