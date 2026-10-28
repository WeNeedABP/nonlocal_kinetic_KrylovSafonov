"""Exploratory discretization only; not a continuous-generator certificate."""
import argparse, json, numpy as np
from pathlib import Path
from scipy.optimize import linprog
from scipy.sparse import lil_matrix

def probe(sigma=1., contrast=1., alpha=.05, R=20., N=161, J=60, target=-2., iterations=1):
    z=np.linspace(-R,R,N); step=z[1]-z[0]
    # phi is linearly interpolated at these nodes, with a common power tail.
    tail=N; aux0=N+1; margin=aux0+N*J; nvar=margin+1
    edges=np.geomspace(step/3,1e5,J+1)
    marks=np.sqrt(edges[:-1]*edges[1:])
    weights=(edges[:-1]**(-sigma)-edges[1:]**(-sigma))/sigma
    def ev(x):
        if x<=-R or x>=R: return {tail:abs(x)**alpha}
        j=int(np.floor((x+R)/step)); t=(x-z[j])/step
        return {j:1-t,j+1:t}
    def add(row, dic, fac=1):
        for k,v in dic.items(): row[k]=row.get(k,0)+fac*v
    policy=np.full(N,target,dtype=float)
    for iteration in range(iterations):
      rows=[]; rhs=[]
      for i,zi in enumerate(z):
        # Positive centered differences for the conservative residual Pucci bound.
        for j,w in enumerate(marks):
            row={i:-1,aux0+i*J+j:-1}
            add(row,ev(zi+w),.5);add(row,ev(zi-w),.5)
            rows.append(row);rhs.append(0)
        row={i:alpha*zi/(1+sigma), margin:(1+abs(zi))**(alpha-sigma)}
        if 0<i<N-1:
            # Monotone generator discretization for the always nonpositive ratio drift.
            row[i]=row.get(i,0)-zi*zi/((1+sigma)*step)
            row[i-1]=row.get(i-1,0)+zi*zi/((1+sigma)*step)
        else:
            # Exact derivative of the assigned tail at the two endpoints.
            row[tail]=row.get(tail,0)-zi*zi/(1+sigma)*alpha*np.sign(zi)*abs(zi)**(alpha-1)
        ui=policy[i]; d=abs(zi-ui)
        if d>1e-10:
            rate=2**sigma/sigma*d**(-sigma)
            add(row,ev(ui),rate);add(row,ev(2*zi-ui),rate)
            row[i]=row.get(i,0)-2*rate
        # Synchronous coupling of the common residual leaves only |k1-k2|.
        for j,w in enumerate(weights):row[aux0+i*J+j]=2*(contrast-1)*w
        rows.append(row);rhs.append(0)
      A=lil_matrix((len(rows),nvar))
      for r,row in enumerate(rows):
        for c,v in row.items():A[r,c]=v
      eq=lil_matrix((3,nvar));eq[0,N//2]=1
      eq[1,0]=1;eq[1,tail]=-R**alpha
      eq[2,N-1]=1;eq[2,tail]=-R**alpha
      objective=np.zeros(nvar);objective[margin]=-1
      bounds=[(1e-5,100)]*(N+1)+[(0,None)]*(N*J)+[(None,None)]
      out=linprog(objective,A_ub=A.tocsr(),b_ub=rhs,A_eq=eq.tocsr(),b_eq=[1,0,0],bounds=bounds,method='highs')
      report={'sigma':sigma,'contrast':contrast,'alpha':alpha,'R':R,'N':N,'J':J,'target':target,'iteration':iteration,'success':bool(out.success),'message':out.message}
      if out.success:
        report.update(margin=float(out.x[margin]),tail=float(out.x[tail]),minphi=float(out.x[:N].min()),minz=float(z[out.x[:N].argmin()]))
        Path(__file__).with_suffix(".last.json").write_text(json.dumps(dict(report, z=z.tolist(), phi=out.x[:N].tolist(), tail=float(out.x[tail])), indent=2)+"\n")
        def val(x):return sum(out.x[k]*v for k,v in ev(x).items())
        for i,zi in enumerate(z):
            vals=[(0.,zi)]
            for u in z:
                if abs(zi-u)>1e-10:vals.append(((val(u)+val(2*zi-u)-2*out.x[i])/abs(zi-u)**sigma,u))
            policy[i]=min(vals)[1]
      print(json.dumps(report),flush=True)
    return report

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--sigma',type=float,default=1);p.add_argument('--contrast',type=float,default=1);p.add_argument('--alpha',type=float,default=.05);p.add_argument('--R',type=float,default=20);p.add_argument('--N',type=int,default=161);p.add_argument('--J',type=int,default=60);p.add_argument('--target',type=float,default=-2);p.add_argument('--iterations',type=int,default=1)
    probe(**vars(p.parse_args()))
