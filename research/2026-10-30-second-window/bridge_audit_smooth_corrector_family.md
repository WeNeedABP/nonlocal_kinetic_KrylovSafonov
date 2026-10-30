# Independent audit of fixed smooth correctors in the common sharp family

Date: 2026-10-30. Author: `/root/bridge_intrinsic_energy`.
Audited source: [SCF](geometry_smooth_corrector_sharp_family.md), Git blob
`4630a5cc0cf525c547d89fac8a332de65764769c`.
Dependency reread completely: NCF,
`../2026-10-30-window/current_common_state_narrow_cap_field.md`, blob
`4590b4f1ea7698d90135d2d112aff62c77958577`.
MRP also read completely: `../../sharp_profile_relaxed_martingale_realization_20261027a.md`,
blob `24bf43568433987c8b6f000bae1ca60d227d8b25`.
Result: **NO GAP FOUND in the corrected fixed-corrector construction and
stated scope.** The current source explicitly repairs the earlier
pointwise-generator wording: the inherited ancient U is continuous,
not a classical field. The original-law martingale realization suffices.

## ASC1. Normalization and the sharp exponent

With `b_alpha=1-alpha(g(p1)-g(p0))`, substitution proves both exact
anchor values. For sufficiently small alpha, `b_alpha>0` and
`b_alpha^(-1)=1+O_g(alpha)`. The theta-Holder corrector difference is
bounded by `C_g d_k^alpha` on distances at most one because alpha<=theta;
boundedness gives that bound on larger distances. Multiplication by
alpha and the affine normalization therefore preserve the precise
`(1+C_g alpha)d_k^alpha` modulus, including its original exponent.

The corrected source explicitly retains the necessary factor
`b_alpha^(-1)` on the old range overshoot and growth envelope. The earlier
literal version without that factor would not hold for an unbounded
ancient envelope. With the correction, the maximal-moment and initial
near-bit estimates have exactly the required O_g(alpha) scale.

## ASC2. Forced cap inequalities

On MRP's ORIGINAL actual law, U_alpha(t,Z_t) is a true martingale.
Apply the smooth-field Ito formula only to g. Linearity of these two
semimartingale identities then gives the corrected field drift
`-(alpha/b_alpha)A^(k_t)g`, whose absolute value is at most
`2alpha a_g(t)`. No derivative or pointwise generator equation for
U_alpha is required. On an active cap, NCF3.1--3.2 apply to the corrected
field with the unchanged soft-sign threshold and unchanged fixed row
interval. The corrector does not enter those row bounds.

The new deterministic cap source is the old `c_*alpha log(1+t)` plus
`2alpha integral a_g`. Subtracting that source leaves a nonnegative
slack even for the adverse sign of the original-row forcing. Therefore
the same full capped-curvature lower bound is valid. No sign of
`A^k g` is assumed, and no original row is silently replaced in its
forcing term.

The cap-sum endpoint argument pays both increasing compensators on the
mixed law. Its integration-by-parts L2 argument uses the corrected
overshoot and the finite deterministic source; it therefore gives the
same O(alpha)+O(alpha^2) estimate with fixed-g constants. Subtracting the
cap identities cancels their common source exactly. NCF's optional
sampling, clipping and squared-deficit argument then proves SCF4.

## ASC3. Actual-law passage and limitation

At finite annuli the actual row change is equivalent and its likelihood
is purely discontinuous. Its predictable covariation with the corrected
field is the paired finite-annulus jump term. A possible continuous
martingale part of the original continuous U has zero covariation with
that likelihood; its cap local-time contribution has the favorable
concavity sign. Thus the exact original-law semimartingale identity and
its displayed corrector forcing are sufficient. All estimates are paid
on the changed law by its own moment envelope.
The final common row is continuous in state at each nonzero increment;
compact smooth tests have the uniform centered-difference domination
needed in NCF6. This domination concerns the smooth TEST, not U_alpha.
The same annulus-exhaustion and fixed-horizon diagonal
construction applies, retaining the initial tagged law.

Thus a FIXED admissible g yields a valid corrected common sharp family.
The constants include its kinetic Holder norm, supremum norm and
`integral_0^T a_g`. None of this supplies uniformity for alpha-dependent
or unbounded families of correctors, nor a coercive finite-probe dual
optimizer. SCF correctly lists those as additional open obligations.
