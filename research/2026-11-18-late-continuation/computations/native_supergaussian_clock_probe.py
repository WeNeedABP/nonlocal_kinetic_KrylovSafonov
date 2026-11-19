"""Finite-grid diagnostic for NSG31; not a proof or target counterexample."""
import json, math, numpy as np
from scipy.optimize import linprog

def min_t(logp, logm, ell, upper, cap=1.0, n=2):
    # Exact convex minimization at n=2; q is minimized at one endpoint.
    assert n >= 2 and 1 <= cap < 2
    ans=np.full(np.broadcast_shapes(logp.shape,logm.shape),np.inf)
    lp=np.broadcast_to(logp,ans.shape); lm=np.broadcast_to(logm,ans.shape)
    if cap == 1:
        # Exact separated cap formula, stable also as n tends to infinity.
        for q in (ell,upper):
            rr=1+ell/q; lr=math.log(rr)
            fs=[]
            for ll in (lp,lm):
                f=np.empty_like(ll); low=ll<=lr
                f[low]=q*np.expm1(ll[low])
                if np.isinf(n):
                    f[~low]=ell+q*rr*(ll[~low]-lr)
                else:
                    f[~low]=ell-q*(n-1)*rr*np.expm1((lr-ll[~low])/(n-1))
                fs.append(f)
            ans=np.minimum(ans,fs[0]+fs[1])
        return ans
    for q in (ell,upper):
        cand=[]
        for sign in (-1,1): # D<=0 uses q+ell; D>=0 uses q-ell
            k=q-sign*ell
            if k == 0:
                x=np.zeros_like(lp); y=np.zeros_like(lm)
            else:
                x=np.exp(np.minimum(math.log(cap),(math.log(k/q)-lp)/(n-1)))
                y=np.exp(np.minimum(math.log(cap),(math.log(k/q)-lm)/(n-1)))
            total=x+y
            ok=total<=2+1e-11 if sign==-1 else total>=2-1e-11
            xx=np.where(x>0,np.log(np.maximum(x,1e-300)),-np.inf)
            yy=np.where(y>0,np.log(np.maximum(y,1e-300)),-np.inf)
            recv=np.exp(np.minimum(700,lp+n*xx))+np.exp(np.minimum(700,lm+n*yy))
            value=q*(recv-2-n*(total-2))+n*ell*np.abs(total-2)
            cand.append(np.where(ok,value,np.inf))
        # Sum=2 face; exact unconstrained x=2 Rm/(Rp+Rm).
        x=2/(1+np.exp(np.clip((lp-lm)/(n-1),-700,700)))
        x=np.clip(x,2-cap,cap); y=2-x
        recv=np.exp(np.minimum(700,lp+n*np.log(x)))+np.exp(np.minimum(700,lm+n*np.log(y)))
        cand.append(q*(recv-2))
        ans=np.minimum(ans,np.minimum.reduce(cand))
    return ans

