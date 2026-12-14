from math import *
def eval1(a,s,t):
 k=.125
 L=1-(1-(1+t)**(-k))/(k*t)
 v=[(1+expm1(-t*x)/(t*x),x**s*exp(-a*x)) for x in [10**((i-1000)/120) for i in range(1081)]]
 l=0.;r=2.
 for j in range(29):
    b=(l+r)/2
    cost,z=max((value+b*(L-u),u) for u,value in v)
    if z>L:l=b
    else:r=b
 return cost, t,b,cost-b*L
for s in [.25,.5,.6,.7,.75,.8,.85,.9,.95,1]:
 print(s, min(eval1(.85,s,i/5) for i in range(10,101)))
