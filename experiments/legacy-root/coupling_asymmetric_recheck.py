"""Denser independent check, using one selected admissible reset at each node."""
import json,sys
import numpy as np
from coupling_policy_probe import bspline
from coupling_grid_probe import angular


def quad(sigma,order):
    nodes,weights=np.polynomial.legendre.leggauss(order)
    t=np.r_[(nodes+1)/6,1/3+(nodes+1)/3]
    tw=np.r_[weights/6,weights/3];u=t/(1-t)
    A=np.empty_like(u);small=u<.5
    A[small]=(1-u[small])**(-1-sigma)-(1+u[small])**(-1-sigma)
    A[~small]=-u[~small]**(-1-sigma)*np.expm1(-(1+sigma)*np.log1p(1/u[~small]))
    return u,tw*A/(1-t)**2


def recheck(path):
    doc=json.load(open(path));sigma=doc['sigma'];ratio=doc['ratio']
    c=np.array(doc['coefficients']);centers=np.array(doc['centers']);h=doc['h']
    def value(x,deriv=0):
        x=np.asarray(x);out=angular(x,0.,1.,2.)[deriv].copy()
        j=np.floor((x-centers[0])/h).astype(int)
        for offset in (-1,0,1,2):
            ind=j+offset;valid=(ind>=0)&(ind<len(c));safe=np.clip(ind,0,len(c)-1)
            out+=np.where(valid,c[safe]*bspline((x-centers[safe])/h,deriv)/h**deriv,0.)
        return out
    Z=max(abs(centers))+2*h
    zs=np.unique(np.r_[np.linspace(-Z,Z,2401),np.array([-100,-50,-20,-10,-5,-2,2,5,10,20,50,100])*Z])
    a=np.exp(np.linspace(np.log(1e-4),np.log(1000*Z),180));a=np.r_[-a,a]
    uc,wc=quad(sigma,18);uf,wf=quad(sigma,250)
    lw=np.linspace(np.log(1e-5),np.log(1e9),4000);w=np.exp(lw)
    R=2**(1+sigma)/sigma
    beta_values=[0.,.001,.01,.05]
    rows={str(beta):[] for beta in beta_values}
    for start in range(0,len(zs),40):
        z=zs[start:start+40];g=value(z);dg=value(z,1)
        tr=(z-z*z*dg)/(1+sigma)
        targets=z[:,None]-centers[None,:]
        targets=np.where(np.abs(targets)<1e-5,1e-5,targets)
        aa=np.concatenate((np.broadcast_to(a,(len(z),len(a))),targets),axis=1)
        B=R*(value(z[:,None]-aa)-g[:,None])
        for u,weight in zip(uc,wc):B+=weight*(value(z[:,None]+2*aa*u)-g[:,None])
        B*=np.abs(aa)**(-sigma)
        ind=np.argmin(B,axis=1);selected=aa[np.arange(len(z)),ind]
        forward=value(z-selected)-g
        backward=value(z[:,None]+2*selected[:,None]*uf)-g[:,None]
        gp=value(z[:,None]+w)-g[:,None];gm=value(z[:,None]-w)-g[:,None]
        for beta in beta_values:
            if beta==0:
                controlled=np.abs(selected)**(-sigma)*(R*forward+backward@wf)
                dd=gp+gm
            else:
                controlled=np.abs(selected)**(-sigma)*(R*np.expm1(beta*forward)+np.expm1(beta*backward)@wf)/beta
                dd=(np.expm1(beta*gp)+np.expm1(beta*gm))/beta
            controlled=np.minimum(controlled,0.)
            residual=(ratio-1)*np.trapezoid(np.maximum(dd,0)*w[None,:]**(-sigma),lw,axis=1)
            total=tr+controlled+residual;i=int(np.argmax(total))
            rows[str(beta)].append(dict(max_generator=float(total[i]),z=float(z[i]),
                transport=float(tr[i]),controlled=float(controlled[i]),residual=float(residual[i]),
                reset=float(selected[i])))
    answer=dict(source=path,status='UNCERTIFIED_DENSER_ASYMMETRIC_RECHECK',sigma=sigma,ratio=ratio,
        z_count=len(zs),quadrature_order=250,residual_nodes=len(w),
        mass_error=float(np.sum(wf)-R*(1-2**(-sigma))),
        first_moment_error=float(np.sum(2*uf*wf)-R),
        beta_results={key:max(items,key=lambda a:a['max_generator']) for key,items in rows.items()})
    print(json.dumps(answer),flush=True)
    return answer


if __name__=='__main__':
    results=[recheck(path) for path in sys.argv[1:]]
    with open('coupling_asymmetric_recheck_results.json','w') as f:json.dump(results,f,indent=2)
