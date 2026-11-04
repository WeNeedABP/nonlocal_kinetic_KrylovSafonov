# Audit: an expanding Gibbs flow concentrates the endpoint height debt

Date: 2026-11-04. Auditor: `/root/core_challenge`.
Source: `regularization_gibbs_endpoint_height_calibration.md` (GEC),
frozen `2a1b6d7bba07e659644a7bb228f6dcde0716e9b2`.
Verdict: **NO_GAP_FOUND in the explicit calibration and its limited scope.**

For `G=-Mt+epsilon log cosh(Mx/epsilon)` and
`beta=tanh(Mx/epsilon)`, direct differentiation gives
`T_beta G=-M sech^2=-epsilon beta_x`. Each unsmoothed affine branch
has zero transport only with its own matching velocity. This is the
same source of the additional term in SSI, with the deficit sign.

Differentiating `sinh(MX_t/epsilon)` along the ODE gives precisely
`(M/epsilon)sinh(MX_t/epsilon)`. Its exponential solution and the
displayed positive initial-position Jacobian therefore hold exactly.
Integrating `T_beta(-G)=epsilon beta_x` yields the claimed height
difference, with no missing initial normalization constant.

For receiving y in a fixed `[a,b]` with `0<a<b<T`, the argument of
asinh in the inverse map is uniformly exponentially small. Its leading
term is `exp[-M(T-y)/epsilon]/2`, so the stated inverse-map asymptotic
and preimage-length upper bound follow uniformly. Substitution in
the exact Jacobian gives `epsilon log J -> M(T-y)` uniformly. Under
the additional joint choice `epsilon=1/M`, the error stays negligible
relative to M and the lower bound still diverges.

Thus the fixed receiving interval has a large actual height debit
although its initial spatial preimage has exponentially small length.
The change-of-variables Jacobian is exactly the factor that invalidates
a bound based only on the size of that source preimage. The calculation
does not require any conclusion about image measure from an arbitrary
singular limiting map.

The source correctly excludes a native classical-source conclusion.
Its two affine branches and softened flow have not been supplied with
the actual full nonlocal receiving equations or the fixed future-buffer
normalization. The result blocks one proposed volume-averaging shortcut;
it neither refutes the original target nor proves that the source-paid
Jacobian debt cannot be controlled.
