"""Floating-point diagnostic for TCA5/TCA11; not a proof certificate."""
import json
import math
from pathlib import Path
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import gamma


def weight(t, sig):
    return math.exp(-sig*t) * (-math.expm1(-2*t))**(-(sig+2)/2)

def J(z, sig):
    return z/(2*sig)*gamma(1-sig/2)*gamma((sig-z)/2)/gamma(1-z/2)

def positive_mass(p, sig, count):
    total=0.0
    errors=0.0
    for n in range(1,count+1):
        center=2*math.pi*n
        def fun(z):
            ep=math.expm1(p*(center+z))
            return ep*math.cos(z)-2*math.sin(z/2)**2-p*(1+ep)*math.sin(z)
        left=brentq(fun,-math.pi,0,xtol=1e-14)
        right=brentq(fun,0,math.pi,xtol=1e-14)
        value, error=quad(lambda z:fun(z)*weight(center+z,sig),left,right,epsabs=1e-20,epsrel=2e-11,limit=200,points=[0])
        total+=value
        errors+=error
    return total/math.sqrt(1+p*p),errors/math.sqrt(1+p*p)

results=[]
for sig in (0.5,1.0,1.5):
    count=40
    D=-J(1j,sig).real
    A=4*math.sqrt(2)/3*math.fsum((2*math.pi*n)**1.5*weight(2*math.pi*n,sig) for n in range(1,count+1))
    rows=[]
    for p in (0.03,0.01,0.003,0.001):
        P,error=positive_mass(p,sig,count)
        signed=((1+1j*p)*J(p+1j,sig)).real/math.sqrt(1+p*p)
        N=P-signed
        rows.append({'p':p,'P':P,'N':N,'quad_reported_absolute_error':error,'P_over_A_p_3_2':P/(A*p**1.5),'N_over_D':N/D,'necessary_contrast':N/P,'contrast_rescaled':N/P*p**1.5})
    results.append({'sigma':sig,'A_sigma':A,'D_sigma':D,'D_over_A':D/A,'rows':rows})
output={'purpose':'Floating-point diagnostic for exact asymptotic TCA5; no certified quadrature or tail error bound is claimed','arithmetic':'IEEE-754 double','numpy_version':np.__version__,'positive_peak_intervals':40,'source':'counter_center_contrast_asymptotic.md','results':results}
p=Path(__file__).with_suffix('.json')
p.write_text(json.dumps(output,indent=2)+'\n')
for item in results:
    print('sigma',item['sigma'],'D/A',item['D_over_A'])
    for row in item['rows']:
        print(row)
