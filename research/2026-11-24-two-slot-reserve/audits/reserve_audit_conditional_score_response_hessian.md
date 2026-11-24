# Independent audit of the conditional-score response Hessian

Date: 24 November 2026 UTC. Reviewer: `/root/two_slot_reserve`.

CANDIDATE_VERSION:
`research/2026-11-24-two-slot-reserve/notes/root_conditional_score_variance_and_response_hessian.md`,
Git blob `e33936aa8d5b64ead1a3a6135a4113acb69e4011`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE:
An independently running collaborating agent read the complete frozen
note, reconstructed its Schur complement and integrated Gaussian
identities, and checked both quantitative response criteria. The reviewer
had independently obtained the variance identity in a separate static
two-source calculation before reading this note. This is a written
mathematical audit, not formal verification.

SCOPE_CHECKED_AND_NOT_CHECKED:
Checked the local identities and inequalities S1--S7 in the declared
compact-prior, fixed-p class, including zero source weights and the
limitations on unproved approximation passages. No finite stable-shift,
rough-row, native-law, or original PDE conclusion is covered.

VERDICT: **NO_GAP_FOUND**.

ISSUES:
No material issue found in the stated scope. The uniform Fisher-weighted
response condition in S7 is an extra hypothesis and remains explicitly
unproved for the original target class. The conclusion must retain it.

MOST_FRAGILE_STEP_RECONSTRUCTED:
The receiver Hessian is 2[K0+(m-1)chi]; its mixed derivative is
2s^(m-1)DB. The Schur complement is therefore exactly

    [(2s^(m-1)DB)^2]/[2(K0+(m-1)chi)]
       =[2chi/(K0+(m-1)chi)]C(DlogB)^2.

The Euler joint has output marginal PR^p, since
int mu(dz) s(z)^m K(y-z)R(y)^(p-1)=A(y)R(y)^(p-1).
Moving Gaussian derivatives to the two output densities and integrating
by parts gives the uncancelled term

    p(1-p)int (DA-R DP)R^(p-2)DR
       =p(1-p)int P R^(p-2)(DR)^2=V.

Also DlogB=(p-1)E_rho DlogR. Thus the conditional variance carries
coefficient one and the remaining conditional mean carries

    1-2(1-p)/(2-p+pK0/chi)
       =p(1+K0/chi)/(2-p+pK0/chi).

This independently reconstructs S1. For S6, the response coefficient
as a function of chi has the exact decomposition

    p/(2-p)+[2p(1-p)K0/(2-p)]/[(2-p)chi+pK0],

which is positive, decreasing, and convex. Jensen is therefore applied
with the correct inequality direction. S5 is a direct split of the
conditional-mean Fisher measure. S7 follows with a positive constant
no larger than min{1/c0,theta/(2L0+theta c0)}.

SOURCE_AND_HYPOTHESIS_CHECKS:
QRH37's complete source was read at blob
`862284cea9f73b665837f936cc8092a7d61199ae`. QSE source
`ffc8eb9089f566b50757e9585d72eb0c371b3139` supplies the actual
same-prior variables and stationarity. All displayed conditional laws
are Euler-weighted laws; none is incorrectly declared Gaussian.
Compact support and a nonzero colored measure imply Gaussian-tail
integrability at each fixed p. In this class the logarithmic ratio
derivatives have at most the bounds obtained from differences of
compact Gaussian posterior means, so the fixed-p integration by parts
is justified. No stage-uniform tail bound is inferred from that fact.

The actual source-response ratio chi=k(v/s-1) is identified only on
positive source values. Every potentially undefined zero-source term
has zero C-weight and is interpreted in the declared continuous sense.
