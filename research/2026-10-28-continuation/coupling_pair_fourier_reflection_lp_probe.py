"""Exploratory Fourier collocation; not a continuous-generator certificate."""
import argparse,json,numpy as np
from pathlib import Path
from scipy.optimize import linprog,brentq
from scipy.integrate import quad
from scipy.sparse import lil_matrix

def probe(sigma=1.,contrast=2.,alpha=.01,N=161,M=12,J=70,target=-2.,iterations=5,small=1e-3,reflection=False):
 p=1+sigma;beta=1/p;h=2/N;theta=-1+(np.arange(N)+.5)*h
 z=theta/(1-np.abs(theta)**p)**(1/p);S=(1+np.abs(z)**(2*p))**(1/(2*p))
 modes=np.arange(1,M+1); nf=2*M+1
 def basis(th):return np.r_[1.,np.cos(np.pi*modes*th),np.sin(np.pi*modes*th)]
 def deriv(th):return np.r_[0.,-np.pi*modes*np.sin(np.pi*modes*th),np.pi*modes*np.cos(np.pi*modes*th)]
 B=np.array([basis(th) for th in theta]); DB=np.array([deriv(th) for th in theta])
 def ev(x,scale):
  ss=(1+abs(x)**(2*p))**(1/(2*p));th=x/(1+abs(x)**p)**(1/p)
  return (ss/scale)**alpha*basis(th)
 edges=np.geomspace(small,1e5,J+1);marks=np.sqrt(edges[:-1]*edges[1:]);weights=(edges[:-1]**(-sigma)-edges[1:]**(-sigma))/sigma
 marks=np.r_[small,marks];weights=np.r_[small**(-sigma)/(2-sigma),weights];J=len(marks)
 q=lambda t:abs(1+t)**alpha+abs(1-t)**alpha-2
 root=brentq(q,1+1e-10,10);P=quad(lambda t:q(t)*t**(-1-sigma),root,np.inf,epsabs=1e-10)[0]
 policy=np.full(N,target,dtype=float); aux0=nf;margin=aux0+N*J;nvar=margin+1
 qrows=np.array([[(ev(zi+ss*w,ss)+ev(zi-ss*w,ss))/2-B[i] for w in marks] for i,(zi,ss) in enumerate(zip(z,S))])
 radial=beta*z*S**sigma/(1+np.abs(z)**(2*p));speed=-beta*z*z*S**sigma*(1+np.abs(z)**p)**(-1-1/p)
 reflect_mask=qrows[:,:,0]<0
 def remain(d):
  if not np.isfinite(d):return np.ones(J)
  if d<1e-12:return np.zeros(J)
  return 1-.5*(np.minimum(1,(marks/np.maximum(abs(marks+2*d),1e-300))**(1+sigma))+np.minimum(1,(marks/np.maximum(abs(marks-2*d),1e-300))**(1+sigma)))
 for iteration in range(iterations):
  nr=N*(J+3)+1;A=lil_matrix((nr,nvar));rhs=np.zeros(nr);rr=0
  for i,(zi,ss) in enumerate(zip(z,S)):
   for j,w in enumerate(marks):
    A[rr,:nf]=qrows[i,j];A[rr,aux0+i*J+j]=-1;rr+=1
   row=alpha*radial[i]*B[i]+speed[i]*DB[i]
   ui=policy[i];d=abs(zi-ui)/ss
   if np.isfinite(d) and d>1e-12:row+=(2**sigma/sigma)*d**(-sigma)*(ev(ui,ss)+ev(2*zi-ui,ss)-2*B[i])
   if reflection:row+=2*2**sigma*((weights*remain(d)*reflect_mask[i])@qrows[i])
   A[rr,:nf]=row;A[rr,aux0+i*J:aux0+(i+1)*J]=2*(contrast-1)*weights;A[rr,margin]=1;rr+=1
   A[rr,:nf]=-B[i];rhs[rr]=-1e-4;rr+=1
   A[rr,:nf]=B[i];rhs[rr]=100;rr+=1
  # Exact glued boundary, harmless for a smooth basis and separately checked.
  A[rr,:nf]=-beta*deriv(1)+((contrast-1)*P+(2**sigma/sigma)*(2**alpha-2))*basis(1);A[rr,margin]=1
  eq=lil_matrix((1,nvar));eq[0,:nf]=basis(0)
  obj=np.zeros(nvar);obj[margin]=-1
  out=linprog(obj,A_ub=A.tocsr(),b_ub=rhs,A_eq=eq.tocsr(),b_eq=[1],bounds=[(None,None)]*nf+[(0,None)]*(N*J)+[(None,None)],method='highs')
  report={'sigma':sigma,'contrast':contrast,'alpha':alpha,'N':N,'M':M,'J':J,'small':small,'target':target,'reflection':reflection,'iteration':iteration,'success':bool(out.success)}
  if not out.success:report['message']=out.message
  else:
   coeff=out.x[:nf];values=B@coeff;dense=np.array([basis(th)@coeff for th in np.linspace(-1,1,2001)])
   report.update(margin=float(out.x[margin]),minf=float(values.min()),min_theta=float(theta[values.argmin()]),dense_min=float(dense.min()),maxf=float(values.max()),boundary=float(basis(1)@coeff),P=P)
   qvalues=qrows@coeff;reflect_mask=qvalues<0
   us=np.r_[z,[-100.,-20.,-10.,-5.,-2.,-1.,-.5,0.,.5,1.,2.,5.,10.,20.,100.]]
   for i,zi in enumerate(z):
    vals=[(0.,zi)]
    if reflection:vals.append((2*2**sigma*(weights@np.minimum(qvalues[i],0)),float("inf")))
    for u in us:
     d=abs(zi-u)/S[i]
     if d>1e-10:
      cost=(2**sigma/sigma)*(((ev(u,S[i])+ev(2*zi-u,S[i])-2*B[i])@coeff)/d**sigma)
      if reflection:cost+=2*2**sigma*((weights*remain(d))@np.minimum(qvalues[i],0))
      vals.append((cost,u))
    policy[i]=min(vals)[1]
   Path(__file__).with_name(f"coupling_pair_fourier_s{sigma:g}_c{contrast:g}_a{alpha:g}_N{N}_M{M}_J{J}_t{target:g}_{reflection}.last.json").write_text(json.dumps(dict(report, theta=theta.tolist(), z=z.tolist(), coefficients=coeff.tolist(), policy=[None if not np.isfinite(u) else float(u) for u in policy]), indent=2)+"\n")
  print(json.dumps(report),flush=True)
 return report

if __name__=='__main__':
 parser=argparse.ArgumentParser();parser.add_argument('--sigma',type=float,default=1);parser.add_argument('--contrast',type=float,default=2);parser.add_argument('--alpha',type=float,default=.01);parser.add_argument('--N',type=int,default=161);parser.add_argument('--M',type=int,default=12);parser.add_argument('--J',type=int,default=70);parser.add_argument('--target',type=float,default=-2);parser.add_argument('--iterations',type=int,default=5);parser.add_argument('--small',type=float,default=1e-3);parser.add_argument('--reflection',action='store_true')
 probe(**vars(parser.parse_args()))
