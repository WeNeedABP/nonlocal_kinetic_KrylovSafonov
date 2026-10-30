# Independent audit of the reference power rectangle

Date: 2026-10-30. Author: `/root/bridge_intrinsic_energy`.
Audited source: [FPR](clock_reference_full_power_rectangle.md), Git blob
`b57afe89ef3a126d24f799f7838ef469209dd81f`.
Dependency read in this run: [GPR](clock_point_started_gaussian_rotation_rectangle.md).
Result: **NO GAP FOUND in the stated constant-row reference theorem.**
The Gaussian prior hypothesis and actual-restart scope remain necessary.

## AFR1. The full power loss

For `V_p=int Q^2/m^(2-p)` and `b=Q/m`, differentiating the common heat
flow with ACTUAL covariance derivative C_h gives the factor C_h/2 and
the Hessian expression displayed in FPR2. Its mixed term is bounded
above by a multiple of `|grad b|^2+delta|grad log m|^2`, because
`|b|<=1` and `delta^2<=delta`. Convexity gives the separate nonnegative
loss required to integrate it.

The Gaussian marginal has covariance T_theta I. Its power supremum is
`C T_theta^(-z)` and its unweighted Fisher information is d/T_theta.
Since `T_theta>=P`, the gradient-label term retains exactly the genuine
V_1 difference with multiplier P^-z. Integrating the density-score term
over the fixed amplitude interval gives the other term of FPR3. No
arbitrary-density power comparison has been substituted.

## AFR2. The extra negative moment in the rotation bound

The early clock window gives `P>=(9/16)s^2 M`. Multiplying GPR's band
estimate by P^-z therefore contributes `C s^(-2z)M^(-z)` before
expectation. For alpha>1/2 the past moment is M^(-z-1/2), and the future
moment has order alpha-1/2. Their scaling is

    s^(-2z-(z+1/2)/alpha) H^(1/(2alpha))
         =s^(-gamma)(H/s)^(1/(2alpha)).

For alpha<1/2, the past moment M^(-z-alpha) instead yields
`s^(-gamma)H/s`. At alpha=1/2, the same powers with the logarithmic
factor produce `s^(-gamma)(H/s)(1+log(s/H))`. All needed negative
moments and weighted logarithmic moments exist by the stable-clock
formula already used in GPR. Past/future independence is retained.

For H>=s the mass-only future bound, together with the extra past
negative moment, is `C s^(-gamma)`. Summing dyadic bands is therefore
FPR6. Its initial-time integral is finite when gamma<1 and scales as
`T^(1-gamma)`. Constants are uniform on a compact gamma interval below
one as claimed.

## AFR3. The Gaussian density term includes all current sizes

Since `(q-a)+theta_0 a>=min(1,theta_0)q`, the stated lower bound on
T_theta0 is exact. Integrating a over its full interval of length q
turns the stable intensity into q^-alpha. With
`A=W_h^past+c_0 h^2 R_h^+`, substitution `q=A t/(c_0 h^2)` gives

    h^2 int_0^infinity q^-alpha(A+c_0h^2q)^(-1-z)dq
                =C h^(2alpha)A^(-alpha-z).

The beta integral converges at both endpoints. Thus neither a small
nor a large current-clock contribution is omitted.

For h<=s, the past spatial clock has inverse moment
`E P^(-alpha-z)=C s^(-(2+1/alpha)(alpha+z))`. Integration of h^(2alpha)
yields `C delta s^-gamma`. For h>=s, the future clock gives
`C delta h^(-1-gamma)`. Its integral is bounded by
`C(delta/gamma)s^-gamma`, and delta/gamma is the stated fixed structural
constant. The subsequent s integral has the same T scaling and the
same gamma<1 threshold. This checks FPR7--8 and completes the theorem.

## AFR4. Scope

Bounded history labels can be replaced by their conditional means given
the current Gaussian phase. Their independence of terminal lag and
future clock is retained in the Gaussian rotation frame. A deterministic
restart of the CONSTANT-ROW reference law preserves that conditional
Gaussian structure and the point-uniform bounds.

No part of this audit promotes the theorem to unrestricted evolving
rows, identifies a phase density for those rows, or removes their
signed incoming-posterior and terminal-start obligations. FPR correctly
states those limitations.
