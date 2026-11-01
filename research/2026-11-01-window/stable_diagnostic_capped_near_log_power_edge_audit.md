# Independent audit of the capped near-log power edge

Date: 2026-11-01. Auditor: `/root/stable_diagnostic/audit_entropy`.
Source: `stable_diagnostic_capped_near_log_power_edge.md`, Git blob
`b7b73775a0741b1b7fbf1976ccfee0e5a7167f96`. PCH, OCL and SLR were independently
read in full at the source blobs listed by CNP.

**Verdict: NO_GAP_FOUND for CNP1--3 with the explicitly conditional
physical-rectangle scope.**

For a=p-1, differentiating phi_p gives phi_p''=p R^(p-2).
The logarithmic second derivative is 1/R. On the augmented range
1<=R<=1+K their ratio belongs to [p,p(1+K)^a]. Since both functions
and first derivatives vanish at one, two integrations give CNP1
pointwise and hence after any common observation. The lower endpoint
one is essential; no comparison at arbitrarily small unaugmented
ratios is used.

Applying the upper CNP1 bound at Sigma1, then GLA/CLA, and then the
lower CNP1 bound at Sigma2 cancels precisely one factor p from the
entropy coefficient. This gives CNP2 and its CLA version with the
displayed additive factor p e^c. The power exponent p and the CLA
exponent b are independent. Conditional labels and preliminary
observations must remain identical, as stated.

The raw identity H_p=M+pN+a F_p is exact. Consequently a bound
C H_p for a NORMALIZED auxiliary endpoint is indeed mass plus
C a F_p. This is not a bound for an endpoint whose normalization
contains another factor 1/a; CNP correctly distinguishes them.

For the PCH old barrier write L_B=-log(1-|B|^2/C), bounded on its
retained coefficient cone. Its multiplier is exp(a L_B). Locally,

    [H_p exp(a L_B)-m-pn]/a
       =F_p+[m+pn+a F_p](exp(a L_B)-1)/a.

At a decreasing to zero this contains F_log with coefficient one,
plus the bounded-coefficient density (m+n)L_B. The PCH old-gradient
curvature is O(a), and the physical old-gradient error is O(a), so
using only that convex potential cancels the hoped-for small factor.
CNP's warning is correct. It does not discard PCH's separately
recorded indefinite-excess alternative.

For OCL, Q/a=H_p(C-B), whose bounded coefficient gives precisely the
more favorable endpoint normalization. Its exact heat identity,
however, uses matching directions. The signed three-leg polarization
and covariance-box integration retain adverse lower faces and
parameter-derivative costs O(a H_p/eta) before entropy normalization.
Neither GLA nor CNP removes eta or turns those signed faces into a
telescoping monotone potential. The note correctly leaves this as an
unproved physical premise and does not claim a new estimate for the
target equation. SLR's independent smaller-lag repair is described
with the same scope.
