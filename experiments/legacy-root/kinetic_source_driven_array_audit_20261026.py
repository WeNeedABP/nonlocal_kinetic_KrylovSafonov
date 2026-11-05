"""Independent saved-array residual checks of the signed-source experiment."""
import json
from pathlib import Path
import numpy as np
from kinetic_spacetime_array_audit_20261026 import residual


def check(stem):
    z=np.load(stem+'.npz')
    cfg=json.loads(Path(stem+'.json').read_text())['configuration']
    f,e,x,v,t=z['f'],z['far'],z['x'],z['v'],z['time']
    ext=abs(v)>=1-1e-12
    r,_,_=residual(f,e,x,v,t,z['weights'],z['selected_kernel'],z['pde_bases'])
    r-=z['source_by_row']
    sampled=np.array([z['source'][tuple(row)] for row in z['pde_bases']])
    per_time=len(z['pde_bases'])//cfg['nt']
    policy=z['selected_kernel'].reshape(cfg['nt'],per_time,-1)
    cf,ce,ct=z['f_continuation'],z['far_continuation'],z['time_continuation']
    cb=np.array([(n,i,j) for n in range(1,len(ct)) for i in range(1,len(x)-1)
                 for j in range(len(v)) if not ext[j]])
    cr,_,_=residual(cf,ce,x,v,ct,z['weights'],cfg['lam'],cb)
    ix=(len(x)-1)//2;j0=np.argmin(abs(v))
    return dict(stem=stem,objective=float(f[-1,ix+1,j0]-f[-1,ix,j0]),
                residual=float(np.max(abs(r))),source_max=float(np.max(abs(z['source_by_row']))),
                source_array_agreement=float(np.max(abs(sampled-z['source_by_row']))),
                zero_data_error=float(max(np.max(abs(f[0])),np.max(abs(e)),np.max(abs(f[:,:,ext])),np.max(abs(f[:,[0,-1],:])))),
                time_barrier_violation=float(max(0,np.max(abs(f)-t[:,None,None]))),
                kernel_bounds=[float(policy.min()),float(policy.max())],
                maximum_time_variation=float(np.ptp(policy,axis=0).max()),max_abs_f=float(np.max(abs(f))),
                continuation_residual=float(np.max(abs(cr))),
                continuation_initial_match=float(max(np.max(abs(cf[0]-f[-1])),np.max(abs(ce[0]-e[-1])))),
                continuation_zero_boundaries=float(max(np.max(abs(ce)),np.max(abs(cf[:,[0,-1],:])),np.max(abs(cf[:,:,ext])))),
                continuation_maximum_excess=float(max(0,np.max(abs(cf))-np.max(abs(f[-1])))))


if __name__=='__main__':
    result=[check('kinetic_source_m6_t36_c16_20261026_'+kind) for kind in ('static','dynamic')]
    Path('kinetic_source_driven_array_audit_20261026.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))
