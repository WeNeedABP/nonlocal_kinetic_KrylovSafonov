# Independent audit: the fixed-scale physical/auxiliary pair ledger

Date: 2026-11-19. Auditor: `/root/adjoint_duality`.

Reviewed source: `../notes/challenge_physical_auxiliary_bessel_pair_ledger.md`,
Git blob `2386d17c4a931a736fd75f2d10c7897ff1158a12`.

Result: **NO_GAP_FOUND in the stated identities and auxiliary/source
bounds.** This is not an audit of a coercivity theorem; the note explicitly
leaves that analytic step and its general actual-law extension unresolved.

## 1. Operators and signs

For convolution by a Gaussian of covariance `Q`,

    [T,S_Q]mu=partial_x . ((w_v G_Q)*mu)
             =-Q_vx:D_x^2 S_Q mu-Q_vv:D_xD_v S_Q mu.

Inserting `Q_p` gives the positive `h^(p+1) Delta_x` term and the
negative `h^p D_x.D_v` term. The symmetric matrix `Cmat_h` in (L5)
has exactly half the mixed coefficient in each off-diagonal block.
It is indefinite; no positivity of the full commutator is presumed.

The Bessel first-moment identity is
`(w Psi_m)*mu=-(b/m)grad_v P_m g`. Hence (L6) has the negative
mixed derivative sign shown. Applying `J` to the first smoothed physical
equation and retaining this commutator gives exactly (L8), including
the convolution of the matrix flux. The two original/observed mass
variables have not been exchanged.

The rescaled determinant of `2B_p` is `p^2+2p-1`; it is positive for
`p>=1`. The scaling in (L3) follows directly, with fixed-p constants.

## 2. Chain rule and full physical identity

Differentiating the power perspective gives the two derivatives in
(L10). Moving its second component through the self-adjoint Bessel
convolution yields the original-mass test `U_h` in (L11). The Hessian
quadratic form is

    eta''(z) grad z tensor grad z
      +w q(q-1)z r^(q-2) grad r tensor grad r,

so all mixed derivatives of the perspective are present in (L12).

The common Gaussian commutator contributes
`-integral Cmat_h:M_h`. The Bessel commutator belongs only to the
observed member and contributes

    -(b/m) integral F_z D_x.D_v P_m z.

One integration by parts in `x` gives exactly (L14), including the
negative ratio-gradient coefficient `-w q(q-1)r^(q-1)`. The matrix
flux differentiates the complete `U_h`; replacing that test by the
entropy derivative alone would change the identity.

These integrations by parts are verified in the smooth, sufficiently
decaying/compact-data calculation stipulated in Section 4. For actual
rough stopped laws, transport cutoffs, source atoms, entrance/exit
faces, and convergence of the nonlinear terms require the further
weak or truncation argument that the note explicitly reserves. The
all-prior auxiliary estimates alone do not supply that extension.

## 3. Auxiliary derivative and the critical face

Both masses follow the same `B_p` auxiliary diffusion, so (L15) has
the exact explicit-weight reaction `+w'P_q`. Both the coefficient
numerator and its denominator also follow this same flow at fixed
`m`, giving (L16) with factor two. Matrix averaging preserves the
ellipticity interval, and its bounded energy pays the stated label
dissipation without differentiating the original coefficient.

The Gamma mixture comparison uses the determinant ratio
`(1+2q_Gamma/h^p)^(-d/2)`, hence the power `k=pb` in (L17)--(L18).
At `theta=k(q-1)`, the power face is bounded, but its reaction has
the critical `1/h` upper envelope. The note correctly retains both
terms and does not infer separate integrability of the dissipation.

## 4. Common-source bound and surviving obligations

The reciprocal-potential theorem gives `||Jr||_infinity` logarithmic
in the auxiliary scale. Retaining one ratio inside `Jr^q` proves
(L21) at the critical prefactor. The Gaussian maximum uses
`det Q_p=h^(2d(p+1))`, so the additional regularized entropy test
`J log(1+z)` is also logarithmically bounded for bounded original
mass. Thus (L23)--(L24) follow for the single common original source.

Finite physical-time source jumps can be treated using the corresponding
total-variation stability of the functional, rather than assuming a
classical derivative at a zero mass. The regularized entropy has
bounded derivative at each fixed smoothing scale, and the perspective
part has the stability proved in the reciprocal-source note.

The source cost is genuinely paid for all `0<sigma<2`. The physical
matrix term, its convolution, the Bessel transport term, and their exact
ratio carriers remain in (L25). No step in the audited note removes
the reverse-carrier obstruction or converts the bounded power face
into finite unsmoothed spatial entropy.
