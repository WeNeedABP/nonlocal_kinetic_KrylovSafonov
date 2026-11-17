# Audit of the exact logarithmic-corrector source derivative

Date: 2026-11-17 UTC. Reviewer: `/root`.
Status: CHECKED as a regularized same-prior identity and a limitation
of the proposed source cancellation. This is a written audit only.

Frozen source: LDC26 v1,
`../notes/native_logdet_corrector_source_and_exact_refit_current.md`,
blob `d98db2382be2b6a93d466dd4e30305a580812a31`.
The complete note was read, including its fixed-rho physical/copy
ledger and the explicit unregularized-limit obligations.

For `r=Pp(1-p)` and `Q=p^2 M0+(1-p)^2 M1`, direct differentiation
gives

    dr=p^2 dP0+(1-p)^2 dP1,
    dQ=p^2 dM0+(1-p)^2 dM1+2r(A0-A1)dp.

The last term follows from `pM0-(1-p)M1=r(A0-A1)` and is
essential. With `A_rho=Q/r+rho I`, differentiating
`F_rho=-r log det A_rho` gives exactly

    dF_rho=(f_rho+n-rho Tr(A_rho^-1))dr
                -Tr(A_rho^-1 dQ).

Insertion of the scalar posterior derivative reproduces every
coefficient in LDC6. On the renewal source, `dp=kappa(R/P)(v-p)dc`
and `dr=kappa(ell-r)dc`; consequently LDC9 contains the additional
term

    -2kappa r(R/P)(v-p)Tr[A_rho^-1(A0-A1)].

The determinant Bregman identity is applied to `A_B+rho I` and
`A+rho I`, so the rho-trace contributions cancel correctly.
Both the forward F sign and reverse Psi sign in LDC9--10 were
reconstructed. The scalar-matrix calibration has exactly zero
displayed Bregman bracket and a mixed term of either sign as
the incoming posterior varies. It establishes an algebraic
necessity, not realizability by a native kinetic family.

The full derivative tests are uniformly bounded at any fixed
rho>0 and positive copy floor. Conditional Gram matrices have
norm at most one; the exact relative copy scores bound their
output derivatives, even for a rare color. The physical
pairing retains `G(v+w)` at the true receiver, and the copy
pairing retains G(v). The source uses the current derivative
tests. Focal transport cancels against the explicit tau
dependence before phase cutoffs are removed. This can be
implemented with a spatial cutoff growing faster than the
velocity cutoff, avoiding an unproved first velocity moment.
Original-even pairing, the exact natural drift and the finite
full natural large-mark rate justify the remaining bounded
second-order tests. No derivative of the physical row enters.

BLC's logarithmic bound supplies dominated convergence for
the POTENTIAL as rho decreases to zero, including the literal
source potential with its own current loss. It does not bound
the displayed inverse derivatives, the mixed source term, or
the full physical/copy pairings uniformly in rho. The source
correctly retains these obligations. Its perspective concavity
is only in its matrix-perspective coordinates; the note also
explicitly rejects a universal Hessian sign in all scalar and
matrix density variables.

No gap was found in the stated identities. A log-determinant
potential bound by itself is therefore not a payment for the
signed native source. The independent symmetric matrix-risk
construction changes the functional and must keep its own
full ledger. Neither construction is a resolution of the
unrestricted Holder problem.
