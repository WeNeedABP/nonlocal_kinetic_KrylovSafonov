# Root audit of the shear-smoother design identities

Date: 2026-10-28. Reviewer: /root.
FROZEN_SOURCE_GIT_BLOB: eea7618e121d8115251d4c22efc9f1f97d2ece6d
VERDICT: NO_GAP_FOUND within the specified shear-mixture class.

The reviewer independently differentiated the Fourier exponent and
integrated by parts in the shear variable. The boundary term is a(h,0)
psi_0, the physical correction has density -a_r, and the auxiliary
generator has density a_h. Nonzero jump marks identify their shear
uniquely, so positivity of M-B in this class is exactly the displayed
density inequality. Characteristics from the zero initial trace give
support r<=h and the boundary-value bound. With bounded boundary
subtraction, both stated stable noise budgets follow by integration.

For a(h,r)=c(1-r/(epsilon h))_+, direct differentiation gives the ratio
B/M=r/h<=epsilon. The stated stronger coefficient and its scale
reparametrization are exact. The covariance bound retains the loss at
the original parameter epsilon h.

For the macro-velocity family, differentiation instead gives the signed
density c h^(-2)(2r/h-1), and M-B=2G/h. The unavoidable boundary term
is cA0/h. The reference density scales only in x, so its relative
velocity score bound is independent of h; this does not remove the
negative vertical information term.

In the free V=0 example, the static prior solves transport exactly.
The smoothed transport term integrates to zero against the binary
perspective, giving J_M=(c/h)J_A. Hence Q=-H'(h). The entropy tends to
zero at zero and is positive at every positive scale because the two
reference translates overlap. Positive-scale absolute continuity then
forces H'>0 on a positive-measure scale set. No monotonicity of this
correlated-noise observation is assumed. The signed balance therefore
cannot be nonnegative for every spatial-tag prior.

This audit neither excludes other smoother classes nor removes actual
kinetic dynamics from a future coercivity argument. The auxiliary
countertest has no stable physical velocity source.
