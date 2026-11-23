# Root audit: Gaussian contact curvature for every stable order below two

Date: 2026-11-23. Auditor: `/root`.

**Verdict: PASS.** Read the complete GCT37 source,
`../notes/repair_gaussian_obstacle_contact_curvature_all_orders.md`,
exact Git blob `83ff95e5b884570e1ef6da66b5f58f0c280f0b9b`. Independently
reconstructed the truncated Gaussian moment calculation, the two physical
Hessian bounds, the full stable allocation and the low-feature weighted
contact estimate. The result is an auxiliary physical comparison on the
same native law; the remaining selected row current is not certified.

## Weighted contact and Gaussian moment

For `s<=alpha`, the small-price part of the exact weighted contact
integrand is `2u^(alpha-s)|x^(1-epsilon)-x|`, at most `2epsilon`.
The large-price part uses the polynomial upper bound on x together
with the exact moment `int C u^(-s)<=M`, valid for `s<=2alpha`.
The scalar dilation contributes the same moment. Thus both weighted
contact inequalities in G4 hold without a Holder exponent loss.

The local Gaussian translation formula contains the literal factor
`exp(t^2|Le|_(Sigma^-1)^2/(2p))`. The obstacle upper bound on the
translated B, combined with the LOWER quadratic expansion of log v,
gives G9 with the centering `(2-p) partial_(Le) log v`. This is not
misidentified as the actual posterior mean.

For a moment-generating bound only on `|s|<=s_0`, the variance estimate
must retain `(D+1)^2/s_0^2`. G10 does retain it. Its parameters give

    E X^2 <= C u^(-2)[delta+p+(delta+p)^2].

The additional shift in X can only enlarge its second moment relative
to the variance of the original Gaussian-output projection. Hence G11
and the exact log-B Hessian identity have the asserted direction.

## Gap-sensitive negative curvature

Multiplication by w is essential. From `a_p w=v+h`,
`delta=log(1+h/v)` and `w<=1`,

    w delta(1+delta) <= C h(1+delta)^2,
    delta <= C_alpha(1+|log u|).

This removes a spurious inverse power `u^(-alpha)` that would otherwise
invalidate the available price moments. The resulting lower Hessian is
`-K(u)(h+p)/p`, where `K(u)=C u^(-2)(1+|log u|)^2`.
The upper Hessian is the already audited local semiconcavity bound.
Only physical second derivatives of the native cap are required.

The usual nonnegative-function gradient estimate uses the UPPER
Hessian, with K enlarged enough that its test segment lies inside the
positive-feature ball. It implies `h(z+tLe)<=2h(z)+CKt^2` there.
At `ell=c sqrt(p/K)`, this bounds neighboring `h+p` by a constant
multiple of the sending `h+p`. Integrating the LOWER Hessian twice
then gives the paired quadratic estimate on `|mark|<=ell`.

Beyond ell, true global nonnegativity gives the separate bound `2h(z)`.
Both radial integrals have size at most

    C K^(sigma/2) p^(-sigma/2)[h(z)+p].

The singular-origin integral uses a quadratic factor and is finite
for every fixed `sigma<2`. The exterior integral includes every true
receiver and is finite for sigma>0. There is no hidden order-one
restriction from the earlier linear estimate.

Finally choose `sigma<s<alpha`. The fixed logarithmic factor in
`K^(sigma/2)` is bounded by `C_s u^(-s)`. The exact weighted contact
and ordinary price moments yield

    int pi [L_q h]_- dmu
       <= C_stage M p^(1-sigma/2)[1+log(1/p)].

The proof applies to any original even bounded row in the declared
box. It does not replace the actual law or make a posterior row
source-feasible. Constants are allowed to depend on the fixed native
stage and the positive elapsed-time/observer-age bands. The stage-before-p
and paid initial-layer interfaces therefore remain part of its use.

No BRH floor, true receiver surplus, source curvature or power-chain
birth is spent in this physical estimate. Combining it with a material
identity requires retaining that identity's exact weights and covariance
coefficient. The unrestricted target remains open.
