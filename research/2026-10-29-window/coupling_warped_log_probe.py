"""Exploratory safe log-generator policy iteration; NOT a certificate.

Uses smooth periodic Fourier profiles after a circle Mobius warp, so the
normalized shape can develop narrow layers. Finite state/mark/target sampling
and midpoint quadrature are not rigorous continuum inequalities.
"""
import argparse
import json
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import lil_matrix


def run(sigma=1.0, contrast=2.0, N=101, M=12, J=120, warp=1.0,
        shift=0.0, bound=30.0, target=-2.0, iterations=8, out="probe", initialize=""):
    p=1+sigma
    beta=1/p
    modes=np.arange(1,M+1)
    nf=2*M

    def warp_theta(th):
        th=np.asarray(th)
        t=np.tan(np.pi*th/2)
        r=warp*t+shift
        a=2*np.arctan(r)/np.pi
        da=warp*(1+t*t)/(1+r*r)
        return a, da

    def inverse_theta(th):
        return 2*np.arctan((np.tan(np.pi*np.asarray(th)/2)-shift)/warp)/np.pi

    def basis(th):
        a,_=warp_theta(th)
        ang=np.pi*np.asarray(a)[...,None]*modes
        return np.concatenate([np.cos(ang),np.sin(ang)],axis=-1)

    def deriv(th):
        a,da=warp_theta(th)
        ang=np.pi*np.asarray(a)[...,None]*modes
        return np.concatenate([-np.pi*modes*np.sin(ang),
                               np.pi*modes*np.cos(ang)],axis=-1)*np.asarray(da)[...,None]

    th0=-1+(np.arange(N)+.5)*2/N
    theta=np.unique(np.r_[th0,inverse_theta(th0),0.0])
    theta.sort()
    n=len(theta)
    z=theta/(1-np.abs(theta)**p)**beta

    def logS(zv):
        zv=np.asarray(zv)
        with np.errstate(divide="ignore"):
            return np.logaddexp(0,2*p*np.log(np.abs(zv)))/(2*p)

    def ratio_theta(zv):
        zv=np.asarray(zv)
        with np.errstate(divide="ignore"):
            return np.sign(zv)*np.exp(-np.logaddexp(0,-p*np.log(np.abs(zv)))/p)

    ls=logS(z)
    S=np.exp(ls)
    B=basis(theta)
    DB=deriv(theta)
    small=1e-5
    edges=np.exp(np.linspace(np.log(small),28,J+1))
    marks=np.sqrt(edges[:-1]*edges[1:])
    weights=(edges[:-1]**(-sigma)-edges[1:]**(-sigma))/sigma
    marks=np.r_[small,marks]
    weights=np.r_[small**(-sigma)/(2-sigma),weights]
    nj=len(marks)
    zp=z[:,None]+S[:,None]*marks
    zm=z[:,None]-S[:,None]*marks
    q0=(logS(zp)+logS(zm))/2-ls[:,None]
    qb=(basis(ratio_theta(zp))+basis(ratio_theta(zm)))/2-B[:,None,:]
    radial=beta*z*S**sigma/(1+np.abs(z)**(2*p))
    speed=-beta*z*z*S**sigma*(1+np.abs(z)**p)**(-1-beta)
    policy=np.full(n,target)
    reflection=q0<0
    if initialize:
        initial=json.loads(Path(initialize).read_text())
        if initial["M"]!=M or initial["warp"]!=warp or initial["shift"]!=shift:
            raise ValueError("Initial basis parameters must match")
        initial_coeff=np.array(initial["coefficients"])
        reflection=(q0+qb@initial_coeff)<0
        old_theta=np.array(initial["theta"])
        old_policy=np.array([np.inf if u is None else u for u in initial["policy"]])
        for i,th in enumerate(theta):
            policy[i]=old_policy[np.abs(old_theta-th).argmin()]
    aux0=nf
    margin=aux0+n*nj
    nvar=margin+1
    output=Path(__file__).with_name(out)
    stream=output.with_suffix(".jsonl")
    metadata=dict(sigma=sigma,contrast=contrast,N=N,actual_N=n,M=M,J=J,
                  warp=warp,shift=shift,bound=bound,target=target,
                  iterations=iterations,initialize=initialize,small=small,log_mark_max=28,
                  status="floating point finite discretization, NOT certificate")

    def remainder(d):
        if not np.isfinite(d): return np.ones(nj)
        if d<=1e-12: return np.zeros(nj)
        return 1-.5*(np.minimum(1,(marks/np.maximum(abs(marks+2*d),1e-300))**p)
                    +np.minimum(1,(marks/np.maximum(abs(marks-2*d),1e-300))**p))

    def selected(zi,si,lsi,bi,u):
        if not np.isfinite(u) or abs(zi-u)<1e-12:
            return 0.,np.zeros(nf)
        d=abs(zi-u)/si
        rate=(2**sigma/sigma)*d**(-sigma)
        c=rate*(logS(u)+logS(2*zi-u)-2*lsi)
        a=rate*(basis(ratio_theta(u))+basis(ratio_theta(2*zi-u))-2*bi)
        return float(c),a

    reports=[]
    for iteration in range(iterations):
        rows=n*(nj+3)
        A=lil_matrix((rows,nvar))
        rhs=np.zeros(rows)
        rr=0
        for i in range(n):
            for j in range(nj):
                A[rr,:nf]=qb[i,j]
                A[rr,aux0+i*nj+j]=-1
                rhs[rr]=-q0[i,j]
                rr+=1
            c=radial[i]
            a=speed[i]*DB[i]
            ui=policy[i]
            sc,sa=selected(z[i],S[i],ls[i],B[i],ui)
            c+=sc
            a=a+sa
            d=abs(z[i]-ui)/S[i]
            rw=2*2**sigma*weights*remainder(d)*reflection[i]
            c+=rw@q0[i]
            a+=rw@qb[i]
            A[rr,:nf]=a
            A[rr,aux0+i*nj:aux0+(i+1)*nj]=2*(contrast-1)*weights
            A[rr,margin]=1
            rhs[rr]=-c
            rr+=1
            A[rr,:nf]=B[i]
            rhs[rr]=bound
            rr+=1
            A[rr,:nf]=-B[i]
            rhs[rr]=bound
            rr+=1
        eq=lil_matrix((1,nvar))
        eq[0,:nf]=basis(0.0)
        objective=np.zeros(nvar)
        objective[margin]=-1
        result=linprog(objective,A_ub=A.tocsr(),b_ub=rhs,A_eq=eq.tocsr(),b_eq=[0.],
                       bounds=[(-bound,bound)]*nf+[(0,None)]*(n*nj)+[(None,None)],
                       method="highs")
        report=dict(metadata,iteration=iteration,success=bool(result.success),
                    message=result.message)
        if not result.success:
            reports.append(report)
            with stream.open("a") as fp: fp.write(json.dumps(report)+"\n")
            print(json.dumps(report),flush=True)
            break
        coeff=result.x[:nf]
        qv=q0+qb@coeff
        reflection=qv<0
        base=radial+speed*(DB@coeff)+2*(contrast-1)*(np.maximum(qv,0)@weights)
        candidates=np.unique(np.r_[z,-np.geomspace(.01,1e4,50),
                                   np.geomspace(.01,1e4,50),0.])
        improved=np.empty(n)
        for i,zi in enumerate(z):
            opts=[(0.,zi),(2*2**sigma*(weights@np.minimum(qv[i],0)),np.inf)]
            for ui in candidates:
                d=abs(zi-ui)/S[i]
                if d<=1e-10: continue
                c,a=selected(zi,S[i],ls[i],B[i],ui)
                val=c+a@coeff+2*2**sigma*((weights*remainder(d))@np.minimum(qv[i],0))
                opts.append((float(val),ui))
            best=min(opts,key=lambda x:x[0])
            improved[i]=base[i]+best[0]
            policy[i]=best[1]
        dense_theta=np.linspace(-1+1e-7,1-1e-7,10001)
        vals=basis(dense_theta)@coeff
        report.update(margin=float(result.x[margin]),
                      improved_max=float(improved.max()),
                      improved_at=float(z[improved.argmax()]),
                      minpsi=float(vals.min()),maxpsi=float(vals.max()),
                      min_theta=float(dense_theta[vals.argmin()]))
        reports.append(report)
        record=dict(report,theta=theta.tolist(),z=z.tolist(),coefficients=coeff.tolist(),
                    policy=[None if not np.isfinite(u) else float(u) for u in policy],
                    sampled_generator=improved.tolist())
        output.with_suffix(".last.json").write_text(json.dumps(record,indent=2)+"\n")
        with stream.open("a") as fp: fp.write(json.dumps(report)+"\n")
        print(json.dumps(report),flush=True)
    return reports


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    for key,default,typ in [("sigma",1.,float),("contrast",2.,float),
                           ("N",101,int),("M",12,int),("J",120,int),
                           ("warp",1.,float),("shift",0.,float),
                           ("bound",30.,float),("target",-2.,float),
                           ("iterations",8,int),("out","coupling_warped_log_probe",str),
                           ("initialize","",str)]:
        ap.add_argument("--"+key,type=typ,default=default)
    run(**vars(ap.parse_args()))
