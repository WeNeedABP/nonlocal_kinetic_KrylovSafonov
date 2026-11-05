"""Exact finite Taylor-coefficient check for MCO2; supplementary certificate."""
from fractions import Fraction as F
from itertools import product
from math import comb
import json
u=(-2,-1,0,1,2)
p=(F(1,5),)*5
q=(F(1,10),F(1,10),F(6,10),F(1,10),F(1,10))
mu=(0,1,-2,1,0);nu=(1,0,-2,0,1)
def prod(values):
 r=F(1)
 for v in values:r*=v
 return r
def check(k):
 N=2*k; rows=list(product(range(5),repeat=k));rem=list(product(range(5),repeat=k-2))
 coeff=[F(0)]*4
 for i,j in product(range(5),repeat=2):
  if not mu[i]*nu[j]:continue
  for leftrest in rem:
   left=(i,j)+leftrest; sl=sum(u[z] for z in left);rl=sum(u[z]**2 for z in left)
   wl=prod(p[z] for z in leftrest)
   for right in rows:
    dw=prod(q[z] for z in right)-prod(p[z] for z in right)
    if not dw:continue
    sr=sum(u[z] for z in right);rr=sum(u[z]**2 for z in right)
    R=F(rl+rr)-F((sl+sr)**2,N)
    pref=F(mu[i]*nu[j]*(u[i]-u[j])*(sl-sr),N)*wl*dw
    for r in range(4):coeff[r]+=pref*R**r
 B=F(1,N);poly=1-B+7*B**2-15*B**3
 prediction=F(3,2)*(-1)*poly*(-48)
 assert coeff[:3]==[0,0,0]
 assert coeff[3]==prediction
 return {'k':k,'raw_coefficients':[str(x) for x in coeff],'predicted_cubic_raw_coefficient':str(prediction),'group_multiplicity':comb(k,2)}
if __name__=='__main__':
 out={'scope':'Exact rational finite verification for k=2,3; general proof is MCO2.','results':[check(2),check(3)]}
 open('hilbert_circulation_exact_output_20261025c.json','w').write(json.dumps(out,indent=2)+'\n')
 print(json.dumps(out,indent=2))
