"""Diagnostic for NVC8: positive-curvature mass and logarithmic peak escape.
Uses a stable even binomial expansion at y>=exp(pi), plus adaptive quadrature.
It is not a certified calculation and is not a proof premise.
"""
import json, math
from pathlib import Path
from scipy.integrate import quad
from scipy.optimize import brentq, minimize_scalar


def coefficients(p, count=8):
    z=complex(p,1)
    out=[]
    choose=1+0j
    for k in range(1,2*count+1):
        choose*= (z-(k-1))/k
        if k%2==0: out.append((1+1j*p)*choose)
    return out

def peak_integrals(p, sigma, count=20):
    coeff=coefficients(p)
    sine=1/math.sqrt(1+p*p)
    values=[]
    for n in range(1,count+1):
        center=2*math.pi*n
        def D(z):
            tau=center+z
            expm=math.expm1(p*tau)
            expi=complex(math.cos(z),math.sin(z))
            correction=sum((c*expi).real*math.exp(-2*(j+1)*tau) for j,c in enumerate(coeff))
            half=expm+(1+expm)*(-2*math.sin(z/2)**2-p*math.sin(z)+correction)
            return 2*sine*half
        optimum=minimize_scalar(lambda z:-D(z),bounds=(-.5,.5),method='bounded',options={'xatol':1e-14})
        peak=float(optimum.x)
        if D(peak)<=0: continue
        left=brentq(D,-math.pi/2,peak,xtol=1e-14)
        right=brentq(D,peak,math.pi/2,xtol=1e-14)
        val,err=quad(lambda z:D(z)*math.exp(-sigma*(center+z)),left,right,epsabs=1e-40,epsrel=1e-9,points=[peak],limit=200)
        values.append({'index':n,'log_center':center,'peak_offset':peak,'log_width':right-left,'positive_height':D(peak),'mass':val,'quad_reported_error':err})
    return values

results=[]
for sigma in (.5,1.,1.5):
    a=(sigma+3)/2
    rows=[]
    for p in (1e-3,1e-4,1e-5,1e-6,1e-7,1e-8,1e-10,1e-12):
        vals=peak_integrals(p,sigma)
        P=math.fsum(x['mass'] for x in vals)
        b=p*math.log(1/p)
        rows.append({'p':p,'P_estimate':P,'P_over_b_power':P/b**a,'first_positive_peak':vals[0]['index'] if vals else None,'first_peak_mark_radius':math.exp(vals[0]['log_center']) if vals else None,'predicted_transition_radius':b**(-.5),'peaks':vals})
    results.append({'sigma':sigma,'a_sigma':a,'rows':rows})
output={'scope':'Floating-point diagnostic of NVC8, no certified error bound','source':'counter_nonzero_velocity_sharp_contrast.md','arithmetic':'IEEE-754 double','even_binomial_terms':8,'logarithmic_peaks_examined':20,'compact_mark_range_not_certified':'The analytic proof, not this script, excludes all earlier compact positive marks.','results':results}
Path(__file__).with_suffix('.json').write_text(json.dumps(output,indent=2)+'\n')
for item in results:
    print('sigma',item['sigma'])
    for row in item['rows']:
        print({key:row[key] for key in ('p','P_estimate','P_over_b_power','first_positive_peak','predicted_transition_radius')})
