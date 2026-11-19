# Super-Gaussian clock diagnostics: scope and failed mixture validation

Date: 2026-11-18 UTC. Author: /root/native_current.
Identifier: **NSD31**, version 1.
Status: computational diagnostics only; no numerical value below is a
certified full-space clock bound.

The scripts and JSON outputs in ../computations/native_supergaussian_*
test sourcewise scalar NSG31 clocks. They do not simulate the actual
native law and cannot refute the repository target.

## Scalar probes

The initial direct quadrature suffered cancellation of observer log
ratios at tiny marks. Its files are retained as
../versions/native_supergaussian_clock_probe_v1.py and .json.
The current implementation computes log ratios using log1p/expm1,
resolves the local score/Hessian scale, and includes the analytic
quadratic small-mark tail.

The zero-cross scan used the exact covariance family NHP12. In the
optimistic exact-cap eta=0 case, finite output-grid minima included
approximately gamma=1.323 for sigma=1.5 and q1/q0=1, gamma=6.685
for sigma=1.5 and ratio 3, and gamma=3.962 for sigma=1.75 and ratio 3.
These are minima over the sampled outputs and parameters. They are
not upper bounds on the full sourcewise clock.

Higher powers improved the optimistic exact-cap diagnostics but did
not produce a small high-contrast clock on the scanned grid. For example,
the formal exact-cap n=infinity scalar profile gave approximately
4.904 at sigma=1.5, ratio 3, p=3.5, and 3.440 at sigma=1.75,
ratio 3, p=2.833333. NHP31 explains why the exact-cap large-n limit
cannot certify a fixed-positive-slack high-power construction.

## Positive mixtures and the rejected v1 output

The sourcewise operator obtained by taking an infimum over q,x,y
is homogeneous and concave in the triplet (G,G_+,G_-). It is therefore
superadditive under positive mixtures. The mixture script uses the
sum of the component lower currents, which is a valid but potentially
strict lower bound for the current of the mixture.

The v1 linear program normalized each output row by its largest
unweighted component. An unused broad component could dominate this
normalizer while the chosen mixture density underflowed. This produced
a false numerical feasibility declaration: a subsequent division by
the actual mixture density gave a large negative relative residual
(about -3846 in one case). The original v1 script/output are retained
under ../versions/native_supergaussian_mixture_probe_v1.* and are
invalid as feasibility evidence.

The v2 script imposed positive component weight floors and checked
the relative residual against the actual mixture density. None of its
three completed scans found a validated feasible solution below the
searched clock ceiling 30. Its original output still printed the ceiling
with all-zero placeholder weights; those files are preserved as v2 in
../versions. The current v3 file changes only that reporting: such a
case now has status no_validated_grid_feasible_solution_below_30 and
null clock/residual fields. It does not silently interpret the search
ceiling as a feasible clock.

These finite-dimensional, finite-grid failures do not prove that a
positive mixture cannot work. The imposed positive weight floors also
exclude many mixtures. No further broad numerical scan was pursued:
the current mathematical bottleneck is a rigorous shared-current or
receiving estimate, rather than an unverified grid optimum.

