# Whole auxiliary audit: two-clock Gaussian smoothing

CANDIDATE_VERSION: `two_clock_gaussian_smoothing_20261025b.md`, Git blob
`861db9db54b33cb30c83610f8904eae8525c6709`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: separate written review by
`/root/extremal_profiles`. The complete candidate was read and the Gaussian
calculus, Schur complement, negative moments, and Palm limit were
reconstructed. The reviewer inherited general project context and suggested
one clarification to the limiting convention in TCG4; the author made it
before this frozen verdict. This is not formal or expert verification.

SCOPE_CHECKED_AND_NOT_CHECKED: TCG1–TCG4's deterministic smoothing
identities and stated stable-clock bounds. The two-clock forward law is
assumed, with existing A_u in a fixed ellipticity interval. Construction,
uniform projected occupation, the correlated coefficient entropy estimate,
and the target Holder statement are not proved by this note.

VERDICT: **NO_GAP_FOUND** in the frozen auxiliary scope.

## TCA1. Triangular Gaussian calculus and signs

Fourier transport for partial_u+b v partial_x is
D=partial_u-b xi partial_eta. Write the exponent integral over
w in[u,u+h]. Differentiating the lower endpoint gives -c a(u)eta^2;
the upper weight vanishes. Differentiating the triangular weight gives
(c/h)integral|eta-(t(w)-t(u))xi|^2a(w)dw. The derivative of t(u)
cancels exactly with -b xi partial_eta. This establishes TCG1.4 for
absolutely continuous clocks; rewriting the integral in this way requires
no derivative of a or b. The same identity holds distributionally for
the stated bounded measurable clock speeds.

At fixed u, the h derivative of the exponent is
(c/h^2)integral_0^h z|eta-r xi|^2a(u+z)dz. Since the multiplier of
the smoother is exp(-Phi), its h derivative is the Fourier multiplier
of the positive diffusion operator B acting on S. The matrix comparison
B<=M follows from z/h^2<=1/h.

The original Fourier equation is D muhat=-a eta^2(A mu)^hat.
Multiplying by exp(-Phi) and using the previous D Phi identity leaves

    D phat=-a eta^2 [S((A-c)mu)]^hat-Msymbol phat.

Thus the physical-space sign in TCG1.5 is correct: the averaged
M diffusion is favorable, and the posterior coefficient is A-c.
Because c<=lambda_0/2, this coefficient remains positive and bounded.
Degenerate Gaussian covariances still define convolution measures;
the candidate does not claim a density or an entropy formula before
nondegeneracy/regularization has been supplied.

For the step kernel, the nonzero upper endpoint gives exactly the
h derivative, with rank-one direction (-r(u,h),1). An integrated
covariance cannot replace this rank-one derivative in a pointwise
Fisher comparison. During a noise-only residual interval of length rho,
the triangular derivative's zero-shear mass is
c min(h,rho)^2/(2h^2), as stated. For h^theta Phi the derivative weight is
c h^(theta-1)[theta+(1-theta)z/h], while the favorable physical weight
is c h^(theta-1). The note correctly describes this only as algebra;
using its coefficient A-c h^theta in entropy would also require keeping
h in a range where that coefficient is positive.

## TCA2. Schur leverage and its exact lower bound

The covariance matrix is

    C=[[M_2,-M_1],[-M_1,M_0]].

For positive definite C, the optimal vertical domination constant is
e_v^T C^(-1)e_v=M_2/(M_0 M_2-M_1^2), the reciprocal of the displayed
Schur complement. Minimizing the scalar quadratic integral in z gives
the equivalent variational formula. An added atom rho at zero shear
changes only M_0 and therefore adds exactly rho to the Schur complement.

For the stable future clock, retain the two intervals
I_1=[h/4,h/3] and I_2=[3h/4,h], with independent masses U,V. Their
separation is at least5h/12. The determinant identity

    det C=(1/2) double integral(r-r')^2 dnu(r)dnu(r')

implies det C_restricted>=(5h/12)^2 U V. Also
M_2,restricted<=h^2(U+V). Hence

    A_h>=A_restricted>=25 U V/[144(U+V)]
                       >=25 min(U,V)/288.

The first inequality uses the variational formula: deleting nonnegative
mass decreases the quadratic for every z, and then decreases its infimum.
Stable increments over positive-length intervals are strictly positive
almost surely, proving nondegeneracy without an assumed density formula
for the complete random covariance.

Scaling S_(hq) in law by h^(1/alpha), and replacing the minimization
variable z by z/h, gives A_h equal in law to h^(1/alpha)A_1. Finally,
the Mellin–Laplace calculation yields

    E U^(-p)=Gamma(p/alpha)/(alpha Gamma(p))
                            (k |I_1|)^(-p/alpha),

for every p>0. The same holds for V, and
min(U,V)^(-p)<=U^(-p)+V^(-p). This proves all the claimed negative
moments with the precise h^(-p/alpha) scaling.

## TCA3. Palm logarithm and the cutoff repair

The residual integration is elementary:
integral_0^q (rho+A)^(-1)d rho=log(1+q/A). Substituting q=Ay then
gives A^(-alpha)J_alpha for the stable mark integral. At y=0 its
integrand is O(y^(-alpha)); at infinity it is
O(y^(-1-alpha)log y). These are integrable exactly in the stated
0<alpha<1 range. Integration by parts has no endpoint boundary term.

For a Poisson clock, the Mecke/Palm formula applies even though the
observable uses future increments. Inserting the current point at time t
does not alter the future clock measured relative to S_t; the current
jump is excluded. That future increment process is independent of the
current mark. Thus the expectation per unit physical time is exactly
k_alpha J_alpha E A_h^(-alpha), bounded by C/h using TCG3.

The initial text's cutoff wording was ambiguous. In the frozen repair,
only the counted current marks are truncated, while the future A_h is
retained from the full infinite-activity clock. Positive monotone
convergence then applies to the count/integral. Truncating the future
clock as well would allow A_h=0 with positive probability and would
not justify this passage. The final source expressly avoids that error.

## TCA4. The missing entropy interface is real

The coefficient posterior and its gradient are computed using the same
random smoothing covariance whose leverage is being averaged. Even if
the raw past measure and raw coefficient label are independent of future
clock increments, their smoothed ratio and Fisher integral depend on
those increments. An unweighted negative-moment bound does not authorize
factoring this covariance dependence out of an expectation.

In addition, the residual-mass logarithm uses the step covariance,
whereas the elementary auxiliary entropy differentiates that covariance
in its smoothing parameter. The candidate correctly keeps those
different matrices separate. The C/h estimate is logarithmically
nonintegrable at zero without a genuine cross-scale entropy loss.

ISSUES: no remaining material issue found in the frozen formulas.
Neither the clock-lift assumption nor a joint posterior-variance telescope
is discharged by this audit.

MOST_FRAGILE_STEP_RECONSTRUCTED: the two-interval stable Schur lower
bound and the Palm identity with current-mark-only cutoffs.

SOURCE_AND_HYPOTHESIS_CHECKS: deterministic AC two clocks a+b=1;
separate a/b supports allowed; scalar bounded elliptic coefficient;
0<alpha<1; full future infinite-activity stable clock; current jump
excluded; unnormalized physical-time expectation. All were retained.
