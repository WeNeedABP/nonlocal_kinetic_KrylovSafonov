"""One fixed-profile FAC diagnostic; no new profile or policy optimization.

The 24 representative bins approximate exact finite-annulus product-bin
couplings. Their error is explicitly reported; no continuum sign follows.
"""
from pathlib import Path
import json
import time
import numpy as np
from scipy.optimize import linear_sum_assignment
import projective_exact_overlap_corrected_probe_20261026 as p

SOURCE=Path(__file__).with_name('projective_exact_overlap_corrected_probe_20261026.json')
OUT=Path(__file__).with_suffix('.json')
SOURCE_HASH='b3e3c9bf56a1223ebdc3a8ff0bc1772bc478316a'
sigma=1.0
assert p.sigma == sigma and p.lam == 1.0
inner,outer,nside=.1,32.,12
positive_mass=p.lam*(inner**(-sigma)-outer**(-sigma))/sigma
bin_mass=positive_mass/nside
positive_edges=(inner**(-sigma)-np.arange(nside+1)*bin_mass*sigma/p.lam)**(-1/sigma)
positive_reps=(inner**(-sigma)-(np.arange(nside)+.5)*bin_mass*sigma/p.lam)**(-1/sigma)
reps=np.r_[-positive_reps[::-1],positive_reps]
edges_negative=-positive_edges[::-1]
M=2*positive_mass
h=float(np.max(np.diff(positive_edges)))
started=time.monotonic()
rows=[]
for previous in json.loads(SOURCE.read_text())['results']:
    contrast=previous['contrast']
    coefficients=np.asarray(previous['history'][-1]['coefficients'])
    profile=np.r_[1.,coefficients]
    second=np.einsum('ijb,b->ij',p.second,profile)
    base=p.whole@profile+(contrast-p.lam)*np.einsum('j,ij->i',p.weights,np.maximum(second,0))
    kp6=np.min(np.einsum('ijb,b->ij',p.corrections,profile),axis=1)
    assignments=[];permutations=[]
    for z in p.z:
        matrix=p.values(z+reps[:,None]-reps[None,:])@profile-float(p.values(z)@profile)
        ri,ci=linear_sum_assignment(matrix)
        assignments.append(float(bin_mass*matrix[ri,ci].sum()))
        permutations.append(ci.tolist())
    assignment=np.asarray(assignments)
    best=np.minimum(np.minimum(kp6,0.),assignment)
    weight=(1+p.z*p.z)**(-sigma/2)
    old_generator=base+kp6
    new_generator=base+best
    old_normalized=old_generator/weight
    new_normalized=new_generator/weight
    # Analytic global derivative bound for log(1+x^2) plus these Gaussians.
    L=float(1+np.exp(-.5)*np.sum(np.abs(coefficients)/p.widths))
    error=2*M*L*h
    row={
        'contrast':contrast,'fixed_coefficients':coefficients.tolist(),
        'old_sampled_margin':float(-np.max(old_normalized)),
        'assignment_augmented_sampled_margin':float(-np.max(new_normalized)),
        'old_max_sampled_generator':float(np.max(old_generator)),
        'assignment_augmented_max_sampled_generator':float(np.max(new_generator)),
        'old_worst_weighted_z':float(p.z[np.argmax(old_normalized)]),
        'new_worst_weighted_z':float(p.z[np.argmax(new_normalized)]),
        'assignment_improves_points':int(np.sum(assignment < kp6-1e-10)),
        'largest_sampled_control_improvement':float(np.max(kp6-best)),
        'global_profile_lipschitz_upper_bound':L,
        'uniform_assignment_bin_error_bound_2MLh':float(error),
        'kp6_controls':kp6.tolist(),'representative_assignment_controls':assignment.tolist(),
        'best_sampled_generators':new_generator.tolist(),'assignment_permutations':permutations,
    }
    rows.append(row)
    print(json.dumps({k:v for k,v in row.items() if k not in
        ['fixed_coefficients','kp6_controls','representative_assignment_controls',
         'best_sampled_generators','assignment_permutations']}),flush=True)
OUT.write_text(json.dumps({
    'status':'fixed-profile representative diagnostic only; no continuum certificate',
    'fixed_profile_source':SOURCE.name,'fixed_profile_source_blob':SOURCE_HASH,
    'sigma':sigma,'lambda':p.lam,'annulus':[inner,outer],
    'bins_per_sign':nside,'positive_edges':positive_edges.tolist(),
    'negative_edges':edges_negative.tolist(),'representatives':reps.tolist(),
    'bin_mass':bin_mass,'total_reserved_mass':M,'max_bin_diameter':h,
    'collocation':p.z.tolist(),'elapsed_seconds':time.monotonic()-started,'results':rows,
    'limitations':['fixed old profiles; no new profile policy iteration',
      'representative assignment requires reported product-bin error',
      'original jump quadrature and angular grid remain uncertified',
      'no positive-exponent or all-angle theorem is asserted'],
},indent=2))
print(OUT,flush=True)
