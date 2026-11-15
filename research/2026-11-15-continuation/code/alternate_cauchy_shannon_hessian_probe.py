#!/usr/bin/env python3
"""Full-tail mixed source Hessian diagnostic for Cauchy Shannon loss.

For F(mu)=int (p*mu) log(K*mu), the off-diagonal source Hessian is
 int (p_s K_y+p_y K_s)/P - K_s K_y Q/P^2.
All off-diagonal entries being nonnegative is equivalent to positive
source monotonicity of the two-color Shannon face on this finite class.
This program supplies evidence only.
"""
import json
import time
from pathlib import Path

import numpy as np

import shannon_compensated_source_probe as base
from alternate_cauchy_mixed_cluster_probe import geometric_nodes


def hessian(x, mass, source, order=16):
    f, w = geometric_nodes(np.r_[x, source], order)
    k, p = base.kernels(f[:, None] - x[None, :])
    P, Q = k @ mass, p @ mass
    ks, ps = base.kernels(f[:, None] - source[None, :])
    left = ps.T @ ((w / P)[:, None] * ks)
    return left + left.T - ks.T @ ((w * Q / P**2)[:, None] * ks)


def main():
    started = time.perf_counter()
    rng = np.random.default_rng(2026111516)
    best = []
    negative = 0
    count = 3000
    for case_id in range(count):
        n = int(rng.integers(2, 9))
        scale = 10 ** rng.uniform(-2., 4.)
        x = np.sort(rng.uniform(-scale, scale, n))
        mass = np.exp(rng.uniform(-12., 5., n))
        mass /= mass.sum()
        source = np.unique(np.r_[x, (x[:-1]+x[1:])/2, 0.])
        H = hessian(x, mass, source)
        at = np.unravel_index(np.argmin(H), H.shape)
        value = float(H[at])
        negative += value < -1e-7
        case = dict(case=case_id, value=value, x=x.tolist(), mass=mass.tolist(),
                    sources=[float(source[at[0]]), float(source[at[1]])])
        best.append(case)
        best.sort(key=lambda z: z['value'])
        best = best[:10]
        if (case_id+1) % 500 == 0:
            print(json.dumps(dict(completed=case_id+1, negative=negative,
                                  best=best[0], elapsed=time.perf_counter()-started)), flush=True)
    for case in best:
        case['order_40'] = hessian(np.array(case['x']), np.array(case['mass']),
                                  np.array(case['sources']), 40).tolist()
    out = dict(status='NUMERICAL_DIAGNOSTIC_NOT_PROOF', completed=count,
               negative_cases=negative, elapsed=time.perf_counter()-started, best=best)
    target = Path(__file__).parents[1] / 'results/alternate_cauchy_shannon_hessian_probe.json'
    target.write_text(json.dumps(out, indent=2) + '\n')
    print(json.dumps(out), flush=True)


if __name__ == '__main__':
    main()
