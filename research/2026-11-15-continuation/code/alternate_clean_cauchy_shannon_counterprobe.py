#!/usr/bin/env python3
"""Clean finite Cauchy diagnostic; MSN's analytic proof does not use it."""
import json
from pathlib import Path

import numpy as np

import shannon_compensated_source_probe as base
from alternate_cauchy_mixed_cluster_probe import geometric_nodes
from alternate_cauchy_shannon_hessian_probe import hessian


def main():
    x = np.array([0., 90., 210., 270., 330.])
    mass = np.array([1., 1/4, 1/20, 1/2, 1/25])
    base.KERNEL_KIND = 'cauchy'
    base.nodes = geometric_nodes
    out = dict(status='NUMERICAL_DIAGNOSTIC_NOT_CERTIFICATION',
               theorem_dependency='None: MSN has a separate analytic proof',
               positions=['0','90','210','270','330'],
               masses=['1','1/4','1/20','1/2','1/25'],
               hessian_source_centers=['0','270'],
               hessian_checks={str(order): float(hessian(
                   x,mass,np.array([0.,270.]),order)[0,1])
                   for order in [24,40,64]},
               actual_colored_source_checks=[])
    for opposite_mass in [1/10,1/100]:
        for displacement in [0.,1/100]:
            case = dict(x=np.r_[x,270.+displacement].tolist(),
                        mass=np.r_[mass,opposite_mass].tolist(),
                        bit=np.r_[np.zeros(len(x)),1].tolist(),
                        source_x=0.,source_bit=0)
            record = dict(opposite_mass=opposite_mass, displacement=displacement,
                          actual_prior=case,
                          grid_checks={str(order): float(base.derivative_grid(
                              np.array(case['x']),np.array(case['mass']),
                              np.array(case['bit']),np.array([0.]),order)[0,0])
                              for order in [40,64]},
                          adaptive_check=base.derivative_quad(case))
            out['actual_colored_source_checks'].append(record)
    target = Path(__file__).parents[1] / 'results/alternate_clean_cauchy_shannon_counterprobe.json'
    target.write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out),flush=True)


if __name__ == '__main__':
    main()
