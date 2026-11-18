"""Finite-output quadrature probe for the full interval optimizer, not a proof."""
import numpy as np
from scipy.special import ndtr
from scipy.stats import norm

def setup(z,m,col,a,ell=1.8,ny=12001):
    z=np.array(z);m=np.array(m);m=m/m.sum();col=np.array(col);a=np.array(a)
    y=np.linspace(min(z)-10,max(z)+10,ny);dy=y[1]-y[0]
    dens=norm.pdf(y[:,None]-z)*m
    cuts=sorted(set([ell-1,1]+[float(x) for x in a[col==0] if ell-1<=x<=1]+[float(ell-x) for x in a[col==1] if ell-1<=ell-x<=1]))
    cuts=np.array(cuts)
    costs=np.array([np.sum(dens*np.maximum(a-np.where(col==0,c,ell-c),0),axis=1) for c in cuts])
    pick=np.argmin(costs,axis=0);c0=cuts[pick];ci=np.where(col[None,:]==0,c0[:,None],ell-c0[:,None])
    gamma=np.zeros_like(dens)
    active=a[None,:]>ci+1e-9;kink=np.abs(a[None,:]-ci)<1e-9
    A=[np.sum(dens*active*(col==i),axis=1) for i in [0,1]]
    K=[np.sum(dens*kink*(col==i),axis=1) for i in [0,1]]
    mass=np.maximum(A[0],A[1])
    for i in [0,1]:
        frac=np.divide(mass-A[i],K[i],out=np.zeros_like(mass),where=K[i]>0)
        gamma+=active*(col==i)+kink*(col==i)*frac[:,None]
    gi=norm.pdf(y[:,None]-z)
    tangent=np.trapezoid(gi*gamma,y,axis=0)
    source=np.trapezoid(gi*np.maximum(a[None,:]-ci,0),y,axis=0)
    return y,ci,tangent,source,m,a,col

def curve(y,ci_i,center):
    cuts=np.unique(np.r_[0,ci_i,1])
    cuts=cuts[(cuts>=0)&(cuts<=1)]
    g=norm.pdf(y-center)
    vals=np.array([np.trapezoid(g*np.maximum(b-ci_i,0),y) for b in cuts])
    return cuts,vals

def inverse(cuts,vals,target,side='max'):
    eps=1e-11
    if target < -eps or target > vals[-1]+eps:return None
    target=max(0,min(target,vals[-1]))
    inds=np.where(np.abs(vals-target)<eps)[0]
    if len(inds):return cuts[inds[-1 if side=='max' else 0]]
    j=np.searchsorted(vals,target)-1
    return cuts[j]+(target-vals[j])*(cuts[j+1]-cuts[j])/(vals[j+1]-vals[j])

def maxsum(c1,v1,c2,v2,target):
    out=[]
    for b,val in zip(c1,v1):
        x=inverse(c2,v2,target-val)
        if x is not None:out.append((b+x,b,x))
    for b,val in zip(c2,v2):
        x=inverse(c1,v1,target-val)
        if x is not None:out.append((b+x,x,b))
    return max(out) if out else None

def probe(z,m,col,a,h,ell=1.8):
    y,ci,t,s,m,a,col=setup(z,m,col,a,ell)
    D=[];rec=[]
    for j in range(len(z)):
        cp,vp=curve(y,ci[:,j],z[j]+h);cm,vm=curve(y,ci[:,j],z[j]-h)
        best=maxsum(cp,vp,cm,vm,2*s[j])
        if best is None:return None
        D.append(best[0]-2*a[j]);rec.append(best[1:])
    D=np.array(D)
    pos=np.sum(m*t*np.maximum(D,0));neg=-np.sum(m*t*np.minimum(D,0))
    return dict(D=D,t=t,source=s,m=m,receivers=rec,pos=pos,neg=neg,ratio=neg/pos if pos>1e-13 else np.inf,plain=np.sum(m*t*D))

if __name__=='__main__':
    cases=[
    ([-3,-1,3],[.49,.02,.49],[0,0,1],[1,.93,1]),
    ([-5,-1,5],[.499,.002,.499],[0,0,1],[1,.93,1]),
    ([-4,0,4],[.499,.002,.499],[0,0,1],[1,.93,1]),
    ([-3,1,3],[.49,.02,.49],[0,0,1],[1,.93,1]),
    ([-4,-2,4],[.49,.02,.49],[0,0,1],[1,.91,1]),
    ([-4,-2,2,4],[.49,.01,.01,.49],[0,0,1,1],[1,.92,.92,1])]
    for ca in cases:
        for h in [.1,.3,.6,1.0,2.0]:
            r=probe(*ca,h)
            if r is not None:print(ca,'h',h,'D',r['D'],'t',r['t'],'ratio',r['ratio'],'plain',r['plain'])
