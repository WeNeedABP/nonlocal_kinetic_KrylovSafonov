"""Uncertified admissible finite-cycle policy search; no sign certificate."""
import json,argparse
import numpy as np
from scipy.optimize import linprog
from scipy import sparse
from coupling_policy_probe import bspline
from coupling_grid_probe import angular


def search(source,iterations=12):
    doc=json.load(open(source));sigma=doc['sigma'];ratio=doc['ratio'];h=doc['h']
    centers=np.array(doc['centers']);coeff=np.array(doc['coefficients']);tail_a=doc.get('tail_a',0.)
    Z=max(abs(centers));z=np.unique(np.r_[np.arange(-Z-2*h,Z+2*h+.01*h,h/4),np.array([-8,-4,-2,2,4,8])*(Z+2*h)])
    def base(x):return angular(np.asarray(x),0.,1.,2.)[0]
    def basis(x):
        x=np.asarray(x);out=bspline((x[...,None]-centers)/h)
        if tail_a>0:out=np.concatenate((out,(-x/(tail_a**2+x*x)**((sigma+2)/2))[...,None]),axis=-1)
        return out
    def val(x,c):
        x=np.asarray(x);out=base(x).copy();j=np.floor((x-centers[0])/h).astype(int)
        for off in (-1,0,1,2):
            ind=j+off;valid=(ind>=0)&(ind<len(centers));safe=np.clip(ind,0,len(centers)-1)
            out+=np.where(valid,c[safe]*bspline((x-centers[safe])/h),0)
        if tail_a>0:out+=c[-1]*(-x/(tail_a**2+x*x)**((sigma+2)/2))
        return out
    B=basis(z);D=bspline((z[:,None]-centers)/h,1)/h
    if tail_a>0:D=np.column_stack((D,((sigma+1)*z*z-tail_a**2)/(tail_a**2+z*z)**((sigma+4)/2)))
    g0,dg0=angular(z,0.,1.,2.);T0=(z-z*z*dg0)/(1+sigma);TB=-z[:,None]**2*D/(1+sigma)
    lw=np.linspace(np.log(1e-4),np.log(1e8),180);w=np.exp(lw);wt=np.ones(len(w))*(lw[1]-lw[0]);wt[[0,-1]]*=.5
    iw=2*wt*w**(-sigma);delta0=base(z[:,None]+w)+base(z[:,None]-w)-2*g0[:,None]
    deltaB=basis(z[:,None]+w)+basis(z[:,None]-w)-2*B[:,None,:]
    n,k=len(z),len(coeff);a=np.geomspace(.02,300,80);aa=np.concatenate((np.broadcast_to(np.r_[-a,a],(n,2*len(a))),z[:,None]-centers),axis=1);aa=np.where(abs(aa)<1e-4,1e-4,aa)
    ks=[2,3,4,6,8,12,20,32];quad={};qn,qw=np.polynomial.legendre.leggauss(16)
    for kk in ks:
        yy=[];ww=[]
        for ii in range(kk):
            ci=ii-(kk-1)/2;lo=max(0,ci-.5);hi=ci+.5
            if hi<=lo:continue
            ys=(hi+lo)/2+(hi-lo)/2*qn
            yy.extend(ys);ww.extend((hi-lo)/2*qw*(abs(ys-ci)+(kk-1)/2)**(-1-sigma))
        quad[kk]=(np.array(yy),np.array(ww))
    records=[]
    for it in range(iterations):
        gg=g0+B@coeff;curdel=delta0+np.einsum('ijk,k->ij',deltaB,coeff);neg=curdel<0
        ref0=2**(sigma-1)*np.sum(neg*delta0*iw,axis=1)
        refB=2**(sigma-1)*np.einsum('ij,ijk,j->ik',neg,deltaB,iw)
        best=np.zeros(n);ka=np.zeros(n,dtype=int);sa=np.ones(n)
        for kk in ks:
            rr=2**(1+sigma)/sigma*((kk-1)**(-sigma)-kk**(-sigma))*abs(aa)**(-sigma)
            cy=rr*((kk-1)*(val(z[:,None]-aa,coeff)-gg[:,None])+val(z[:,None]+(kk-1)*aa,coeff)-gg[:,None])
            yy,ww=quad[kk]
            for y,weight in zip(yy,ww):
                dd=val(z[:,None]+2*abs(aa)*y,coeff)+val(z[:,None]-2*abs(aa)*y,coeff)-2*gg[:,None]
                cy-=abs(aa)**(-sigma)*weight*np.minimum(dd,0)
            ip=np.argmin(cy,axis=1);v=cy[np.arange(n),ip];better=v<best
            best=np.where(better,v,best);ka=np.where(better,kk,ka);sa=np.where(better,aa[np.arange(n),ip],sa)
        C0=ref0.copy();CB=refB.copy()
        for kk in ks:
            ids=np.where(ka==kk)[0]
            if not len(ids):continue
            zz=z[ids];az=sa[ids];bz=B[ids];gb=g0[ids];gn=gg[ids];rate=2**(1+sigma)/sigma*((kk-1)**(-sigma)-kk**(-sigma))*abs(az)**(-sigma)
            C0[ids]+=rate*((kk-1)*(base(zz-az)-gb)+base(zz+(kk-1)*az)-gb)
            CB[ids]+=rate[:,None]*((kk-1)*(basis(zz-az)-bz)+basis(zz+(kk-1)*az)-bz)
            yy,ww=quad[kk]
            for y,weight in zip(yy,ww):
                pp=zz+2*abs(az)*y;mm=zz-2*abs(az)*y
                d0=base(pp)+base(mm)-2*gb;db=basis(pp)+basis(mm)-2*bz
                mask=(d0+db@coeff)<0
                C0[ids]-=abs(az)**(-sigma)*weight*mask*d0
                CB[ids]-=(abs(az)**(-sigma)*weight*mask)[:,None]*db
        G0=T0+C0;GB=TB+CB;Q=n*len(w)
        integ=sparse.csr_matrix((np.tile((ratio-1)*iw/2,n),(np.repeat(np.arange(n),len(w)),np.arange(Q))),shape=(n,Q))
        AG=sparse.hstack((sparse.csr_matrix(GB),integ,-np.ones((n,1))))
        AP=sparse.hstack((sparse.csr_matrix(deltaB.reshape(Q,k)),-sparse.eye(Q),sparse.csr_matrix((Q,1))))
        AA=sparse.vstack((AG,AP));rhs=np.r_[-G0,-delta0.ravel()];obj=np.zeros(k+Q+1);obj[-1]=1
        bounds=[(-20,20)]*len(centers)+([(0,1000)] if tail_a>0 else [])+[(0,None)]*Q+[(-100,100)]
        sol=linprog(obj,A_ub=AA,b_ub=rhs,bounds=bounds,method='highs')
        if not sol.success:records.append({'iteration':it,'status':sol.message});break
        nc=sol.x[:k];total=G0+GB@nc+(ratio-1)/2*np.maximum(delta0+np.einsum('ijk,k->ij',deltaB,nc),0)@iw
        item=dict(iteration=it,lp_upper=float(sol.fun),sampled_max=float(max(total)),worst_z=float(z[np.argmax(total)]),change=float(max(abs(nc-coeff))),cycle_counts={str(kk):int(sum(ka==kk)) for kk in [0]+ks})
        records.append(item);print(json.dumps(item),flush=True);coeff=nc
        if item['change']<1e-7:break
    doc.update(status='UNCERTIFIED_FINITE_CYCLE_POLICY_PROBE',source=source,coupling='finite_cycle',cycle_lengths=ks,cycle_gauss_nodes=16,nw=len(w),density=4,iterations=records,coefficients=coeff.tolist(),sampled_z=z.tolist(),sampled_generator=total.tolist())
    out=source.replace('.json','_cycle.json');json.dump(doc,open(out,'w'),indent=2);print(out,flush=True)

if __name__=='__main__':
    pa=argparse.ArgumentParser();pa.add_argument('source');pa.add_argument('--iterations',type=int,default=12);args=pa.parse_args();search(args.source,args.iterations)
