# Independent audit of amplitude averaging for the whole hinge copy

Date: 23 November 2026 UTC. Auditor: `/root/repository_history`.
Source: AWC37,
`../notes/challenge_amplitude_averaged_whole_copy_and_boundary_debt.md`.
Exact audited Git blob: `796838cfa664f97709519a3596357053e7185f1e`.
Verdict: **NO_GAP_FOUND in the positive-age identities, fixed-prior copy
budget, and single-law rectangle scope**. This is a written review,
not formal verification or a complete-current closure.

## 1. Scope and sources inspected

Read AWC37 in full. Reconstructed its Gaussian derivative from the
full ACD37 source `b5bca306e9c93890bfcfb041b2de0dd6b20ba282`,
and its hinge pair/decision from HPE37
`988fa0496328671ae425faede1f9ee56f8c767c1`. The full HSL37 law
construction `7a6ca0eca9566c36bd31aef0cc2f789ce284c7c5` is the
auditor's source, independently audited at
`5bb9e6ad83dddf869c5579cc4162cdb3a7a9b043`. Re-read LGR37
`68b66e5173ba296d528dba77fa4dbf2a2f27c958` for the optional
height-only signed gauge.

This audit checks AWC's new identities and their limiting and
law-selection claims. It does not import a coefficient potential,
small prefactor, or Brownian propagation theorem from the external
comparison discussed in AWC section 7.

## 2. The covariance derivative and amplitude telescope

For a covariance direction H, Gaussian differentiation gives
(1/2) H:D_y^2 K_C. The optimized envelope differentiates only K.
After output integration by parts, the Hessian of the loss contains
2M grad(theta) tensor grad(theta); the term with D_y^2 theta
vanishes by the actual hinge balance. Thus

    D F(C)[H]=int M grad(theta)^T H grad(theta)dy
             =int v^T C^(-1)H C^(-1)v/M dy,

with exactly the factor in A3. The weak first derivative treatment
at hinge thresholds is sufficient. An indefinite symmetric H is
handled by linearity of the covariance differential on a positive
covariance neighborhood; no covariance-order claim for H is needed.

Taking H=C_s proves s partial_s F(sC)=E_s. The nonnegative scalar
energy integrates to F(s1 C)-F(s0 C), including the optimized
decision's adaptation. The range F<=1 follows from theta=0 and
the disjoint active caps, not from an inverse feature-mass bound.

## 3. The physical-coordinate shear is essential and correct

The exact current physical future vector is (t-u,I), whose
time derivative is E(t-u,I). Consequently the physical covariance
derivative has the deterministic shear E C+C E^T in addition to
the removed boundary variance marks. Thus, at fixed physical
prior and heights,

    E Copy F=partial_tau E F(C_tau)
                +E D F(C_tau)[E C_tau+C_tau E^T].

This agrees with the independent reconstruction in LCO37. Keeping
the terminal prior fixed instead would give a different derivative.
AWC does not make that substitution.

The current physical covariance scales as D_tau Sigma_minus D_tau,
where Sigma_minus is one fixed deterministic shear of ACD's
normalized covariance. The matrix in A7 is therefore
B_tau=A+tau E=D_tau(A+E)D_tau^(-1). Its action on the covariance
gives exactly both terms above. Scaling the whole covariance by s
does not alter this identity. Every copy adaptation is already
included and is not added a second time.

## 4. Shape factor and the amplitude boundary debt

Put O=C_tau^(-1/2)D_tau Sigma_minus^(1/2). Then O is orthogonal,
and direct multiplication gives

    C_tau^(-1/2) B_tau C_tau^(1/2)
      =O [Sigma_minus^(-1/2)(A+E)Sigma_minus^(1/2)] O^T.

This verifies the asserted equality of norms, not merely a
dimension-dependent comparison. The symmetric quadratic form
associated with B_tau C_tau+C_tau B_tau^T is bounded above by
chi times the scalar-amplitude energy. A3 then gives A8 after
integration in s. The bound is valid even though an individual
normalized dilation quadratic need not have one sign. The true
copy itself is nonnegative by common-convolution monotonicity.

The factor chi is kept correlated with the amplitude boundary
difference. Its positive moments follow from the normalized
covariance norm and inverse norm; it is not factored out as E chi.
The source-only gray penalty has exactly zero covariance and
amplitude derivatives, so A9 is valid for the signed gauge as well.

## 5. The age brackets and sign of the two edges

For m=lambda_min(Sigma_minus), M=lambda_max(Sigma_minus),
the covariance order brackets s C_tau between s m D_tau^2 and
s M D_tau^2. With b=(s1 M/(s0 m))^(sigma/2), the velocity block
of s0 m D_(b tau)^2 is exactly the required upper velocity block;
its position block is even larger since b>=1. This proves A10.

The age integral is exactly

    int_epsilon^R [H(b tau)-H(tau)]d tau/tau
       =int_R^(b R)H(r)dr/r-int_epsilon^(b epsilon)H(r)dr/r.

This remains the correct algebra if the two endpoint intervals
overlap. H is increasing and between zero and one. In particular
the positive edge is the COARSE edge and the total is at most
log b. Multiplication by the correlated nonnegative chi and
expectation therefore give A12. The moment E[chi log b] is finite
from the stated positive/inverse covariance moments. No physical
prior moment or output-density lower bound is needed.

## 6. One law, legal parameter order, and the time-terminal rectangle

A compact amplitude family can be inserted into HSL's bounded raw
objective before maximizing the sourcewise row. The positive output
regularization and its removal work with the additional finite
measure ds/(sW); all amplitudes keep their own decisions and share
one physical prior and one selected row. Actual positive feature
masses do not depend on the observer. The statement is correctly
restricted to the fixed classical stage, annulus, age cutoff, and
compact amplitude interval.

If CPC/KCS is used, multiplying covariance by s changes its Poisson
intensity to c s^(sigma/2) and its cap to s A_cap. The source
explicitly requires the small-intensity condition at the largest
amplitude before law selection. Its constants are not declared
uniform as that family is enlarged.

For each terminal T, integrating d_t Fcal=Pcal-Ccal from zero to
T-epsilon gives the two displayed edges in A13. Reordering the
triangle gives t in [0,S-epsilon] and age in [epsilon,S-t]. A12
then applies at each fixed actual mu_t and height field, even when
the selected law depends on epsilon. This proves A14 without
postulating a singular-age limiting nonlinear law. Any source-only
gray term remains in the physical contribution and both edges.

## 7. What the audit does not supply

The result is a uniform absolute copy budget on the declared
amplitude/time-terminal rectangle. Division by W leaves the
positive term (sigma/2)E chi, so the displayed budget does not tend
to zero merely by widening the amplitude interval. The covariance
moments may also change if intensity is retuned.

The positive coarse edge is not a favorable fine edge, and it has
not been paid by the physical current. A tunable multiplier,
coefficient potential, or actual raw-current credit remains needed
for that step. The early activation obligation in HSC and the
unrestricted target are unchanged by this audit.
