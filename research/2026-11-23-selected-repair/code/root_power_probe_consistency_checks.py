"""Independent scalar minimization and Euler identities for power diagnostics.

These floating-point checks detect implementation/quadrature errors; they
are not interval certificates or proofs of a universal current inequality.
"""
import argparse
import importlib.util
import json
from pathlib import Path
import numpy as np
from scipy.optimize import minimize
from scipy.special import roots_hermitenorm

HERE=Path(__file__).resolve().parent
def module(name,filename):
    spec=importlib.util.spec_from_file_location(name,HERE/filename)
    obj=importlib.util.module_from_spec(spec);spec.loader.exec_module(obj);return obj
eq=module('equal','root_power_pair_gaussian_probe.py')
multi=module('multi','root_multi_sheet_power_probe.py')


def main():
    pa=argparse.ArgumentParser();pa.add_argument('--output',type=Path,required=True)
    pa.add_argument('--hermite',type=int,default=200);args=pa.parse_args()
    base_quad=eq.quadratures(200,96,400)
    hx,hw=roots_hermitenorm(args.hermite)
    quad=(hx,hw/np.sqrt(2*np.pi),*base_quad[2:]);dual_rows=[]
    for p,a in [(.2,1.),(.02,50.),(.002,500.)]:
        a0,lb0,*_=eq.tests(np.array(-a/2),a,p,quad);b0=float(np.exp(lb0));k=2+2/p
        for w in [.01,.3,2.,20.]:
            ar,lb,*_=eq.tests(-a/2+np.array([1.,-1.])[:,None]*.8*np.sqrt(a)*w,a,p,quad)
            dv,_,rs=eq.paired_min(ar,lb,a0,b0,p,.1,2.,0.)
            def objective(s):
                logs=np.where(s>0,np.log(s),-np.inf)
                drift=sum(s)-2;price=2*a0+k*b0
                return float(np.sum(ar[:,0]*s*s+np.exp(np.minimum(700.,lb[:,0]+k*logs)))-2*(a0+b0)-price*drift+.1*price*abs(drift))
            opts=[minimize(objective,x,method='Nelder-Mead',bounds=[(0.,2.),(0.,2.)],options=dict(maxiter=5000,xatol=1e-11,fatol=1e-13)) for x in [[1.,1.],[.5,1.5],list(rs[:,0])]]
            best=min(opts,key=lambda x:x.fun)
            dual_rows.append(dict(p=p,a=a,w=w,dual=float(dv[0]),direct=float(best.fun),absolute_difference=abs(float(dv[0])-float(best.fun)),direct_success=bool(best.success)))
    identities=[]
    for p in [.1,.02,.004]:
        for scale in [1.,1/np.sqrt(p)]:
            for heights in [[.999,.999,.999],[.999,.4,.999],[.999,.999,.1]]:
                model=multi.Model(p,[-scale,0.,scale],[.25,.5,.25],heights,[0,1,0],quad)
                n,dn=model.entropy(np.array(0.));aa=0.;bb=0.
                for j in range(3):
                    aa+=float(model.base(np.array(model.x[j]),j)[0]);bb+=float(np.exp(model.colored(np.array(model.x[j]),j)))
                h=1e-5;n1,_=model.entropy(np.array(h));n2,_=model.entropy(np.array(2*h))
                finite=(-3*n+4*n1-n2)/(2*h)
                identities.append(dict(p=p,scale=scale,heights=heights,N=float(n),base_sum=aa,colored_sum=bb,
                    base_relative_error=abs(aa-(1-p)*n)/max(1e-15,abs((1-p)*n)),
                    colored_relative_error=abs(bb-p*n)/max(1e-15,abs(p*n)),
                    copy_derivative=float(dn),copy_derivative_finite_difference=float(finite),
                    copy_derivative_relative_error=float(abs(dn-finite)/max(1e-12,abs(dn)))))
    result=dict(status='floating_point_consistency_checks_not_proof',hermite_nodes=args.hermite,dual_minimizations=dual_rows,euler_and_copy_identities=identities,
        max_dual_difference=max(x['absolute_difference'] for x in dual_rows),max_euler_relative_error=max(max(x['base_relative_error'],x['colored_relative_error']) for x in identities),
        max_copy_derivative_relative_error=max(x['copy_derivative_relative_error'] for x in identities))
    args.output.parent.mkdir(parents=True,exist_ok=True);args.output.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if not isinstance(v,list)}),flush=True)


if __name__=='__main__':main()
