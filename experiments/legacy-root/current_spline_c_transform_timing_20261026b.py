"""Measure exact c-transform tightening on one current point cost matrix."""
import json,time,hashlib,multiprocessing
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from spline_profile_tools_20261026b import Profile
from signed_mass_box_duality_probe_20261026b import adaptive_dual_milp

source='signed_physical_scenario_wideband_20261026b.json'
P=Profile(source);s=P.sigma;E=np.geomspace(.025,250,21)
mu=(E[:-1]**(-s)-E[1:]**(-s))/s
pm=(E[1:]**(1-s)-E[:-1]**(1-s))/(1-s)/mu
marks=np.r_[0.,pm,-pm];d=marks[:,None]-marks[None,:]
C=P.g(d)-P.g(0.)
def run(mode):
    start=time.monotonic();r=adaptive_dual_milp(C,mu,.999,1.999,time_limit=60,c_transform_bounds=mode)
    return {'mode':mode,'elapsed_seconds':time.monotonic()-start,
            **{k:r.get(k) for k in ['value','solver_upper','nodes','status','success','message','difference_constraint_count']}}
if __name__=='__main__':
    start=time.monotonic()
    with ProcessPoolExecutor(max_workers=3,mp_context=multiprocessing.get_context('fork')) as pool:
        results=list(pool.map(run,[None,'adjacent','all']))
    out={'status':'floating finite-MILP timing and consistency check, not a generator certificate',
         'source':source,'coefficient_sha256':hashlib.sha256(P.coeff.tobytes()).hexdigest(),
         'angle':0.,'positive_bins':20,'results':results,'elapsed_seconds':time.monotonic()-start}
    p=Path('current_spline_c_transform_timing_20261026b.json');tmp=p.with_name(p.name+'.tmp');tmp.write_text(json.dumps(out,indent=2));tmp.replace(p)
    print(json.dumps(out,indent=2))
