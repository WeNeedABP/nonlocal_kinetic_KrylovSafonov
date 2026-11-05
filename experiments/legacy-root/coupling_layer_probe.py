"""Uncertified finite admissible layer-coupling probe for a saved angular cost."""
import json,sys
import numpy as np
from coupling_policy_probe import bspline
from coupling_grid_probe import angular


def probe(path):
    doc=json.load(open(path));sigma=doc['sigma'];ratio=doc['ratio']
    coeff=np.array(doc['coefficients']);centers=np.array(doc['centers']);h=doc['h']
    tail_a=doc.get('tail_a',0.);c=coeff[:len(centers)]
    def val(x,deriv=0):
        x=np.asarray(x);out=angular(x,0.,1.,2.)[deriv].copy()
        j=np.floor((x-centers[0])/h).astype(int)
        for off in (-1,0,1,2):
            ind=j+off;valid=(ind>=0)&(ind<len(c));safe=np.clip(ind,0,len(c)-1)
            out+=np.where(valid,c[safe]*bspline((x-centers[safe])/h,deriv)/h**deriv,0)
        if tail_a>0:
            H=-x/(tail_a**2+x*x)**((sigma+2)/2) if deriv==0 else ((sigma+1)*x*x-tail_a**2)/(tail_a**2+x*x)**((sigma+4)/2)
            out+=coeff[-1]*H
        return out
    Z=max(abs(centers))+2*h
    zs=np.unique(np.r_[np.linspace(-Z,Z,401),np.array([-100,-10,-2,2,10,100])*Z])
    aa0=np.exp(np.linspace(np.log(.005),np.log(100*Z),80));aa0=np.r_[-aa0,aa0]
    b=np.unique(np.r_[np.geomspace(.001,1000,65),.5])
    Q=(b+.5)**(-1-sigma);omega=Q-np.r_[Q[1:],0.]
    # Telescoping weights ensure the step overlap is everywhere below the full overlap.
    nodes,weights=np.polynomial.legendre.leggauss(20)
    lw=np.linspace(np.log(1e-5),np.log(1e9),3000);w=np.exp(lw)
    results=[]
    for start in range(0,len(zs),20):
        z=zs[start:start+20];g=val(z);dg=val(z,1)
        aa=np.concatenate((np.broadcast_to(aa0,(len(z),len(aa0))),z[:,None]-centers),axis=1)
        aa=np.where(np.abs(aa)<1e-5,1e-5,aa);ab=np.abs(aa)
        gd=val(z[:,None]-aa)-g[:,None]
        delta=val(z[:,None]+w)+val(z[:,None]-w)-2*g[:,None]
        neg=np.minimum(delta,0)
        fullref=2**sigma*np.trapezoid(neg*w[None,:]**(-sigma),lw,axis=1)
        residual=(ratio-1)*np.trapezoid(np.maximum(delta,0)*w[None,:]**(-sigma),lw,axis=1)
        increments=(neg[:,1:]+neg[:,:-1])*.5*np.diff(w)
        cdf=np.concatenate((np.zeros((len(z),1)),np.cumsum(increments,axis=1)),axis=1)
        extra=np.zeros_like(aa)
        for bj,weight in zip(b,omega):
            lo=abs(bj-.5);hi=bj+.5
            us=(hi+lo)/2+(hi-lo)/2*nodes
            layer=2*bj*gd
            for u,wt in zip(us,weights):
                layer+=(hi-lo)/2*wt*(val(z[:,None]+2*aa*u)-g[:,None])
            upper=ab*(1+2*bj);lower=np.maximum(0,ab*(1-2*bj))
            J=np.empty_like(aa)
            for i in range(len(z)):
                J[i]=np.interp(upper[i],w,cdf[i])-np.interp(lower[i],w,cdf[i])
            increment=ab**(-sigma)*(layer-J/(2*ab))
            extra+=weight*np.minimum(increment,0)
        best=np.min(extra,axis=1);control=fullref+best
        tr=(z-z*z*dg)/(1+sigma);total=tr+control+residual
        i=int(np.argmax(total));results.append(dict(max_generator=float(total[i]),z=float(z[i]),
            transport=float(tr[i]),common_control=float(control[i]),residual=float(residual[i]),
            pure_reflection=float(fullref[i]),layer_improvement=float(best[i])))
    out=dict(source=path,status='UNCERTIFIED_FINITE_LAYER_PROBE',sigma=sigma,ratio=ratio,
        angular_nodes=len(zs),layer_count=len(b),inner_gauss=20,residual_nodes=len(w),
        worst=max(results,key=lambda x:x['max_generator']))
    print(json.dumps(out),flush=True)
    return out


if __name__=='__main__':
    results=[probe(path) for path in sys.argv[1:]]
    with open('coupling_layer_results.json','w') as f:json.dump(results,f,indent=2)
