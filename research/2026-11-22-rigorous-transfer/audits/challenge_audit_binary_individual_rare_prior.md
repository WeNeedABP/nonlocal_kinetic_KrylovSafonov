# Audit of the individual binary rare-prior Fisher/KL diagnostic

Date: 22 November 2026. Reviewer: `/root/proof_challenge`.
Exact source: `../notes/contact_single_binary_sum_fisher_rare_prior_countertest.md`,
Git blob **74d4d6b8a949b80941385d76acf87d30c29bc394** (BIF35).
Verdict: **NO_GAP_FOUND in the stated individual-term scope**.

The chosen prior ratio puts the logistic interface at y_0=(1-p)D:
`log(c/a)=Dy-(1-p)D^2`. With x=y-y_0 this is exactly Dx.
Factoring a=m_0 phi(y_0) exp(-(1-p)Dx-x^2/2) gives B3 and
the right-half simplification B4 without approximation.

On the right half-line, dividing the KL by A_D D leaves a
Gaussian-integrable function tending to x exp(-x^2/2); its
integral is one. On the left, the factor log(1+exp(Dx)) costs
at most C exp(Dx), leaving exp(pDx-x^2/2) and hence an
O(A_D/(pD)) contribution. The Fisher on the right has the
stated half-Gaussian limit sqrt(pi/2). On the left its logistic
square supplies exp(2Dx), leaving exponent (1+p)Dx and an
O_p(A_D D) contribution. Both are negligible against the
respective leading terms. B7 and its exact positive constant
therefore follow.

The complementary term has a different rare-output saddle and
cannot be bounded by these individual asymptotics. The source
explicitly leaves the full two-color sum inequality open. No
native PDE or actual-law property is attached to this static
arbitrary-prior calculation.
