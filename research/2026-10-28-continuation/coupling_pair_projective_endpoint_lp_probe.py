"""REJECTED ENDPOINT-CELL PROBE: overcounts a thin killing layer. Historical only."""
import argparse,json,numpy as np
from pathlib import Path
from scipy.optimize import linprog,brentq
from scipy.integrate import quad
from scipy.sparse import lil_matrix

def probe(sigma=1.,contrast=2.,alpha=.01,N=120,J=70,target=-2.,iterations=5,small=1e-3):
 p=1+sigma; beta=1/p
 theta=np.linspace(-1,1,N,endpoint=False); h=2/N
 z=np.zeros(N);z[1:]=theta[1:]/(1-np.abs(theta[1:])**p)**(1/p)
 S=(1+np.abs(z)**(2*p))**(1/(2*p))
 edges=np.geomspace(small,1e5,J+1); marks=np.sqrt(edges[:-1]*edges[1:]); weights=(edges[:-1]**(-sigma)-edges[1:]**(-sigma))/sigma
 # One extra positive-part variable represents the quadratic small-mark term.
 marks=np.r_[small,marks]; weights=np.r_[small**(-sigma)/(2-sigma),weights]; J=len(marks)
 def coords(x):
  ss=(1+abs(x)**(2*p))**(1/(2*p)); th=x/(1+abs(x)**p)**(1/p)
  return th,ss
 def ev(x,scale):
  th,ss=coords(x); pos=(th+1)/h; i=int(np.floor(pos))%N; f=pos-np.floor(pos)
  fac=(ss/scale)**alpha
  return {i:(1-f)*fac,(i+1)%N:f*fac}
 def add(row,dic,fac=1):
  for k,v in dic.items():row[k]=row.get(k,0)+fac*v
 q=lambda t:abs(1+t)**alpha+abs(1-t)**alpha-2
 root=brentq(q,1+1e-10,10)
 P=quad(lambda t:q(t)*t**(-1-sigma),root,np.inf,epsabs=1e-10)[0]
 policy=np.full(N,target,dtype=float)
 aux0=N; margin=aux0+(N-1)*J;nvar=margin+1
 for iteration in range(iterations):
  rows=[];rhs=[]
  # Glued projective boundary: exact power tail, periodic angular derivative.
  speed=-beta
  row={0:speed/h+(contrast-1)*P+(2**sigma/sigma)*(2**alpha-2),N-1:-speed/h,margin:1}
  rows.append(row);rhs.append(0)
  for i in range(1,N):
   zi=z[i];ss=S[i];ai=aux0+(i-1)*J
   for j,w in enumerate(marks):
    row={i:-1,ai+j:-1}; add(row,ev(zi+ss*w,ss),.5);add(row,ev(zi-ss*w,ss),.5)
    rows.append(row);rhs.append(0)
   radial=beta*zi*ss**sigma/(1+abs(zi)**(2*p))
   speed=-beta*zi*zi*ss**sigma*(1+abs(zi)**p)**(-1-1/p)
   row={i:alpha*radial+speed/h,(i-1)%N:-speed/h,margin:1}
   ui=policy[i]; d=abs(zi-ui)/ss
   if d>1e-12:
    rate=2**sigma/sigma*d**(-sigma)
    add(row,ev(ui,ss),rate);add(row,ev(2*zi-ui,ss),rate);row[i]=row.get(i,0)-2*rate
   for j,w in enumerate(weights):row[ai+j]=2*(contrast-1)*w
   rows.append(row);rhs.append(0)
  A=lil_matrix((len(rows),nvar))
  for rr,row in enumerate(rows):
   for cc,v in row.items():A[rr,cc]=v
  eq=lil_matrix((1,nvar));eq[0,N//2]=1
  obj=np.zeros(nvar);obj[margin]=-1
  bounds=[(1e-4,100)]*N+[(0,None)]*((N-1)*J)+[(None,None)]
  out=linprog(obj,A_ub=A.tocsr(),b_ub=rhs,A_eq=eq.tocsr(),b_eq=[1],bounds=bounds,method='highs')
  report={'sigma':sigma,'contrast':contrast,'alpha':alpha,'N':N,'J':J,'small':small,'target':target,'iteration':iteration,'success':bool(out.success)}
  if not out.success:report['message']=out.message
  else:
   report.update(margin=float(out.x[margin]),minf=float(out.x[:N].min()),min_theta=float(theta[out.x[:N].argmin()]),boundary=float(out.x[0]),P=P)
   def val(x,scale):return sum(out.x[k]*v for k,v in ev(x,scale).items())
   us=np.r_[z[1:],[-20.,-10.,-5.,-2.,-1.,-.5,0.,.5,1.,2.,5.,10.,20.]]
   for i in range(1,N):
    vals=[(0.,z[i])]
    for u in us:
     d=abs(z[i]-u)/S[i]
     if d>1e-10:vals.append(((val(u,S[i])+val(2*z[i]-u,S[i])-2*out.x[i])/d**sigma,u))
    policy[i]=min(vals)[1]
   Path(__file__).with_suffix(".last.json").write_text(json.dumps(dict(report, theta=theta.tolist(), z=z.tolist(), f=out.x[:N].tolist(), policy=policy.tolist()), indent=2)+"\n")
  print(json.dumps(report),flush=True)
 return report

if __name__=='__main__':
 parser=argparse.ArgumentParser();parser.add_argument('--sigma',type=float,default=1);parser.add_argument('--contrast',type=float,default=2);parser.add_argument('--alpha',type=float,default=.01);parser.add_argument('--N',type=int,default=120);parser.add_argument('--J',type=int,default=70);parser.add_argument('--target',type=float,default=-2);parser.add_argument('--iterations',type=int,default=5);parser.add_argument('--small',type=float,default=1e-3)
 probe(**vars(parser.parse_args()))
