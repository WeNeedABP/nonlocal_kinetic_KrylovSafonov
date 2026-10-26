# A fixed-profile finite-annulus assignment diagnostic

Date: 2026-10-26. Requested by `/root`; executed by
`/root/quantitative_coupling`. Status: finite representative calculation,
not a certified coupling sign or continuum theorem.

FAC source `finite_annulus_assignment_coupling_20261026.md`, frozen
`76cf30db3215fea7745df9d76b7876bd8dc1a6c4`, was read completely. This
calculation holds FIXED the three final corrected KP6 profiles from
`projective_exact_overlap_corrected_probe_20261026.json`, frozen
`b3e3c9bf56a1223ebdc3a8ff0bc1772bc478316a`. No new profile or policy
iteration, parameter sweep, or source edit was performed.

The reserved sigma=1, lambda=1 annulus is 0.1<|w|<32. Each sign has
12 equal-stable-mass bins, with mass-median representatives. The total
mass is M=19.9375, each bin has mass 0.8307291667, and the largest bin
diameter is h=30.83987915. At each existing angular point the 24-by-24
representative cost matrix is minimized by SciPy linear_sum_assignment,
and multiplied by the bin mass. The sampled comparison selects the
best of that assignment, all existing exact KP6 targets, and zero.

| Contrast | Recomputed old sampled margin | Assignment-augmented margin | Points improved | Largest control improvement |
| --- | ---: | ---: | ---: | ---: |
| 1 | -0.1882072377 | -0.1882072377 | 71 | 9.46138657 |
| 1.2 | -0.8933165611 | -0.8932865151 | 71 | 5.11633913 |
| 2 | -3.3924249777 | -3.3922613127 | 72 | 4.57287032 |

The reported margin is minus the maximum sampled generator divided by
(1+z^2)^(-sigma/2). It is recomputed from the stored profile; small
differences from the preceding LP eta reflect its floating feasibility
residuals. No positive sampled margin is found. The maximum raw sampled
generators after adding assignment are respectively 0.18258784,
0.78171050 and 3.39220203.

The assignments represent exact product-bin couplings only AFTER paying
within-bin error. For these log(1+z^2) plus Gaussian profiles, the global
derivative bound L<=1+exp(-1/2) sum_i |c_i|/width_i gives FAC's 2MLh
error bounds approximately 416354.5, 400169.1 and 394492.0. These crude
bounds dwarf the sampled improvements. Thus this coarse partition gives
no certified actual-control improvement over the exact KP6 options.
Diagonal representative zero cost is not silently treated as an exact
product-bin synchronous channel; zero synchronization is a separate
admissible comparison. The original angular grid and jump quadrature
also remain uncertified.

Frozen files:

* `projective_fixed_assignment_probe_20261026.py`:
  `8d43299adfe0032a56ceb046367cb6859299b7b0`.
* `projective_fixed_assignment_probe_20261026.json`:
  `f5f81387147a1359ca2d09dd9a1be058fbd809cb`.

The stored assignment loop took approximately 0.035 seconds, excluding
imports and preparation. Every permutation, representative, bin edge,
fixed coefficient vector and angular control value is saved. Run with
`python projective_fixed_assignment_probe_20261026.py` in the repository.
Old scripts and results are unchanged. This executes one genuinely
broader finite control diagnostic; it proves neither success nor failure
of the full assignment family or the unresolved global barrier.
