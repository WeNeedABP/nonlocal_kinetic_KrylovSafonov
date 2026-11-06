"""Uncertified cubic-spline policy search for KP6.4; saves all actual results."""
import json
import numpy as np
from scipy.optimize import linprog
from scipy import sparse
from coupling_grid_probe import angular


def bspline(u, deriv=0):
    a=np.abs(u)
    if deriv==0:
        return np.where(a<1, 2/3-a*a+a*a*a/2,
               np.where(a<2,(2-a)**3/6,0.))
    return np.sign(u)*np.where(a<1,-2*a+1.5*a*a,
               np.where(a<2,-.5*(2-a)**2,0.))


def search(sigma=1.,ratio=1.,Z=12.,h=.5,nw=120,iterations=12,init_c=0.,density=2,weighted=False,coupling='symmetric',tail_a=0.):
    centers=np.arange(-Z,Z+.1*h,h)
    z=np.sinh(np.unique(np.concatenate((np.arange(-Z-2*h,Z+2*h+.01*h,h/density),
       np.array([-1,1])*(Z+3*h)))))
    base=lambda x:angular(x,0.,1.,2.)[0]
    def basis(x):
        x=np.asarray(x)
        bb=bspline((np.arcsinh(x)[...,None]-centers)/h)
        if tail_a>0:
            ht=-x/(tail_a**2+x*x)**((sigma+2)/2)
            bb=np.concatenate((bb,ht[...,None]),axis=-1)
        return bb
    B=basis(z); D=bspline((np.arcsinh(z)[:,None]-centers)/h,1)/(h*np.sqrt(1+z[:,None]**2))
    if tail_a>0:
        dt=((sigma+1)*z*z-tail_a**2)/(tail_a**2+z*z)**((sigma+4)/2)
        D=np.column_stack((D,dt))
    g0,dg0=angular(z,0.,1.,2.)
    transport0=(z-z*z*dg0)/(1+sigma)
    transportB=-z[:,None]**2*D/(1+sigma)
    # Endpoint-truncated quadrature; actual precision is not certified.
    lw=np.linspace(np.log(1e-4),np.log(1e8),nw); w=np.exp(lw)
    wt=np.ones(nw)*(lw[1]-lw[0]); wt[[0,-1]]*=.5
    iw=2*wt*w**(-sigma)
    del0=base(z[:,None]+w)+base(z[:,None]-w)-2*g0[:,None]
    delB=basis(z[:,None]+w)+basis(z[:,None]-w)-2*B[:,None,:]
    # Candidate reset sizes, including all pairwise center offsets.
    n,k=len(z),B.shape[1]
    a=np.exp(np.linspace(np.log(.01),np.log(max(300,10*np.max(abs(z)))),140))
    if coupling=='symmetric':
        da0=base(z[:,None]+a)+base(z[:,None]-a)-2*g0[:,None]
        daB=basis(z[:,None]+a)+basis(z[:,None]-a)-2*B[:,None,:]
        rate=np.broadcast_to(2**sigma/sigma*a[None,:]**(-sigma),da0.shape)
    else:
        a=np.exp(np.linspace(np.log(.02),np.log(max(300,10*np.max(abs(z)))),85))
        targets=z[:,None]-np.sinh(centers)[None,:]
        targets=np.where(np.abs(targets)<1e-4,1e-4,targets)
        aa=np.concatenate((np.broadcast_to(np.r_[-a,a],(n,2*len(a))),targets),axis=1)
        R=2**(1+sigma)/sigma
        da0=R*(base(z[:,None]-aa)-g0[:,None])
        daB=R*(basis(z[:,None]-aa)-B[:,None,:])
        if coupling=='quantile':
            if sigma!=1:raise ValueError('Explicit quantile control currently sigma=1 only')
            nodes,weights=np.polynomial.legendre.leggauss(200)
            tt=(nodes+1)/2;tw=weights/2
            ys=tt/(1-tt)
            jumps=ys*ys
            uw=8*tw/((1-tt)**2*ys**2*(ys*ys+2)**1.5)
            for jump,weight in zip(jumps,uw):
                xx=z[:,None]+aa*jump
                da0+=weight*(base(xx)-g0[:,None])
                daB+=weight*(basis(xx)-B[:,None,:])
            print(json.dumps(dict(coupling=coupling,quadrature_first_moment=float(np.sum(jumps*uw)),expected_first_moment=4)),flush=True)
        else:
            # Positive Gauss quadrature after u=t/(1-t), split at u=1/2.
            nodes,weights=np.polynomial.legendre.leggauss(65)
            ts=np.r_[(nodes+1)/6,1/3+(nodes+1)/3]
            tw=np.r_[weights/6,weights/3]
            us=ts/(1-ts)
            Av=np.where(us<.5,(1-us)**(-1-sigma)-(1+us)**(-1-sigma),
                -us**(-1-sigma)*np.expm1(-(1+sigma)*np.log1p(1/us)))
            uw=tw*Av/(1-ts)**2
            uw*=R*(1-2**(-sigma))/np.sum(uw)
            for u,weight in zip(us,uw):
                xx=z[:,None]+2*aa*u
                da0+=weight*(base(xx)-g0[:,None])
                daB+=weight*(basis(xx)-B[:,None,:])
            print(json.dumps(dict(coupling=coupling,quadrature_mass=float(np.sum(uw)),
                expected_mass=R*(1-2**(-sigma)),quadrature_first_moment=float(np.sum(2*us*uw)),
                expected_first_moment=R)),flush=True)
        rate=np.abs(aa)**(-sigma)
    margin=(1+np.abs(z))**(-sigma) if weighted else np.ones(n)
    coeff=angular(np.sinh(centers),init_c,1.,2*(abs(init_c)+1))[0]-base(np.sinh(centers))
    if tail_a>0:coeff=np.r_[coeff,0.]
    cbounds=[(-20,20)]*len(centers)+([(0,1000)] if tail_a>0 else [])
    log=[]
    saved=None
    if coupling=='asymmetric_reflect':
        rn,rw=np.polynomial.legendre.leggauss(45)
        ru=(rn+1)/2
        rweight=rw/2*2**sigma*(ru**(-1-sigma)-(2-ru)**(-1-sigma))
    for iteration in range(iterations):
        vals=(da0+np.einsum('ijk,k->ij',daB,coeff))*rate
        if coupling=='asymmetric_reflect':
            gnow=g0+B@coeff
            for u,weight in zip(ru,rweight):
                rp=z[:,None]+aa*u;rm=z[:,None]-aa*u
                rd=base(rp)+base(rm)-2*gnow[:,None]
                rd+=np.einsum('ijk,k->ij',basis(rp)+basis(rm),coeff)
                vals+=weight*np.minimum(rd,0)*rate
            curdel=del0+np.einsum('ijk,k->ij',delB,coeff)
            mask=curdel<0
            reflect0=2**(sigma-1)*np.sum(mask*del0*iw,axis=1)
            reflectB=2**(sigma-1)*np.einsum('ij,ijk,j->ik',mask,delB,iw)
            reflectval=reflect0+reflectB@coeff
        policy=np.argmin(vals,axis=1)
        enabled=np.min(vals,axis=1)<(reflectval if coupling=='asymmetric_reflect' else 0)
        prate=rate[np.arange(n),policy]
        chosen0=da0[np.arange(n),policy]*prate*enabled
        chosenB=daB[np.arange(n),policy,:]*prate[:,None]*enabled[:,None]
        if coupling=='asymmetric_reflect':
            selected=aa[np.arange(n),policy]
            rd0=base(z[:,None]+selected[:,None]*ru)+base(z[:,None]-selected[:,None]*ru)-2*g0[:,None]
            rdB=basis(z[:,None]+selected[:,None]*ru)+basis(z[:,None]-selected[:,None]*ru)-2*B[:,None,:]
            rmask=(rd0+np.einsum('ijk,k->ij',rdB,coeff))<0
            chosen0+=prate*enabled*np.sum(rweight*rmask*rd0,axis=1)
            chosenB+=prate[:,None]*enabled[:,None]*np.einsum('ij,ijk,j->ik',rmask,rdB,rweight)
            chosen0+=(~enabled)*reflect0
            chosenB+=(~enabled)[:,None]*reflectB
        G0=transport0+chosen0; GB=transportB+chosenB
        if ratio==1:
            A=sparse.hstack((sparse.csr_matrix(GB),-margin[:,None]))
            rhs=-G0
            obj=np.zeros(k+1);obj[-1]=1
            bounds=cbounds+[(-100,100)]
        else:
            # Each u_ij majorizes the positive part of the second difference.
            Q=n*nw
            integ=sparse.csr_matrix((np.tile((ratio-1)*iw/2,n),
                (np.repeat(np.arange(n),nw),np.arange(Q))),shape=(n,Q))
            AG=sparse.hstack((sparse.csr_matrix(GB),integ,-margin[:,None]))
            AP=sparse.hstack((sparse.csr_matrix(delB.reshape(Q,k)),
                -sparse.eye(Q),sparse.csr_matrix((Q,1))))
            A=sparse.vstack((AG,AP));rhs=np.concatenate((-G0,-del0.ravel()))
            obj=np.zeros(k+Q+1);obj[-1]=1
            bounds=cbounds+[(0,None)]*Q+[(-100,100)]
        result=linprog(obj,A_ub=A,b_ub=rhs,bounds=bounds,method='highs')
        if not result.success:
            log.append(dict(iteration=iteration,status=result.message));break
        newcoeff=result.x[:k]
        if coupling=='asymmetric_reflect':
            # Re-evaluate the selected admissible policy, not a fresh optimized one.
            reset=chosen0+chosenB@newcoeff
        else:
            reset=np.minimum(np.min((da0+np.einsum('ijk,k->ij',daB,newcoeff))*rate,axis=1),0)
        positive=np.maximum(del0+np.einsum('ijk,k->ij',delB,newcoeff),0)@iw
        total=transport0+transportB@newcoeff+reset+(ratio-1)*positive/2
        item=dict(iteration=iteration,lp_upper=float(result.fun),
                  sampled_max=float(np.max(total)),worst_z=float(z[np.argmax(total)]),
                  coefficient_change=float(np.max(np.abs(newcoeff-coeff))))
        log.append(item);print(json.dumps(dict(sigma=sigma,ratio=ratio,**item)),flush=True)
        coeff=newcoeff;saved=total
        if item['coefficient_change']<1e-7:break
    return dict(status='UNCERTIFIED_LOG_ANGULAR_POLICY_PROBE',basis_coordinate='asinh',sigma=sigma,ratio=ratio,
        Z=Z,h=h,nw=nw,init_c=init_c,density=density,weighted=weighted,coupling=coupling,tail_a=tail_a,iterations=log,centers=centers.tolist(),coefficients=coeff.tolist(),
        sampled_z=z.tolist(),sampled_generator=None if saved is None else saved.tolist())


if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser();parser.add_argument('--sigma',type=float,default=1.)
    parser.add_argument('--ratio',type=float,default=1.);parser.add_argument('--Z',type=float,default=12.)
    parser.add_argument('--h',type=float,default=.5);parser.add_argument('--nw',type=int,default=120)
    parser.add_argument('--init-c',type=float,default=0.)
    parser.add_argument('--density',type=int,default=2);parser.add_argument('--weighted',action='store_true')
    parser.add_argument('--coupling',choices=['symmetric','asymmetric','asymmetric_reflect','quantile'],default='symmetric')
    parser.add_argument('--tail-a',type=float,default=0.)
    args=parser.parse_args()
    result=search(**vars(args))
    suffix='' if args.init_c==0 else f'_init{args.init_c:g}'
    if args.density!=2:suffix+=f'_dense{args.density}'
    if args.weighted:suffix+='_weighted'
    if args.coupling!='symmetric':suffix+='_'+args.coupling
    if args.tail_a>0:suffix+=f'_tail{args.tail_a:g}'
    filename=f'coupling_log_policy_sigma{args.sigma:g}_ratio{args.ratio:g}{suffix}.json'
    with open(filename,'w') as out:json.dump(result,out,indent=2)
    print(filename,flush=True)
