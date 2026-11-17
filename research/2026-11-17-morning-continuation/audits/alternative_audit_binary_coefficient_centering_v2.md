# Independent audit of BCC27 version 2

Date: 2026-11-17 UTC. Auditor: `/root/alternative_route`.
Verdict: **NO_GAP_FOUND in the stated auxiliary scope.**

Exact target read in full:
`../notes/root_binary_coefficient_centering_and_exit_payments.md`,
Git blob `7e444b68ceab39e7e52c1dbd160fb50c2c6e5955`.
Version 1, `776bae19ef3c32d2e252f26ceb8b73463fc990df`, was also read;
the v1-to-v2 change was checked. The symbolic script was inspected,
but the square below was independently expanded rather than accepted
from that script's output.

## 1. Physical current and far-above centering

Starting from the exact colored flux equations, I reconstructed
J_B=-2 int P(C'+Cg)u'-2 int P(A-theta)(u')^2 and the covariance heat
source 2u'A'. These agree with the independent BCV reconstruction.

For a_bar=A-b, D=A(2b-A), z=C A'/D, the BCC4 heat Hessian and covariance
source give the displayed Q. Directly expanding the proposed BCC5
squares yields the cross term -4bzu' and coefficient 2(A-theta)(u')^2,
exactly matching bQ+2C'u'+2(A-theta)(u')^2. Thus the completion is an
identity. If b>=3Lambda, A-3A^2/(2b)>=A/2>=lambda/2, proving BCC6
for the explicitly partial no-score current.

The full inequality BCC7 retains -2 int PCg u' with its sign. Neither
the proof nor the conclusion claims that this term vanishes. The
positive-PA limit BCC10 was reconstructed directly and agrees with
BCV18. The later BSC countertest is therefore compatible with, rather
than a contradiction to, BCC's claimed theorem.

## 2. Coefficient-bit chronology and size

The auxiliary coin is sampled from the actual latent coefficient, not
independently of it. Its two numerator measures are positive Gaussian
mixtures of that SAME prior. Conditional regression on a binary coin
gives exactly B-Psi_b. Since the minus channel has each color measure
at least (1-Lambda/(2b)) times its original measure, monotonicity and
homogeneity of Brier risk prove the stated lower comparison. The
bounded-label estimate in BCC9 follows from |C|<=U(Lambda-lambda) and
D>=lambda(2b-Lambda). The same bit I and source records are retained.

The directional qualification is essential and correctly stated:
Psi_b is not generally monotone under arbitrary additional heat
directions, so BCC6 alone is not a full kinetic covariance estimate.

## 3. General h calculation

For H_h=int P h(u), the color derivative is h+(i-u)h'. Its second
spatial derivative, paired with the colored flux, initially contains
h''' C(u')^2 and h'' C u''. Integrating the second term once cancels
the h''' term exactly, leaving BCC11. Substituting sqrt(w)C and
sqrt(w)u' gives BCC12 with the minus sign in front of (w'/(2w))C.

For w=U^(-p), the two BCC13 weights are nonnegative and sum to one
for 0<=p<=2. For 1<p<2 the endpoint primitive is of order
u^(2-p), so the finite-mass Jensen bound BCC14 is valid. At p=2 the
endpoint primitive diverges. The exact channel-entropy derivative
BCC15 is just the difference of the corresponding positive channel
heat energies; no sign was silently assigned to that difference.

The unbounded hard-exit derivative for p>1 is also correct. Boundedness
of h itself does not bound its individual color-removal derivatives.

## 4. Bounded hazard is a distinct hypothesis

For k_i<=kappa P_i, the Shannon debit is bounded by
sum int k_i log(kappa P/k_i). Normalize k_i by its total mass m and
use the probability reference measure with density P/(2M), where
M=int_0^T int P. Relative entropy gives m log(2kappa M/m), and M<=T
gives BCC16. The formula is homogeneous and has no missing time factor.

For any degree-one concave binary risk with zero endpoint values, its
two first variations are nonnegative. Euler's identity then proves
BCC17. In the binary bounded-label coefficient polarizations mentioned
in the following paragraph, an individual color derivative is of size
O(1-u_i); the O(kappa B) estimate follows only after weighting by
k_i<=kappa P_i and summing. This is precisely the wording corrected in
v2. For example differentiating the linear coefficient polarization
gives the color-i influence
2(A_i-A)(a-A)-(A_i-A)^2, which has that bound.

No bounded hazard is inferred for GGF's actual hitting measure. The
note correctly keeps possible atoms, continuous hits, and unbounded
statewise jump intensities outside BCC16--17's hypotheses.

## Scope of verdict

This audit certifies the displayed algebra, directional scalar
inequality, coefficient-bit representation, general-risk transform,
and bounded-hazard estimate at the frozen bytes above. It does not
certify a full score completion, a matrix/kinetic orientation theorem,
any hard-gray entropy payment, or a resolution of the repository's
exact Hölder problem. My authorship of BCV and BSC is disclosed; BCC5,
the general-h transform and hazard bounds were independently checked
here rather than inferred from those related notes.
