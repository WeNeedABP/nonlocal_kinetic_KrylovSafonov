# Independent audit of the finite kinetic spacetime probe

Date: 2026-10-26. Reviewer: `/root/clock_variance`.

Scope: the finite stencil, optimization signs, saved arrays, and explicit
continuation. **NO_GAP_FOUND in this finite, floating-point scope.** This is
not an audit of a continuum counterexample, convergence theorem, global
variable-kernel optimizer, or the unrestricted Holder target.

The reviewer did not author the model. The reviewer read its complete
source, reconstructed the algebra, and wrote a separate array reader which
does not import the optimization model. Reproducible residual outputs are
in `kinetic_spacetime_array_audit_20261026.py` and its `.json` output.

## Frozen material inspected

- `kinetic_spacetime_milp_20261026.py`: initial complete read at SHA1
  `e246d7582b675af2532e01483940cd95168edefb`; the subsequent additive
  spatial-boundary option was inspected at SHA1
  `6addbaaf5a844b4d2b5e635627fcdf59df250ecd`.
- `kinetic_spacetime_sensitivity_free_c16_20261026.npz`:
  `a805bc2bcf6f99a1228b56c07627d146dd9b1f69`.
- `kinetic_spacetime_sensitivity_both_smooth_c16_20261026.npz`:
  `25621cfa5ab4737bfc83dd208b92a8a817c0987d`.
- The corresponding two JSON reports were read and compared with the
  arrays. Their objectives agree exactly in the saved floating-point data.

## Finite mathematical formulation

For each positive-time interior grid point, write D_k for its symmetric
velocity second difference and w_k>0 for the saved radial weight. The
admissible discrete collision values are exactly the interval

    [sum w_k(lambda D_k^+ + Lambda D_k^-),
     sum w_k(Lambda D_k^+ + lambda D_k^-)].

Here D^- means min(D,0). Independent coefficients a_k in
[lambda,Lambda] attain the entire interval: the sum is an affine map from
a connected box to the real line and attains the displayed extrema.
Using the same a_k for the two destinations at offsets +/-k imposes
increment evenness. It does not impose pair symmetry between different
source grid points, which would be an unjustified restriction.

The binary constraints in `build_milp` force P=max(D,0) exactly when
D is in [-2,2]: z=0 gives P=0 and D<=0; z=1 gives P=D>=0. The two PDE
inequalities are respectively transport<=upper+forcing and
transport>=lower-forcing. The separate direct reconstruction of an
admissible kernel is correct, including zero-width intervals. Main rejects
nonzero forcing because the unconstrained fixed-policy adjoint source
optimization alone need not enforce the state box; the audited runs all
have forcing zero.

The transport is backward Euler plus the correct upwind approximation
to +v partial_x f: for v>0 it uses v(f_i-f_(i-1))/dx; for v<0 it uses
v(f_(i+1)-f_i)/dx. Each current-time implicit block is a nonsingular
M-matrix. Its off-diagonal entries are nonpositive and its diagonal
dominates the current-time off-diagonal sum by at least 1/dt. Thus
bounded initial and boundary controls propagate the box [0,1].

The radial weights integrate r^(-1-sigma) over the positive-radius bins.
The first weight also includes

    dv^(-2) integral_0^(dv/2) r^(1-sigma)dr.

This is the declared quadratic second-difference treatment of the
unresolved central cell. There is no missing factor two: writing the
even continuum integral over positive radii already produces the full
symmetric second difference. The final weight integrates the remaining
positive-radius tail, where both destinations use the same far value.
These are exact statements about the chosen finite quadrature, not an
error estimate for rough continuum solutions or coefficients.

## Fixed-policy optimization and bounds

With A_I f_I+A_B f_B=0, and objective c_I f_I+c_B f_B, solving
A_I^T p=c_I gives boundary gradient c_B-A_B^T p. Selecting the upper
or lower bound according to this gradient minimizes the objective
globally for this fixed kernel. The derivative with respect to an
interior radial coefficient is p_r w_k D_(r,k), matching the code's
policy direction. Its line search only claims improvement. This does
not certify a global optimum over kernels or even a stationary point
when the finite line-search list is exhausted.

An additional small-grid check assembled the equality matrix separately
from raw finite differences, used nx=5, vm=2, nt=2, sigma=1,
lambda=.25, Lambda=4, horizon=.75, smooth initial/velocity-exterior data,
and independent coefficients from numpy default_rng(34). SciPy linprog
and the sparse-adjoint optimum differed by 4.45e-16. The independent
equality residual was 2.67e-15 and the adjoint dual-value difference
3.34e-16. Values remained in [0,1].

## Saved-array checks

| Case | Adjacent objective at .75 | Maximum direct collision residual | Continuation residual |
| --- | ---: | ---: | ---: |
| free c16 | .9484755779715277 | 1.431e-13 | 5.174e-14 |
| smooth initial and velocity-exterior c16 | .3431972967806762 | 1.082e-13 | 5.479e-14 |

The free c16 file additionally saves the selected policy kernel; its
independent residual agrees with the reconstructed kernel's residual.
The smooth c16 file predates that saved field, so its check uses its
explicit reconstructed admissible kernel. Both saved kernels lie in
[.25,4]. The largest value-box overshoot is 2.23e-16 in the free case;
all other reported box bounds hold in the saved arrays. These errors are
ordinary floating-point residuals, not interval-arithmetic certificates.

The independent reader also checked all PDE base indices, the quadrature
weights, the Pucci inequalities, and the fixed smooth initial and
velocity-exterior profiles. Every declared fixed profile matched exactly.

Both arrays contain eight actual implicit evolution steps from .75 to1
using the constant lambda kernel. Their initial continuation slice is
exactly the attained .75 slice. All spatial, velocity-exterior, and far
boundary controls are frozen exactly at that slice, and the continuation
has the small residual shown above and values in [0,1]. Therefore .75 is
not being treated as a final endpoint with no later discrete equation.

## Interpretation limits and one clarified control convention

The two audited cases retain free optimized positive-time spatial
boundary values. In particular `both_smooth` means smooth initial data
and smooth velocity-exterior/far data, not fully prescribed smooth
spatial inflow. This was raised with the author, who agreed to state it
explicitly and added a separate `spatial_mode` option. The additive option
was inspected; new all-smooth/all-constant output files are not covered by
the two frozen-array checks above.

Nothing here estimates interpolation errors, controls continuum source
residuals, proves compactness as all meshes vanish, or constructs bounded
classical target solutions. Coarse velocity resolution, the central-cell
closure, and optimized exterior data must remain visible in interpreting
the large finite-grid increments. A sequence of large feasible discrete
increments is evidence for a further investigation, not a continuum
counterexample.
