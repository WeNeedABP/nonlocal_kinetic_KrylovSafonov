"""Numerical profile helpers for explicitly labeled research diagnostics."""
import json,math
from pathlib import Path
import numpy as np
from numpy.polynomial.legendre import leggauss

class Profile:
    def __init__(self,path,product_order=24):
        self.data=json.loads(Path(path).read_text());d=self.data
        self.sigma=d['sigma'];self.m=1+self.sigma;self.centers=np.array(d['centers']);self.step=d['spline_step'];allcoeff=np.array(d['history'][-1]['coefficients']);self.tail_radius=d.get('tail_radius');self.tail_coefficient=float(allcoeff[-1]) if self.tail_radius is not None else 0.;self.coeff=allcoeff[:len(self.centers)];self.n=len(self.coeff)
        self.angles=np.array(d['collocation'])
        pad=np.pad(self.coeff,(4,4));ds=[float(np.abs(np.diff(pad,n=k)).max()) for k in [1,2,3]];h=self.step
        self.H1=math.ceil(self.m+ds[0]/h);self.H2=math.ceil(3*self.m+ds[1]/h**2+ds[0]/h);self.H3=math.ceil(40*self.m+ds[2]/h**3+3*ds[1]/h**2+ds[0]/h)
        if self.tail_radius is not None:
            R=self.tail_radius;M=self.m;aa=abs(self.tail_coefficient)
            self.H1+=aa*(M+1)*R**(-M-1);self.H2+=aa*(M+1)*(M+3)*R**(-M-2);self.H3+=aa*(M+1)*(M+3)*(M+5)*R**(-M-3)
        edges=np.array(d['edges']);nodes,qw=leggauss(product_order);u=(nodes+1)/2;self.qw=qw/2
        pos=(edges[:-1,None]**(-self.sigma)*(1-u)+edges[1:,None]**(-self.sigma)*u)**(-1/self.sigma);self.samples=np.r_[-pos[::-1,::-1],pos]
    def g(self,x,order=0):
        x=np.asarray(x);u=np.maximum(1-x*x/9,0);P=x*x+u**4;Pp=2*x-8*x/9*u**3;Ppp=2-8/9*u**3+48*x*x/81*u**2
        if order==0:out=self.m/2*np.log(P)
        elif order==1:out=self.m/2*Pp/P
        else:out=self.m/2*(Ppp/P-(Pp/P)**2)
        t=(np.arcsinh(x)-self.centers[0])/self.step;k=np.floor(t).astype(int)
        for off in [-1,0,1,2]:
            j=k+off;valid=(j>=0)&(j<self.n);c=self.coeff[np.clip(j,0,self.n-1)]*valid;a=t-j;v=np.abs(a)
            B=np.where(v<1,2/3-v*v+v**3/2,np.where(v<2,(2-v)**3/6,0));Bp=np.where(v<1,-2*v+1.5*v*v,np.where(v<2,-(2-v)**2/2,0))*np.sign(a)/self.step
            if order==0:out=out+c*B
            elif order==1:out=out+c*Bp/np.sqrt(1+x*x)
            else:
                Bpp=np.where(v<1,-2+3*v,np.where(v<2,2-v,0))/self.step**2
                out=out+c*(Bpp/(1+x*x)-Bp*x/(1+x*x)**1.5)
        if self.tail_radius is not None:
            R=self.tail_radius;Q=R*R+x*x;M=self.m
            tail=-x*Q**(-(M+1)/2) if order==0 else ((M*x*x-R*R)*Q**(-(M+3)/2) if order==1 else (M+1)*x*(3*R*R-M*x*x)*Q**(-(M+5)/2))
            out=out+self.tail_coefficient*tail
        return out
    def capture(self,z):
        d=self.data;i=int(np.abs(self.angles-z).argmin());plan=d['final_plans'][i];labels=d.get('exact_controls');
        if 'floor' in plan:plan=plan['floor']
        if 'source_floor_plan' in plan:
            original=json.loads(Path(d['source']).read_text());plan=original['final_plans'][plan['source_floor_plan']];labels=original['exact_controls']
        g=float(self.g(z));s=self.sigma
        if 'exact_index' in plan:
            label=labels[plan['exact_index']]
            if label[0]=='sync':return 0.
            if label[0]=='kp6':
                a=z-label[1]
                return 0. if abs(a)<=.2 else float(2**s/s*abs(a)**(-s)*(self.g(z+a)+self.g(z-a)-2*g))
            k,a=label[1:];rate=2**(1+s)/s*abs(a)**(-s)*((k-1)**(-s)-k**(-s))
            return float(rate*((k-1)*(self.g(z-a)-g)+self.g(z+(k-1)*a)-g))
        ii=np.array(plan['rows']);jj=np.array(plan['cols']);mass=np.array(plan['mass']);off=ii!=jj;ii=ii[off];jj=jj[off];mass=mass[off]
        delta=self.samples[ii,:,None]-self.samples[jj,None,:]
        return float(mass@np.einsum('a,b,lab->l',self.qw,self.qw,self.g(z+delta)-g))
