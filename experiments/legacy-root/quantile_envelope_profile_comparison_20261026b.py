"""Fixed-profile WRC versus independent mismatch diagnostic; not a certificate."""
from pathlib import Path
import json,time
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
from numpy.polynomial.legendre import leggauss
source=Path('unequal_mass_product_policy_1p2_20261026b.json');s=json.loads(source.read_text())
sigma=1.5;m=1+sigma;contrast=2.;b=.001
coeff=np.array(s['history'][-1]['coefficients']);centers=np.arange(-10,11);widths=np.full(21,2.)
z=np.array(s['collocation']);edges=np.array(s['edges']);started=time.monotonic()
def g(x):
    x=np.asarray(x);return (m/2)*np.log1p(x*x)+np.exp(-.5*((x[...,None]-centers)/widths)**2)@coeff
def gp(x):
    x=np.asarray(x);u=(x[...,None]-centers)/widths;return m*x/(1+x*x)+(-np.exp(-.5*u*u)*u/widths)@coeff
tedges=np.linspace(-10,10,801);t=(tedges[:-1]+tedges[1:])/2;w=np.exp(t);weights=np.diff(tedges)*np.exp(-sigma*t)
second=g(z[:,None]+w)+g(z[:,None]-w)-2*g(z)[:,None]
positive=np.maximum(second,0);envelope=np.maximum.accumulate(positive,axis=1)
respos=positive@weights;resenv=envelope@weights
mass=(edges[:-1]**(-sigma)-edges[1:]**(-sigma))/sigma;masses=np.r_[mass[::-1],mass];nc=len(masses);nr=nc*nc
ri=np.repeat(np.arange(nc),nc);ci=np.tile(np.arange(nc),nc);v=np.arange(nr)
Aeq=coo_matrix((np.ones(2*nr),(np.r_[ri,nc+ci],np.r_[v,v])),shape=(2*nc,nr)).tocsr();beq=np.r_[masses,masses]
nodes,qw=leggauss(8);u=(nodes+1)/2;qw=qw/2
positive_samples=(edges[:-1,None]**(-sigma)*(1-u)+edges[1:,None]**(-sigma)*u)**(-1/sigma)
samples=np.r_[-positive_samples[::-1,::-1],positive_samples];qdiff=samples[:,None,:,None]-samples[None,:,None,:]
floor=[];plans=[]
targets=np.array([-16,-10,-6,-3,-1,0,1,3,6,10,16]);omass=2**(sigma+1)/sigma
for zi in z:
    cost=np.einsum('a,b,ijab->ij',qw,qw,g(zi+qdiff))-g(zi)
    np.fill_diagonal(cost,0)
    rs=linprog(cost.ravel(),A_eq=Aeq,b_eq=beq,bounds=(0,None),method='highs');assert rs.success
    best=rs.fun;plan={'type':'product'}
    for target in targets:
        D=zi-target
        if abs(D)<.2:continue
        val=abs(D)**(-sigma)*omass/2*(g(target)+g(2*zi-target)-2*g(zi))
        if val<best:best=val;plan={'type':'kp6','target':float(target)}
    for k in [2,3,4,6,8,12,20,32,64,128,256,512]:
        for a in np.r_[-np.geomspace(.05,16,16),np.geomspace(.05,16,16)]:
            rate=2**(1+sigma)/sigma*abs(a)**(-sigma)*((k-1)**(-sigma)-k**(-sigma))
            val=rate*((k-1)*(g(zi-a)-g(zi))+g(zi+(k-1)*a)-g(zi))
            if val<best:best=val;plan={'type':'cycle','k':k,'a':float(a)}
    floor.append(float(best));plans.append(plan)
floor=np.array(floor);transport=z-z*z/m*gp(z);weight=(1+z*z)**(-sigma/2)
old=transport+floor+(contrast-1)*respos
rows=[]
for c in [.125,.25,.5,.75,.875]:
    lower=1-b-c;upper=contrast-b-c;D=upper**(1/sigma)-lower**(1/sigma);coef=D**sigma
    gen=transport+c*floor+coef*resenv;delta=gen-old
    rows.append({'reserve':c,'baseline':b,'remainder_lower':lower,'remainder_upper':upper,'difference_tail_coefficient':coef,'sampled_margin':float(-np.max(gen/weight)),'worst_z':float(z[np.argmax(gen/weight)]),'points_improving_full_floor_independent':int(np.sum(delta<0)),'max_improvement':float(np.max(-delta)),'max_loss':float(np.max(delta)),'generators':gen.tolist()})
out={'status':'one fixed profile and finite quadratures; no continuum conclusion','profile_source':source.name,'profile_base_changed_to_m_over_2_log1p':True,'sigma':sigma,'lambda':1,'contrast':contrast,'baseline':b,'profile_coefficients':coeff.tolist(),'collocation':z.tolist(),'jump_log_edges':tedges.tolist(),'old_full_floor_independent_margin':float(-np.max(old/weight)),'old_worst_z':float(z[np.argmax(old/weight)]),'envelope_to_positive_integral_ratio_min':float(np.min(resenv/np.maximum(respos,1e-30))),'envelope_to_positive_integral_ratio_max':float(np.max(resenv/np.maximum(respos,1e-30))),'positive_residual':respos.tolist(),'envelope_residual':resenv.tolist(),'unit_floor_action':floor.tolist(),'selected_controls':plans,'old_generators':old.tolist(),'results':rows,'elapsed_seconds':time.monotonic()-started}
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2));print(json.dumps({k:v for k,v in out.items() if k not in ['profile_coefficients','collocation','jump_log_edges','positive_residual','envelope_residual','unit_floor_action','selected_controls','old_generators','results']}));print(json.dumps([{k:v for k,v in r.items() if k!='generators'} for r in rows]))
