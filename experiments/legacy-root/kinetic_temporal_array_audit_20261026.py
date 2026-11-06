"""Saved-array checks of temporal-policy outputs; imports no optimizer code."""
import json
from pathlib import Path
import numpy as np
from kinetic_spacetime_array_audit_20261026 import residual


def check(stem):
    z=np.load(stem+'.npz')
    report=json.loads(Path(stem+'.json').read_text())
    cfg=report['configuration']
    f,far,x,v,t=z['f'],z['far'],z['x'],z['v'],z['time']
    g=.5+.5*np.tanh((x-cfg['center'])/cfg['width'])
    ext=np.abs(v)>=1-1e-12
    all_control_errors=[np.max(np.abs(f[0]-g[:,None])),
                        np.max(np.abs(far-g[None,:])),
                        np.max(np.abs(f[1:,:,ext]-g[None,:,None])),
                        np.max(np.abs(f[1:,[0,-1],:]-g[[0,-1]][None,:,None]))]
    r,ds,tr=residual(f,far,x,v,t,z['weights'],z['selected_kernel'],z['pde_bases'])
    canonical,_,_=residual(f,far,x,v,t,z['weights'],z['kernel'],z['pde_bases'])
    per_time=len(z['pde_bases'])//cfg['nt']
    controls=z['selected_kernel'].reshape(cfg['nt'],per_time,-1)
    variation=np.ptp(controls,axis=0)
    mid=(len(x)-1)//2;j0=np.argmin(abs(v))
    jumps=f[:,mid+1,j0]-f[:,mid,j0]
    lo=(cfg['lam']*np.maximum(ds,0)+cfg['upper']*np.minimum(ds,0))@z['weights']
    hi=(cfg['upper']*np.maximum(ds,0)+cfg['lam']*np.minimum(ds,0))@z['weights']
    cf,ce,ct=z['f_continuation'],z['far_continuation'],z['time_continuation']
    cb=np.asarray([(n,i,j) for n in range(1,len(ct)) for i in range(1,len(x)-1)
                   for j in range(len(v)) if not ext[j]])
    cr,_,_=residual(cf,ce,x,v,ct,z['weights'],cfg['lam'],cb)
    return dict(stem=stem,fixed_profile_max_error=float(max(all_control_errors)),
                selected_kernel_residual=float(np.max(abs(r))),
                canonical_kernel_residual=float(np.max(abs(canonical))),
                pucci_violation=float(max(0,np.max(lo-tr),np.max(tr-hi))),
                kernel_bounds=[float(controls.min()),float(controls.max())],
                solution_bounds=[float(min(f.min(),far.min())),float(max(f.max(),far.max()))],
                maximum_kernel_time_variation=float(variation.max()),
                fraction_kernel_entries_time_varying=float(np.mean(variation>1e-10)),
                initial_objective=float(jumps[0]),final_objective=float(jumps[-1]),
                amplification=float(jumps[-1]/jumps[0]),
                time_series_report_error=float(np.max(abs(jumps-report['time_series_adjacent_jump']))),
                continuation_residual=float(np.max(abs(cr))),
                continuation_initial_match=float(max(np.max(abs(cf[0]-f[-1])),np.max(abs(ce[0]-far[-1])))),
                continuation_end_time=float(ct[-1]),
                continuation_boundary_profile_error=float(max(np.max(abs(ce-g[None,:])),np.max(abs(cf[:,[0,-1],:]-g[[0,-1]][None,:,None])),np.max(abs(cf[:,:,ext]-g[None,:,None])))))


if __name__=='__main__':
    prefix='kinetic_temporal_fixed_m6_c16_20261026'
    result=[check(prefix+'_'+kind) for kind in ('static','dynamic')]
    Path('kinetic_temporal_array_audit_20261026.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))
