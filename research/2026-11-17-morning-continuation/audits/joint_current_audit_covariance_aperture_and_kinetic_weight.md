# Independent audit of CAS27 covariance apertures and weights

Date: 2026-11-17 UTC. Reviewer: `/root/joint_current`.
Target: `notes/alternative_covariance_aperture_sides_and_kinetic_weight_ledger.md`,
CAS27 v1, blob `0c2ff526ce761e9809a6dc9e3e0a24a1252fac06`.
Result: **NO_GAP_FOUND** at the written static/current-ledger scope.

For the two atoms separated only in x and actual covariance
`2 diag(c_x,c_v)`, the Gaussian affinity is exactly
`(1/2)exp(-a^2/(16c_x))`. The ratio of the two colored densities
is independent of v. Hence all physical marks and physical copy
heat have zero current, and the covariance vector field on this
diagonal family is `(0,D_a H(c_x))`.

The lower and upper side normals multiplied by line measure are
respectively `(alpha0,-1)dc_x` and `(-beta0,1)dc_x`. Their physical
fluxes cancel exactly; the radial faces have zero physical flux.
The positive adverse side persists as the lower radius decreases
to zero. In the full covariance domain of CAS6, positive
definiteness follows from `eta0^2<alpha0`; the lower velocity side
still has negative vv normal component. The note correctly limits
its exact two-side cancellation to the diagonal family, rather
than asserting it in the correlated full domain.

The weighted integration by parts in CAS7 has the correct sign.
Differentiating `r=tr C,S=C/r` gives
`DS[B]=(B-S tr B)/r`, proving CAS8 including its trace-zero angular
term. For the diagonal family, integrating the c_v derivative of
any compactly supported weight is zero at each c_x. Thus radial
and angular contributions cannot be independently dropped.

At fixed covariance and no backward copy, actual local physical
evolution is `H_s=-J_H`. MHD8 therefore gives CAS10 with the
written (slightly weakened, but valid) positive Fisher coefficient.
Differentiating the weighted integral and using CAS7 gives CAS11;
dividing M by H gives the exact bounded matrix A_eff and CAS12.
No derivative of A_eff is omitted in this nondivergence adjoint
weight expression: it arose by integration by parts of the FULL
divergence of `H L A_eff L^T`.

The congruence `C_hat=F_s C F_s^T` has the stated chain rule because
`F_s'=B0 F_s` and `F_s L_s=E_v`. Its Jacobian on Sym(2d) is
`(det F_s)^(2d+1)=1`. The remaining shear matrix and its two
opposite correlation-side signs are therefore genuine terms, not
a coordinate artifact that vanishes from the weighted equation.

Finally, CAS15's universal scalar shortcut fails by its own
characteristics: positivity at `(0,c)` would force positivity at
both endpoints `c-lambda T/2` and `c-Lambda T/2`. They must both
lie in the compact terminal support, which is impossible below
the stated width. Smooth zero extension at nonpositive covariance
ensures that a path reaching that region cannot escape the
argument. This test does not forbid coefficient-dependent weights
or paid covariance boundary inflow.

No fine/coarse mass estimate for such a coefficient-dependent
weight is supplied or inferred. The fourth-order remainder,
outside marks, changing labels, all covariance sides and time
faces remain as stated. The result is consistent with MHD's exact
matrix identity and HOC's static orientation countertest.
