from math import *
def B(p,j):
 a=acos(-p)
 if j==1: amp=(a-sin(a)*cos(a))*2/pi-1
 else: amp=4/pi*(p*sin(j*a)/j + .5*(sin((j+1)*a)/(j+1)+sin((j-1)*a)/(j-1)))
 return amp**2/2
def v(p):
 a=asin(p)
 return 4/pi*(a/2-sin(2*a)/4+p*p*(pi/2-a))
def herm(n,j):
 if n<j:return 0.
 q=2
 for i in range(n):q*=(2*i+1)/(2*i+2)
 for i in range(j):q*=(n-i)/(n+1+i)
 return q

def solve(J=8,K=200,T=1e4):
 # dual variables b1,...,bJ,t, with -T<=b_j<=T
 constraints=[]
 for i in range(K+1):
  p=i/K
  constraints.append(([-B(p,j) for j in range(1,J+1)],1,v(p)+1e-8))
 for n in list(range(1,110))+[130,150,180,220,270,340,500,1000,5000]:
  constraints.append(([herm(n,j) for j in range(1,J+1)],0,1e-8))
 for j in range(J):
  constraints.append(([1. if k==j else 0. for k in range(J)],0,T))
  constraints.append(([-1. if k==j else 0. for k in range(J)],0,T))
 rows=[a+[-x for x in a]+[t,b] for a,t,b in constraints]
 m,n=len(rows),2*J+1
 cost=[0.]*(2*J)+[-1.,0.]
 orig=list(range(n));basic=list(range(n,n+m))
 for it in range(5000):
  q=min(range(n),key=cost.__getitem__)
  if cost[q]>-1e-9:break
  r=min([i for i in range(m) if rows[i][q]>1e-10],key=lambda i:rows[i][-1]/rows[i][q])
  u=rows[r];d=u[q];u[q]=1.
  u=[x/d for x in u]
  for i in range(m):
   if i==r:continue
   b=rows[i];p=b[q];b[q]=0.
   rows[i]=[x-p*y for x,y in zip(b,u)]
  k=cost[q];cost[q]=0.
  cost=[x-k*y for x,y in zip(cost,u)]
  rows[r]=u
  basic[r],orig[q]=orig[q],basic[r]
 ans=[0.]*(m+n)
 for i,x in enumerate(basic):ans[x]=rows[i][-1]
 print(J,it,cost[-1], 'dual', [round(x-y,5) for x,y in zip(ans[:J],ans[J:2*J])], 'active', sorted(i-n for i in orig))
for j in (2,3,4,5,6,7,8,9,10,12,16,21):solve(j)
