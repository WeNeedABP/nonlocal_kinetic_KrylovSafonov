#!/usr/bin/env python3
"""Reproduce the decisive Gaussian refinements and tiny-atom diagnostics."""
import argparse
import json
import math
from pathlib import Path
from power_mixture_collision_probe import compute


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', required=True)
    args = parser.parse_args()
    rows = []
    for q, sd in [(1.4, .5), (1.1, .5), (1.02, .5), (1.4, 1.)]:
        for n, length, hermite, gamma in [(16, 96, 64, 96),
                                         (17, 96, 128, 192),
                                         (18, 192, 128, 192)]:
            row = compute(1.8, q, .12, [0.], [1.], 100,
                          2**n, length, sd, hermite, gamma)
            row['family'] = 'gaussian_refinement'
            rows.append(row)
    for sigma in [.6, 1., 1.4, 1.8]:
        for a in [.02, .1, .4]:
            for exponent in [.1, .5, 1., 3.]:
                delta = math.exp(-exponent/a)
                row = compute(sigma, 1+a, .12,
                              [0., .12/math.sqrt(a)], [1-delta, delta],
                              100, 2**16, 96)
                row['family'] = 'tiny_atom'
                row['contamination_exponent_C'] = exponent
                rows.append(row)
    path = Path(args.output)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps({
        'scope': 'Numerical diagnostic, not rigorous interval enclosure',
        'records': rows}, indent=2)+'\n')
    print(json.dumps({'saved': len(rows), 'output': str(path)}))


if __name__ == '__main__':
    main()
