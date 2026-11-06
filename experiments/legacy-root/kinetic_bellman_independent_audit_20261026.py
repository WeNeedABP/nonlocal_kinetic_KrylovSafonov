"""Independent exact verifier of saved finite-grid Bellman residual brackets.

Does not import the model, optimizer, or certificate generator.
"""
import hashlib
import json
from fractions import Fraction as F
from pathlib import Path
import numpy as np


def q(x):
    return F(float(x))


def as_record(x):
    return dict(numerator=str(x.numerator),denominator=str(x.denominator),decimal=float(x))


def main():
    ep=Path('kinetic_bellman_envelope_m2_c16_20261026.npz')
    wp=Path('kinetic_global_fixed_m2_c16_run2_20261026_incumbent_0001.npz')
    e,w=np.load(ep),np.load(wp)
    cert=json.loads(Path('kinetic_bellman_certificate_20261026.json').read_text())
    nt,nx,nv=w['f'].shape[0]-1,w['f'].shape[1],w['f'].shape[2]
    assert (nt,nx,nv)==(6,9,9)
    nf=w['f'].size
    dt=q(w['time'][1]-w['time'][0]);dx=q(w['x'][1]-w['x'][0])
    weights=list(map(q,w['weights']));vel=list(map(q,w['v']))
    lam,upper=F(1,4),F(4)
    assert all(z>0 for z in weights)
    assert np.array_equal(e['weights'],w['weights'])
    rows=np.array([(n,i,j) for n in range(1,nt+1) for i in range(1,nx-1)
                   for j in range(nv) if abs(vel[j])<1])
    assert np.array_equal(rows,w['pde_bases'])
    def fi(n,i,j):return (n*nx+i)*nv+j
    def ei(n,i):return nf+n*nx+i
    interior={fi(*r) for r in rows}
    fixed=np.array(sorted(set(range(len(e['upper'])))-interior))
    assert np.array_equal(fixed,e['fixed_indices'])
    initial=np.asarray(w['f'][0,:,0])
    for values in (e['upper'],e['lower'],np.r_[w['f'].ravel(),w['far'].ravel()]):
        for idx,bound in zip(fixed,e['boundary']):
            assert q(values[idx])==q(bound)
            spatial=(idx//nv)%nx if idx<nf else (idx-nf)%nx
            assert q(bound)==q(initial[spatial])
            assert 0<=q(bound)<=1
    def residual(values,mode,selected=None):
        vals=list(map(q,values));res=[]
        for row,(n,i,j) in enumerate(rows):
            base=vals[fi(n,i,j)]
            tr=(base-vals[fi(n-1,i,j)])/dt
            if vel[j]>0:tr+=vel[j]*(base-vals[fi(n,i-1,j)])/dx
            elif vel[j]<0:tr+=vel[j]*(vals[fi(n,i+1,j)]-base)/dx
            ds=[]
            for k in range(1,len(weights)):
                left=vals[fi(n,i,j-k)] if j-k>=0 else vals[ei(n,i)]
                right=vals[fi(n,i,j+k)] if j+k<nv else vals[ei(n,i)]
                ds.append(left+right-2*base)
            ds.append(2*(vals[ei(n,i)]-base))
            if mode=='max':ks=[upper if d>=0 else lam for d in ds]
            elif mode=='min':ks=[lam if d>=0 else upper for d in ds]
            else:
                ks=list(map(q,selected[row]));assert all(lam<=a<=upper for a in ks)
            res.append(tr-sum(a*b*d for a,b,d in zip(weights,ks,ds)))
        return res,vals
    ru,u=residual(e['upper'],'max');rl,l=residual(e['lower'],'min')
    rw,z=residual(np.r_[w['f'].ravel(),w['far'].ravel()],'fixed',w['selected_kernel'])
    eu=max(F(0),-min(ru));el=max(F(0),max(rl));ew=max(map(abs,rw))
    hi,lo=fi(nt,5,4),fi(nt,4,4);T=nt*dt
    upper_bound=u[hi]-l[lo]+T*(eu+el)
    lower_bound=z[hi]-z[lo]-2*T*ew
    results=dict(universal_objective_upper=upper_bound,existing_feasible_objective_lower=lower_bound,
                 relative_bracket_width=(upper_bound-lower_bound)/lower_bound,
                 upper_barrier_slope=eu,lower_barrier_slope=el,witness_residual_barrier_slope=ew,
                 upper_residual_min=min(ru),upper_residual_max=max(ru),
                 lower_residual_min=min(rl),lower_residual_max=max(rl))
    for key,value in results.items():
        assert value==F(int(cert[key]['numerator']),int(cert[key]['denominator'])),key
    assert cert['envelope_npz_sha256']==hashlib.sha256(ep.read_bytes()).hexdigest()
    assert cert['witness_npz_sha256']==hashlib.sha256(wp.read_bytes()).hexdigest()
    output=dict(status='ALL_EXACT_RATIONAL_COMPARISONS_AGREE',
                results={k:as_record(v) for k,v in results.items()},
                exact_fixed_boundary_count=len(fixed),interior_row_count=len(rows))
    Path('kinetic_bellman_independent_audit_20261026.json').write_text(json.dumps(output,indent=2)+'\n')
    print(json.dumps(output,indent=2))


if __name__=='__main__':main()
