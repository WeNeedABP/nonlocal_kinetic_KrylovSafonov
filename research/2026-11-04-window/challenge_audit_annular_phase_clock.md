# Audit of the annular clock extensions

Date: 2026-11-04. Auditor: `/root/core_challenge`.
Result: **NO_GAP_FOUND**, in the one-dimensional finite-activity scopes.

Sources read in full:

- `regularization_annular_clock_spatial_krylov.md` (ACK), frozen blob
  `4f34127fb305394634834bd22f1ce55ac16b91b9`.
- `regularization_annular_clock_phase_krylov.md` (APK), frozen blob
  `52ab23e3945f20880e2fae17bb09eb3d8a42176e`.

This extends the independent LCK receipt in
`challenge_audit_lattice_clock_spatial_krylov.md`, with the same inherited
BMK input and without enlarging any result to an infinite residual.

## Fixed dominating mark measure

ACK's deterministic finite measure domination allows the stopping-time
first-mark bound to retain a separate mark variable w. For fixed w,
the waiting-time map to elapsed time and position has determinant
`|w|`. The lower mark-size bound pays its reciprocal uniformly. The
total mass of the dominating measure then gives ACK4. A moving mark
atom not dominated by that one finite deterministic measure cannot be
inserted into this calculation. ACK explicitly excludes that step.

Campbell's formula, source velocity displacement, and the source-to-target
time bookkeeping are exactly those audited for LCK. The lower total
rate and lower mark size give the required covariance lower bound in
dimension one, while the upper total rate and upper mark size bound
the covariance and fourth moment. The fixed structural phase rescaling
for maximum marks above one is legitimate. This proves the stated
spatial occupation conclusion with the same explicit initial-clock
remainder.

## Full phase map and its Gaussian majorant

For APK the map from `(s,u,w)` to
`(ell=s+u, y=v0*ell+w*u, z=w)` has Jacobian determinant w. Thus the
continuous mark-density upper bound contributes `epsilon^(-3)` and
the reciprocal Jacobian contributes `epsilon^(-1)`, as claimed. The
rectangle in APK5 is an enlargement of the exact triangle at fixed
mark. After actual-birth compensation the prefactor is
`epsilon^(-6)`, and the rectangle is centered at the old phase after
the outgoing shear `x+ell*v`. Both source velocity shifts are included
in its two doubled widths.

The sheared BMK covariance Q_ell is correct. After conjugation by
`diag(epsilon*(ell+h0),epsilon)`, it has uniformly bounded operator
norm. A sufficiently large fixed multiple of that diagonal square is
therefore a larger covariance D_ell in the positive-semidefinite order.
Convolving the sheared BMK copy by the Gaussian of covariance
`D_ell-Q_ell` produces exactly APK9 and cannot increase its Lp norm.
This is a valid covariance enlargement; it does not assert that the
thin conditional width of Q_ell directly dominates the entire rectangle.

The determinant square root of D_ell is a structural multiple of
`epsilon^2*(ell+h0)`. Both normalized coordinates are bounded on the
required rectangle, so its indicator is bounded by this volume factor
times the D_ell Gaussian. The resulting lag weight is
`epsilon^(-4)*(ell+h0)*exp(-lambda*ell/epsilon^2)`, with bounded integral.
Translation of the source time and Minkowski prove the full spacetime
phase Lp bound. The measure before the second jump retains its separate
mass at most `2epsilon^2/lambda`.

## Limitations kept

Both extensions use exact affine flights between actual jumps. APK
additionally uses a continuous upper density in the mark variable; its
full phase conclusion is not asserted for a lattice. These hypotheses
are substantive and verified for the indicated fixed stable annuli
after diffusive normalization. Constants may depend on the fixed
annular ratio. Neither source deletes, absorbs, or conditions away an
infinite smaller-jump component, and neither establishes the original
unrestricted Holder theorem.
