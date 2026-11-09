# Author reconstruction of the spatial signed deficit transport identity

Date: 2026-11-09. Reviewer: `/root/cohort_decoder`.
Frozen source: `../notes/cohort_spatially_tested_signed_deficit_transport.md`
(SST), Git blob `a1f4cb33246c46e91ee7025f03de11093632ce1b`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: reconstruction by the SAME author,
at the parent's request. This is not an independent audit, a new
reviewer, a numerical verification, or a formal proof. It checks
the additional transport measure, source normalization, exits,
and first-moment passage against the already checked SAC interface.

AUTHOR_CHECK_RESULT: **NO_GAP_FOUND in the stated auxiliary scope.**
Independent review remains required before describing SST as
independently audited.

## 1. Exact conditional slack and spatial endpoint change

For a genuine source s with prebirth survival, put

    q_(s,t)=R_a(s,Z_s)
          +(1/a) E[integral_s^(t wedge zeta) d_n dl | F_s]
          -E[R_a(t wedge zeta,Z_(t wedge zeta)) | F_s] >=0.

Use zeta=zeta^R in SST1--14, and zeta=zeta_n in SST15--18.
If the source exits at birth, q_(s,t)=0. This is the precise
CONDITIONAL-expectation slack meant by SST's Q_psi. The pathwise
terminal R_a itself is not asserted smaller than its conditional
upper bound. Namely,

    Q_psi=(1/kappa_B) E sum_s 1_(s<=zeta)
               integral_s^T k(t-s) psi(s,X_s) q_(s,t)dt >=0.

Since X has no jump, psi(s,X_s) is unchanged by the source mark
and is measurable at the genuine postsource time. Multiplying
the conditional identity by this nonnegative factor is legitimate.
Changing it to psi(t wedge zeta,X_(t wedge zeta)) adds exactly
the terminal-weighted path integral in SST9. This reconstructs
the sign of the current and of Q_psi without an Ito formula for
the nonsmooth concave observable.

## 2. Positive segment measure and its size

SST6 is a nonnegative measure by Tonelli. A terminal weight depending
on the future of the segment is permitted in its definition; no
predictable compensator is evaluated with that weight. Conditional
expectation is used first when its mass is estimated.

For u=t-s, the segment length is at most u. Conditional SAC5 bounds
u times its terminal weight by u R_a(s,Z_s) plus

    (C_T/a)u^2[alpha(q(Z_s)+b r^(2-sigma))+eta_n]

in expectation. Source compensation applies to the resulting
POSTbirth functions, bounded by their full even receiving averages.
The normalized birth value costs C_T D_n/a; the normalized q birth
moment is bounded. Thus int u k<=h and int_(0,T)u^2k<=T h give
|M_h|<=C_T h D_n/a. No second moment of the age density beyond
the finite-horizon truncation is needed, and no factor kappa_B
or exponential source-count moment survives the normalization.

With the extra true velocity exit, |V_l|<=R_v for almost every l
inside every segment. At an exit-causing velocity jump the position
does not jump. Therefore the overshooting POSTvelocity cannot
invalidate the displacement bound or the support of M_h. Its
exit value is nevertheless retained in x_psi, including an exit
that occurs at the birth itself. This checks the most fragile
boundary distinction in SST2 and SST3.

## 3. Source compensation and age faces

The source indicator s<=zeta is the predictable prebirth survival
indicator. Compensation therefore uses the full receiving value
of R_a, not an illegally truncated even receiving pair. The
spatial multiplier is the same for the old and receiving values,
so its exact split is rho_psi+J_(B,psi). The nonnegative multiplier
allows the pointwise even-pair upper bound before expectation.
Only the positive part of the EXPECTED signed birth increment
is estimated in SST5.

Integrating the age convolution contributes F(T-s). Subtracting
the old population leaves the negative terminal age face.
Adding the actual alive seed contributes the separate positive
initial age face. The explicit current, drift allowance and
conditional slack then give SST11--12 with the displayed signs.
The exit, terminal-face and slack contributions may be dropped
only in the asserted upper-bound direction. This yields SST13,
and B^sigma<=h yields SST14 with no old-risk/age factor.

The result is not two-sided, does not estimate a pointwise positive
part or total variation, and does not license an arbitrary signed
test in the concavity step. The source keeps those limits explicit.

## 4. The original-exit current when sigma>1

Drop the terminal weight to obtain M_h^0. At a source age u, the
ordinary PREvelocity has the uniform stable tail. The bounded
source mark changes it by at most one, and the actual conditional
future maximal tail is at most C u A^(-sigma). Multiplication by
the segment length u and normalized source compensation give

    M_h^0{|v|>A}<=C_T A^(-sigma)
                            integral_0^T ds integral_0^(T-s)
                                                k(u)u(1+u)du
                  <=C_T h A^(-sigma).

This estimate uses the full actual row after birth, so its constant
is uniform in the diverging annular source rate. Combine it with
|M_h|<=C_T h epsilon. Splitting the layer-cake first-moment integral
at a fixed multiple of epsilon^(-1/sigma) gives
int|v|dM_h<=C_T h epsilon^(1-1/sigma) when sigma>1 and epsilon<=1.
The constant retains the fixed order sigma; no uniformity as
sigma decreases to one is asserted. At sigma<=1 this particular
tail integral diverges, exactly as SST states.

This proves absolute integrability of the untruncated transport
current before any spatial output cutoff is removed and yields
SST17--18. It does not remove the original validity exit.

## 5. Retained scope

All observables are the own concave PHASE deficit on the specified
actual OEG law. No common Markov transition, spatial posterior,
affine velocity carrier, copied-information cancellation, or
inter-tag overlap is deduced. RTC's later raw-TSC decoder is on
a different auxiliary law and cannot be substituted into SST's
identity without a fresh same-law construction.
