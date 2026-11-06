"""Independent denser floating-point recheck of saved spline costs."""
import json,sys
import numpy as np
from coupling_policy_probe import bspline
from coupling_grid_probe import angular


def recheck(path):
    doc=json.load(open(path));sigma=doc['sigma'];ratio=doc['ratio']
    c=np.array(doc['coefficients']);centers=np.array(doc['centers']);h=doc['h']
    def value(x,deriv=0):
        x=np.asarray(x);out=angular(x,0.,1.,2.)[deriv].copy()
        # angular returns log(f) and derivative of log(f).
        j=np.floor((x-centers[0])/h).astype(int)
        for offset in (-1,0,1,2):
            ind=j+offset;valid=(ind>=0)&(ind<len(c));safe=np.clip(ind,0,len(c)-1)
            out+=np.where(valid,c[safe]*bspline((x-centers[safe])/h,deriv)/h**deriv,0.)
        return out
    Z=max(abs(centers))+2*h
    zs=np.unique(np.r_[np.linspace(-Z,Z,2001),[-10*Z,-5*Z,-2*Z,2*Z,5*Z,10*Z]])
    a=np.exp(np.linspace(np.log(1e-4),np.log(1000*Z),2200))
    lw=np.linspace(np.log(1e-5),np.log(1e9),3000);w=np.exp(lw)
    maxima=[]
    for start in range(0,len(zs),50):
        z=zs[start:start+50];g=value(z);dg=value(z,1)
        t=(z-z*z*dg)/(1+sigma)
        delta=value(z[:,None]+a)+value(z[:,None]-a)-2*g[:,None]
        gain=(2**sigma/sigma)*np.minimum(np.min(delta*a[None,:]**(-sigma),axis=1),0.)
        residual=np.zeros(len(z))
        if ratio>1:
            dd=value(z[:,None]+w)+value(z[:,None]-w)-2*g[:,None]
            residual=(ratio-1)*np.trapezoid(np.maximum(dd,0)*w[None,:]**(-sigma),lw,axis=1)
        total=t+gain+residual;i=int(np.argmax(total))
        maxima.append(dict(max_generator=float(total[i]),z=float(z[i]),
            transport=float(t[i]),reset=float(gain[i]),residual=float(residual[i])))
    answer=dict(source=path,status='UNCERTIFIED_DENSER_RECHECK',
        sigma=sigma,ratio=ratio,z_count=len(zs),reset_count=len(a),quadrature_count=len(w),
        worst=max(maxima,key=lambda x:x['max_generator']))
    print(json.dumps(answer),flush=True)
    return answer


if __name__=='__main__':
    results=[recheck(path) for path in sys.argv[1:]]
    with open('coupling_policy_recheck_results.json','w') as f:json.dump(results,f,indent=2)