def radial_integral(points, sigma, p, upper, cap, nw=2000,n=2):
    # s=e^l; both signs agree by swapping receivers. Resolve the local
    # score scale, evaluate power differences with expm1/log1p, and
    # integrate a true quadratic small-mark asymptote below the grid.
    vals=[]
    for u,v in points:
        aa=1+u*u+v*v
        phi=aa**(p/2)
        grad=p*aa**(p/2-1)*u
        hess=p*aa**(p/2-1)+p*(p-2)*aa**(p/2-2)*u*u
        local=max(1.,abs(grad),math.sqrt(hess))
        # The cap=1+eta boundary minimizer is legal for score below eta.
        tiny=1e-5 if cap==1 else min(1e-5,(cap-1)/30)
        lower=tiny/local
        logs=np.linspace(math.log(lower),10,nw)
        s=np.exp(logs)
        lp=-phi*np.expm1((p/2)*np.log1p((s*s+2*u*s)/aa))
        lm=-phi*np.expm1((p/2)*np.log1p((s*s-2*u*s)/aa))
        t=min_t(lp,lm,1.,upper,cap,n=n)
        small=np.maximum(np.abs(lp),np.abs(lm))<1e-3
        if cap==1:
            z=np.expm1(lp[small])+np.expm1(lm[small])
            t[small]=np.minimum(z,upper*z)
            coef=grad*grad-hess
            coef=min(coef,upper*coef)
        else:
            xi=(lp-lm)/2
            face=small & (np.abs(np.tanh(xi/(n-1))) <= cap-1)
            # log cosh evaluated without cancellation near zero.
            lc=np.log1p(2*np.sinh(xi[face]/(2*(n-1)))**2)
            z=2*np.expm1((lp[face]+lm[face])/2-(n-1)*lc)
            t[face]=np.minimum(z,upper*z)
            coef=-upper*(grad*grad/(n-1)+hess)
        small_tail=2*coef*lower**(2-sigma)/(2-sigma)
        vals.append(2*np.trapezoid(t*np.exp(-sigma*logs),logs)+small_tail)
    return np.array(vals)

def shape(points,sigma,p,eps):
    avec=np.array([1+1/sigma,1/sigma])
    a=np.diag(avec); b=np.ones((2,1))
    gam=(b@b.T-eps*np.eye(2))/(avec[:,None]+avec[None,:])
    eig,vec=np.linalg.eigh(gam)
    if eig.min()<=0: return None
    inv=vec@np.diag(eig**-.5)@vec.T
    bb=(inv@b)[:,0]; unit=bb/np.linalg.norm(bb)
    rot=np.column_stack([unit,np.array([-unit[1],unit[0]])])
    dd=rot.T@inv@(a@gam+gam@a)@inv@rot
    pp=np.asarray(points); rr=1+np.sum(pp*pp,axis=1)
    quad=np.einsum("bi,ij,bj->b",pp,dd,pp)
    sh=-avec.sum()+p/2*rr**(p/2-1)*quad
    return sh,dd,eig

def run():
    rows=[]
    for sigma in (1.25,1.5,1.75):
        pc=sigma/(sigma-1)
        for p in (pc+.5,pc+2):
            # Moderate and far normalized outputs, with physical direction first.
            radii=np.unique(np.r_[0,np.geomspace(.025,20,32)])
            angles=np.linspace(0,math.pi,29,endpoint=True)
            points=np.array([(r*math.cos(a),r*math.sin(a)) for r in radii for a in angles])
            for upper in (1.,2.,5.,10.):
                for cap in (1.,1.00001):
                    ii=radial_integral(points,sigma,p,upper,cap)
                    for eps in (.002,.01,.03,.05):
                        shp=shape(points,sigma,p,eps)
                        if shp is None:continue
                        sh,dd,eig=shp
                        # gamma >= shape - c*I, optimize c>=0.
                        fit=linprog([0,1],A_ub=np.column_stack([-ii,-np.ones(len(ii))]),b_ub=-sh,bounds=[(0,None),(None,None)],method="highs")
                        if fit.success:
                            c,gamma=fit.x
                            worst=int(np.argmax(sh-c*ii))
                            rows.append(dict(sigma=sigma,p=p,upper=upper,cap=cap,epsilon=eps,gamma_grid=float(gamma),physical_scale=float(c),worst_output=points[worst].tolist(),min_gramian_eig=float(eig.min()),note="v2: stabilized ratios and analytic small-mark tail; grid diagnostic only, no interval certificate"))
    with open("research/2026-11-18-late-continuation/computations/native_supergaussian_clock_probe.json","w") as f:json.dump(rows,f,indent=2)
    for sigma in (1.25,1.5,1.75):
      for upper in (1.,2.,5.,10.):
        rr=[r for r in rows if r["sigma"]==sigma and r["upper"]==upper]
        if rr: print(min(rr,key=lambda r:r["gamma_grid"]))
if __name__=="__main__":run()

