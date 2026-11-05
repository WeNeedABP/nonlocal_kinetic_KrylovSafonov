"""Independent saved-array audit: does not import the optimization model."""
import json
from pathlib import Path
import numpy as np


def residual(f, far, x, v, time, weights, kernel, bases):
    dx = x[1] - x[0]
    nr = len(weights)
    outputs = []
    diffs = []
    transports = []
    for row, (n, i, j) in enumerate(bases):
        transport = (f[n, i, j] - f[n-1, i, j])/(time[n]-time[n-1])
        velocity = v[j]
        if velocity > 0:
            transport += velocity*(f[n, i, j]-f[n, i-1, j])/dx
        elif velocity < 0:
            transport += velocity*(f[n, i+1, j]-f[n, i, j])/dx
        ds = []
        for k in range(1, nr):
            left = f[n, i, j-k] if j-k >= 0 else far[n, i]
            right = f[n, i, j+k] if j+k < len(v) else far[n, i]
            ds.append(left+right-2*f[n, i, j])
        ds.append(2*(far[n, i]-f[n, i, j]))
        ds = np.asarray(ds)
        rate = kernel[row] if np.ndim(kernel) > 0 else kernel
        outputs.append(transport-np.dot(weights, rate*ds))
        diffs.append(ds)
        transports.append(transport)
    return np.asarray(outputs), np.asarray(diffs), np.asarray(transports)


def check(stem):
    data = np.load(str(stem)+'.npz')
    report = json.loads(Path(str(stem)+'.json').read_text())
    cfg = report['configuration']
    f, far = data['f'], data['far']
    x, v, time = data['x'], data['v'], data['time']
    weights, bases = data['weights'], data['pde_bases']
    vm, sig = cfg['vm'], cfg['sigma']
    dv = 1/vm
    radii = np.arange(1,3*vm+1)
    expected = (((radii-.5)*dv)**(-sig)-((radii+.5)*dv)**(-sig))/sig
    expected[0] += (dv/2)**(2-sig)/((2-sig)*dv**2)
    expected = np.r_[expected, ((3*vm+.5)*dv)**(-sig)/sig]
    expected_bases = np.array([(n,i,j) for n in range(1,len(time))
                              for i in range(1,len(x)-1)
                              for j in range(len(v)) if abs(v[j])<1-1e-12])
    assert np.array_equal(bases,expected_bases)
    recovered, ds, tr = residual(f,far,x,v,time,weights,data['kernel'],bases)
    pos, neg = np.maximum(ds,0), np.minimum(ds,0)
    lower = (cfg['lam']*pos+cfg['upper']*neg)@weights
    upper = (cfg['upper']*pos+cfg['lam']*neg)@weights
    result = {'stem':str(stem), 'saved_array_fields':list(data.files),
              'weight_error':float(np.max(np.abs(weights-expected))),
              'reconstructed_kernel_residual':float(np.max(np.abs(recovered))),
              'pucci_violation':float(max(0,np.max(tr-upper),np.max(lower-tr))),
              'f_and_far_min':float(min(f.min(),far.min())),
              'f_and_far_max':float(max(f.max(),far.max())),
              'reconstructed_kernel_min':float(data['kernel'].min()),
              'reconstructed_kernel_max':float(data['kernel'].max())}
    if 'selected_kernel' in data.files:
        selected,_,_ = residual(f,far,x,v,time,weights,data['selected_kernel'],bases)
        result['selected_kernel_residual'] = float(np.max(np.abs(selected)))
        result['selected_kernel_min'] = float(data['selected_kernel'].min())
        result['selected_kernel_max'] = float(data['selected_kernel'].max())
    center = (len(x)-1)//2
    zero_v = np.argmin(np.abs(v))
    result['objective'] = float(f[-1,center+1,zero_v]-f[-1,center,zero_v])
    result['objective_report_error'] = abs(result['objective']-report['validation']['objective'])
    if cfg['initial_mode']!='free':
        expected_initial = .5+0*x if cfg['initial_mode']=='constant' else .5+.5*np.tanh((x-(x[1]-x[0])/2)/cfg['control_width'])
        result['initial_control_error'] = float(np.max(np.abs(f[0]-expected_initial[:,None])))
    if cfg['exterior_mode']!='free':
        expected_ext = .5+0*x if cfg['exterior_mode']=='constant' else .5+.5*np.tanh((x-(x[1]-x[0])/2)/cfg['control_width'])
        ext = np.abs(v)>=1-1e-12
        result['velocity_exterior_control_error'] = float(np.max(np.abs(f[1:,:,ext]-expected_ext[None,:,None])))
        result['far_control_error'] = float(np.max(np.abs(far[1:]-expected_ext[None,:])))
    cf, ce, ct = data['f_continuation'],data['far_continuation'],data['time_continuation']
    cb = np.array([(n,i,j) for n in range(1,len(ct)) for i in range(1,len(x)-1)
                   for j in range(len(v)) if abs(v[j])<1-1e-12])
    cres,_,_ = residual(cf,ce,x,v,ct,weights,cfg['lam'],cb)
    result['continuation_residual'] = float(np.max(np.abs(cres)))
    result['continuation_initial_match'] = float(max(np.max(np.abs(cf[0]-f[-1])),np.max(np.abs(ce[0]-far[-1]))))
    result['continuation_end_time'] = float(ct[-1])
    result['continuation_bounds'] = [float(min(cf.min(),ce.min())),float(max(cf.max(),ce.max()))]
    result['continuation_spatial_boundary_freeze_error'] = float(np.max(np.abs(cf[:,[0,-1],:]-f[-1,[0,-1],:][None,:,:])))
    result['continuation_velocity_exterior_freeze_error'] = float(np.max(np.abs(cf[:,:,np.abs(v)>=1-1e-12]-f[-1,:,np.abs(v)>=1-1e-12].T[None,:,:])))
    result['continuation_far_freeze_error'] = float(np.max(np.abs(ce-far[-1][None,:])))
    return result


if __name__=='__main__':
    stems=['kinetic_spacetime_sensitivity_free_c16_20261026',
           'kinetic_spacetime_sensitivity_both_smooth_c16_20261026']
    result=[check(stem) for stem in stems]
    Path('kinetic_spacetime_array_audit_20261026.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))
