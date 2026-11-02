# Independent audit of source-paid spatial information

Date: 2026-11-02. Auditor: /root/physical_response.
Verdict: NO_GAP_FOUND in the stated actual-law scope.

Audited covariance_source_paid_spatial_information.md (SPI), frozen
Git blob 672669c451e79d66766b349ce2bbd14f119d4da1, in full. Its CRP,
MSC, OPH and FWT dependencies retain the exact actual ordinary/source
trace and original-row conventions. CRP's gamma equals ordinary B only
in dt dP where this proof uses it; no stronger deterministic-time
version assertion is inserted.

## Quadratic and entropy estimates

For |v|<=R and receiving u in B1, the stable kernel lower bound is
lambda(1+R)^(-d-sigma). Averaging the receiver and Jensen give the
stated factor c_R. At each spatial base the truncated conditional
mean m_R minimizes the squared error of gamma. Since gamma is the
ordinary state posterior on the relevant dt measure, conditional
variance decomposition gives

 E[J_R m_R(1-m_R)]
   =E[J_R gamma(1-gamma)]+E[J_R(gamma-m_R)^2].

The first term is no larger than r_Z and the second is paid by the
physical Dirichlet cost. Using m_R as an estimator for all velocities
adds at most the tail probability. Optimization of R gives the exponent
beta/(d+sigma+beta), with the initial uncertainty term retained. The
identity E|I-E[I|X]|=2 E[m(1-m)] is exact for binary I, so the improvement
from a square-root estimate to an L1 posterior rate is justified.

For KL the receiving average has the right orientation: convexity in
the receiving parameter lowers KL(gamma_pre||gamma_receiver) to
KL(gamma_pre||q). Its conditional Bernoulli decomposition is the
entropy difference plus KL(m_R||q), with a nonnegative final term.
Introducing the truncation indicator costs at most h2(p_R); the omitted
velocity sector costs at most p_R log 2. This gives SPI3.2, and the
moment tail yields R^(-beta)log(eR). The optimizing logarithmic power
and the pure-initial-label simplification both have the claimed
exponents. Lower-semicontinuous KL boundary values are compatible with
the nonnegative finite source budget.

## Full-row reduction keeps one readout

The two functionals in SPI4 use the SAME noisy posterior b_h. Their
difference is therefore exactly 2 E[(I-m)L_k P_h b_h]. The bounded
vertical second derivative of P_h b_h and the even stable-row split at
|w|=h^(1/sigma) give |L_k P_h b_h|<=C Lambda/h. The color difference
has the intrinsic L1 bound just proved. This establishes the full-row
fixed-readout reduction without a receiving cutoff or a shifted-prior
comparison. It does not prove the same estimate after refitting the
posterior of m; the note explicitly preserves that distinction.

Combining this estimate with MSC/OPH uses the already proved exact
T=R+E identity and gives the displayed copied-rectangle bound. The
L^a/h term is only integrated over positive lower horizon epsilon;
no unpaid logarithmic zero-horizon endpoint is removed.

## Weighted original-profile trace

The receiving spatial comparison is the elementary inequality

 |gamma_post-m(x)|^2
   <=2|gamma_post-gamma_pre|^2+2|gamma_pre-m(x)|^2.

The first source integral is at most 2L because omega<=1. Forward
compensation bounds the second by 2 integral c_t E|B-m|^2 dt, and
E|B-m|^2=r_X-r_Z<=r_X. This proves SPI5.1 with its stated requirement
when a uniform bound on c_t is later used.

FWT's actual canonical clock and CRP's phase-only receiving identity
pay the L1 trace between clip U and gamma on the weighted marked
source. Squaring costs no extra factor because clipped colors lie
in [0,1]. Combining the two inequalities gives exactly SPI5.2. The
original martingale is not clipped before its terminal trace estimate,
and its overshoot term remains in FWT's payment.

## Remaining limitation

The results transfer small phase information loss to small ordinary
spatial risk/entropy and reduce the full frozen current to the actual
spatial posterior with the original readout on fixed positive copied
rectangles. They give no spatial or temporal derivative of that
posterior and no positive structural communication gain. Its possible
coefficient covariance and the true transport/observation faces remain,
consistent with the full-floor short-time calibration.
