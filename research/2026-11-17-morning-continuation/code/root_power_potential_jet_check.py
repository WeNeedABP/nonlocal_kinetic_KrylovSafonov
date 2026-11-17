"""PCJ27 exact Hessian check and normalized static Gaussian witness."""
import json
from pathlib import Path
import sympy as s
import mpmath as mp
x,y,p,a0,a1,M,theta,g,t=s.symbols('x y p a0 a1 M theta g t', positive=True)
P=x+y; A=(a0*x+a1*y)/P
R=P**p-x**p-y**p
Q=a0*a0*x**p+a1*a1*y**p-P**p*A*A+M*M*R
vec=s.Matrix([g/2-1,g/2+1]); nv=s.diag(a0-theta,a1-theta)*vec
qjet=(vec.T*s.hessian(Q,(x,y))*vec)[0].subs({x:s.Rational(1,2),y:s.Rational(1,2)})
rjet=(vec.T*s.hessian(R,(x,y))*nv)[0].subs({x:s.Rational(1,2),y:s.Rational(1,2)})
u=s.symbols('u', positive=True)
q=M*M-((1-u)*a0+u*a1)**2+(a0*a0-M*M)*(1-u)**p+(a1*a1-M*M)*u**p
expectedq=(p*(p-1)*q*g*g+2*(p-1)*s.diff(q,u)*g+s.diff(q,u,2)).subs(u,s.Rational(1,2))
k=2**(2-p); am=(a0+a1)/2
expectedj=p*(p-1)*((am-theta)*(1-k/2)*g*g+(a1-a0)*(1-k)*g-2*k*(am-theta))
checks={'potential_hessian_residual':str(s.simplify(qjet-expectedq)), 'current_hessian_residual':str(s.simplify(rjet-expectedj))}
assert all(v=='0' for v in checks.values()), checks
mp.mp.dps=60
rows=[]
for es in ['0.1','0.01','0.001','0.0001','0.000001','0.00000001']:
 e=mp.mpf(es); pp=1+e; gg=-1/mp.sqrt(e); aa0=mp.mpf(1); aa1=mp.mpf(2); mm=mp.mpf(2); th=mp.mpf(1)/8
 qq=mm*mm-((aa0+aa1)/2)**2+((aa0*aa0-mm*mm)+(aa1*aa1-mm*mm))*mp.power(2,-pp)
 qp=-2*((aa0+aa1)/2)*(aa1-aa0)+pp*((aa1*aa1-mm*mm)-(aa0*aa0-mm*mm))*mp.power(2,1-pp)
 qpp=-2*(aa1-aa0)**2+pp*e*((aa0*aa0-mm*mm)+(aa1*aa1-mm*mm))*mp.power(2,2-pp)
 h=pp*e*qq*gg*gg+2*e*qp*gg+qpp
 kp=mp.power(2,2-pp); j=pp*e*((mp.mpf('1.5')-th)*(1-kp/2)*gg*gg+(aa1-aa0)*(1-kp)*gg-2*kp*(mp.mpf('1.5')-th)); rr=1-mp.power(2,-e)
 rows.append({'epsilon':es,'g':float(gg),'hessian_Q_over_P_power':float(h),'J_over_P_power':float(j),'R_over_P_power':float(rr),'J_over_R':float(j/rr),'J_over_sqrt_epsilon':float(j/mp.sqrt(e))})
result={'identifier':'PCJ27','scope':'pointwise all-jet current only; no integrated native counterexample','exact_checks':checks,'parameters':{'a0':1,'a1':2,'theta':'1/8','M':2,'Gaussian_variance':1},'rows':rows,'limits':{'hessian_Q_over_P_power':'-7/4','J_over_sqrt_epsilon':'1','sqrt_epsilon_times_J_over_R':'1/log(2)'}}
out=Path(__file__).resolve().parents[1]/'results/root_power_potential_jet_check.json'
out.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
