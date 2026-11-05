# Finite projective-profile search: no contracting candidate found

Date: 2026-10-26. Investigator: `/root`.
This is a finite numerical diagnostic, not a certificate, a proof of
impossibility, or an admissible target counterexample.

The two scripts `projective_capture_profile_probe_20261026.py` and
`projective_refined_capture_probe_20261026.py` test a small-alpha logarithmic
homogeneous cost at sigma=1. The profile is
psi(z)=log(1+z^2)+a linear combination of21 Gaussian bumps, with bounded
coefficients. The forward transport contribution is
z[1-z psi'(z)/2]. The original even residual kernels use their worst
positive/negative second-difference bounds. All spatial-angle collocation,
increment quadrature and capture targets are explicitly finite in the code.

The first model replaces pieces of independent marginal channels by one
velocity-target capture channel. The second couples the common stable
floor synchronously except for two half-rate shifted-overlap channels,
and keeps only the excess kernels independent. The latter preserves
the same two marginals: its removed density from either floor is
(q_D(w)+q_D(w-D))/2, bounded by the original lower stable density.

The optimized finite slack eta would need to be positive for a candidate
of the tested form. The final policy-iteration values were:

| Lambda/lambda | Independent-floor model eta | Synchronous-floor model eta |
|---|---:|---:|
| 1 | -5.465815 | -0.268591 |
| 1.2 | not run | -1.849464 |
| 2 | -11.263754 | -7.035021 |
| 5 | -29.680289 | -26.305779 |

The result files retain every tested policy, coefficient vector, solver
message and measured solve duration. Per-contrast solve times were about
0.4--24.4seconds. The first model's maximum reported finite residual was
about1.15e-4; the corrected second model's was about1.29e-4. Thus even the
finite inequalities are approximate, not exact-rational certifications.

A reporting bug initially included the original independent stable floor
when recomputing residuals for the synchronous-floor model. Its LP itself
used the intended matrix. The recomputation was corrected and the entire
second search rerun; the stored second JSON contains only that corrected
run. This did not change the optimized eta values. No numerical process
was left running after the corrected searches finished.

There are unestimated quadrature tails, a finite basis and coefficient
bounds, finitely many controls, and a local policy-iteration search. Failure
to find positive eta says nothing definitive about a larger profile or
coupling class. Successful co-adapted coupling is known even in the
additive Brownian Kolmogorov case; the primary-source check is separately
recorded in `kolmogorov_coupling_primary_check_20261026.md`.

For orders above one, this diagnostic's log(1+z^2) base would also need
tail repair before any continuum argument: its transport decays only as
1/|z|. A base (1/2)log(1+|z|^(2(1+sigma))) has the appropriate faster
transport tail. The present run uses sigma=1 only and asserts no such
general-order certificate. The rigorous positive result remains VCB's
local velocity-dominant cone, whose position-dominant extension is open.

## Wider and cyclic probes; recovered provenance

The wider base 0.5 log(1+z^4), 33 Gaussian basis functions and expanded
finite grid also produced no positive slack. The cyclic variant used
N=2,3,5,9 on disjoint half-width bins. These are finite floating-point
diagnostics, with uncontrolled continuum quadrature/tail errors.

| Contrast | Wider symmetric model | Cyclic model |
|---|---:|---:|
| 1.0 | -0.460575460 | -0.305475427 |
| 1.2 | -2.384377698 | -2.147863348 |
| 2.0 | -8.617332141 | -8.372443698 |

Late source recovery found the symmetric full-overlap and cyclic
constructions already proved in KP6 and KP13 of `coupling_probe.md`
(db4951cee5f2ffa7472a29b1d9e44834702d4ba1); broader cycle sweeps were
already parked in KP14. These are not new constructions. RFC and its
separate audit reconcile the formulas and attribution. VCB is the new
local positive theorem.

The initial synchronous-floor probe also used only partial overlap and
left both excess kernels independent. KP6 permits maximal overlap and
synchronization of the excess common part, halving the positive-part
mismatch coefficient. These negative slacks therefore do not even test
the full saved KP6 inequality. One corrected diagnostic is saved
separately. Unchanged broad cycle sweeps are parked again. A possible
specific enlargement is non-arithmetic finite-bin increment transport,
with exact marginals and rigorous within-bin and tail error bounds.
