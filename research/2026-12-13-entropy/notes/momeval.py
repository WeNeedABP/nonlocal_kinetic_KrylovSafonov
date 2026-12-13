from math import *
def cost(s,t,j,u2=.20,u1=.297,dlt=.025):
 k=1/(4*(1+s));z=2**s;a=.85;w=exp(-a*j)
 u=1-s;E=gamma(1+s)*gamma(k)/gamma(k+s)
 g=1/gamma(1+s); A=2-z*z/2
 F=2*(z*z-1)/(1+s); da=2*(z-1)/(s*(1+s))-1
 def bound(t,c,v):return v+c*(1-(1-(1+t)**(-k))/(t*k))
 D=bound(5.2,.5316,0)
 M7=bound(11.4,.4763,.0138)
 M5=bound(20,.447,.061)
 M8=bound(10,.483,.0082)
 def R(x):return .7*x/(.3-x)
 b2=.75;b3=2.2
 if s<.75:
    if s<=.50: S=.47**(2*s)
    elif s<.75:S=(4*s-2)*M8+(3-4*s)*.47
    else:S=M7**(10*(.8-s))*M8**(10*(s-.7))
    gain=0.
 else:
    S=D*(4*s-3)+M8*(4*u)
    gain=2*(u1-u2)*(D-2*u*dlt*b2/(2-s))-(R(u1)-R(u2))*2/3*u*dlt*dlt*b3/(3-s)
 R0=t*(F-s*z*(u2-R(u2)*da))-a*A/(1-a*j)
 deriv=R0*(4*s-3)-2*t*s*dlt**u*(u1-u2)
 if s<.765:gain=0.
 elif deriv<=0:return 2
 Y=max(R0,0)*S-t*s*dlt**u*gain
 C=E*(1-a)**(-k)/t**s*(A*w/(1-a*j)+k*E*g*Y)
 return (sqrt(C)-1)/2
for i in range(25,101):
 s=i/100
 t=1.7;j=.6;v=.2
 for z in range(3):
    m,t=min((cost(s,x/20,j,v),x/20) for x in range(10,60))
    m,j=min((cost(s,t,x/100,v),x/100) for x in range(0,80))
    m,v=min((cost(s,t,j,x/100),x/100) for x in range(0,25))
 print(i,round(m,6),round(1+1/m-(1.5+.5/s),5),t,j,v,round(1+1/cost(s,1.7,.6,.20)-(1.5+.5/s),5))
