# Independent audit of QSR scalar and rank-grid certificates

Date: 2026-10-26. Reviewer: `/root/assignment_coupling`.
Result: **NO_GAP_FOUND for the written auxiliary estimates.**
Frozen source: `sign_selective_scalar_envelope_certificate_20261026b.md`,
Git blob `0f2d7f5738b812911995a70ad3b9cee2838a8398`.
The complete source and the previously audited QSR triangle were read.
No numerical profile, numerical quadrature, or global sign is certified.

For fixed s, the triangle permits exactly
0<=d<=min(s-2lr,2hr-s). Monotonicity of min in its first argument and
attainment on this compact interval give SQC1.1 exactly. Delta(0)=0
justifies the nonnegative running supremum without a separate positive
part. There is no unjustified max/min interchange.

Rounding each of the two quantiles to its nearest M-grid point changes
their sum and absolute difference by at most Dr/M. The resulting pair
is present in the running-maximum grid; extra parity choices are also
in the continuous triangle. Since |Delta'|<=min(2H1,2H2|t|), and all
intermediate marks are at most 2hr, the uniform cost change is exactly
bounded by (D/M)min(2H1 r,4H2 h r^2). The min and max maps preserve
this error. Splitting its stable integral at H1/(2H2h) gives SQC2.3,
including the two factors 1/(2-sigma) and 1/(sigma-1). The restriction
1<sigma<2 is necessary for this particular full-tail estimate.

The third-order symmetric Taylor error is H3|t|^3/3. For the quadratic
model k t^2, the triangle optimum is kD^2r^2 if k>=0, and 4kl^2r^2
if k<0. Thus both the signed leading coefficient and the integrated
error in SQC3.1 follow as written. The analogous positive-part formula
uses the 1-Lipschitz map x->x_+.

The cubic B-spline derivative identities give the first three finite
difference bounds after extending the coefficients by zero; lower-order
cardinal splines form a partition of unity. The third derivative is
needed only almost everywhere, which is sufficient for the global
Lipschitz bound on S''. No nonexistent C3 continuity at cubic knots
is assumed.

I reconstructed the base polynomial estimates. On |x|<=3, putting
u=1-x^2/9 in [0,1] gives

    P''=2+(16/3)u^2-(56/9)u^3.

Its maximum occurs at u=4/7 and is less than 3; its minimum is positive.
Also |P'''|<=16/3+64/9<13 from the displayed formula. For x^2<=1,
P>=x^2+(8/9)^4>=(1+x^2)/2; for x^2>=1 this lower bound follows
from P>=x^2. The derivative estimate |P'|<=2|x| is immediate. These
imply |P'/P|<=2, P''/P<=6, and |P'''/P|<=26 globally. Hence
||g0'||<=m, ||g0''||<=3m (use a difference of quantities in [0,6]
and [0,4]), and Lip(g0'')<=39m<=40m. The asinh chain rule then
gives all three SQC4.2 constants exactly as stated.

This supplies a valid analytic enclosure ingredient. Its global derivative
constants may be conservative, and the source correctly leaves radial
quadrature, angular interpolation, finite capture transport, all other
tails, and positive-exponent errors as separate obligations.
