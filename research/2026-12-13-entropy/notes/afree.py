from math import *
for i in range(25,101):
 s=i/100;k=.25/(1+s);E=gamma(1+s)*gamma(k)/gamma(k+s)
 a=s/(k+s)
 z=2**s;A=2-z*z/2
 F=2*(z*z-1)/(1+s); da=2*(z-1)/(s*(1+s))-1
 u=.3-sqrt(.21*da)
 F2=F-s*z*(u-.7*u/(.3-u)*da) if s<1 else F-s*z*.3
 t=a*A/(1-s)/F2 if s<1 else 1.
 r=(sqrt(E*(1-a)**(-k)*exp(-s)*(F2/a)**s*((A/(1-s))**(1-s) if s<1 else 1))-1)/2
 print(i,round(r,6),round(1+1/r-(1.5+.5/s),5),round(u,4),round(a,3))
